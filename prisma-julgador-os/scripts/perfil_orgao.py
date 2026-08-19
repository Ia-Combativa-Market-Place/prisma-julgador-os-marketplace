#!/usr/bin/env python3
"""perfil_orgao.py — CLI do prisma-julgador-os: perfil estatistico por orgao julgador.

Dois modos, saida SEMPRE JSON em stdout (exit 0 sempre que emitiu JSON):

  # universo de N candidatos: orgaos julgadores distintos para tribunal+classe
  python3 scripts/perfil_orgao.py candidatos --tribunal tjsp --classe 7 [--uf-orgao "central"]

  # perfil de UM orgao: desfechos TPU 219/220/221 + Wilson + periodo + data de verificacao
  python3 scripts/perfil_orgao.py perfil --tribunal tjsp --classe 7 --orgao 10101 \\
      [--polo ativo] [--data-inicio 2023-01-01] [--data-fim 2024-12-31] [--max 1000] \\
      [--data-verificacao 2026-08-19]

HONESTIDADE (travas R1/R5 do DESIGN-SPEC + TV2/TV6 do validador):
- Nenhum numero inventado: sem rede/chave/amostra o JSON declara o status
  (sem_rede | erro_api | amostra_insuficiente | orgao_nao_encontrado).
- n_com_desfecho < 30 -> confianca BAIXA + faixa em vez de ponto destacado (R1).
- Toda saida carrega data_verificacao + aviso de composicao do orgao (R5).
- Nao modifica nada fora de stdout.
"""

from __future__ import annotations
import argparse
import json
import sys
import unicodedata
import urllib.error
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import datajud_client as dj  # noqa: E402
from lib import desfecho  # noqa: E402
from lib import estatistica as est  # noqa: E402

VERSAO = "0.1.0"
DISCLAIMER = ("Estatistica descritiva do padrao PUBLICO do orgao julgador no exercicio "
              "da funcao. Nao e previsao de resultado nem perfil de pessoa fisica "
              "(Prov. OAB 205/2021, art. 6o). Composicao do orgao muda com o tempo.")


def _data_iso(v: str) -> str:
    try:
        datetime.strptime(v, "%Y-%m-%d")
    except ValueError:
        raise argparse.ArgumentTypeError(f"data invalida (esperado YYYY-MM-DD): {v!r}")
    return v


def _normalizar(txt: str) -> str:
    """Normaliza para comparacao: sem acento, casefold (nomes de vara variam)."""
    nfd = unicodedata.normalize("NFD", txt)
    return "".join(c for c in nfd if not unicodedata.combining(c)).casefold()


def _base_json(modo: str, data_v: str, fonte_data: str) -> dict:
    return {
        "cli": "perfil_orgao",
        "versao": VERSAO,
        "modo": modo,
        "status": "ok",
        "aviso_composicao": f"composição do órgão muda; perfil verificado em {data_v}",
        "data_verificacao": data_v,
        "data_verificacao_fonte": fonte_data,
        "fonte_dados": "DataJud/CNJ (api-publica)",
        "disclaimer": DISCLAIMER,
    }


def _agregar_orgaos(args) -> tuple[list[dict], int | None, bool]:
    """Universo via agregacao terms (1 request, size:0) — barato e exato."""
    body = dj.montar_query(classe=args.classe, data_inicio=args.data_inicio,
                           data_fim=args.data_fim, grau=args.grau, size=0)
    body.pop("sort", None)  # agregacao nao pagina; sort e inutil aqui
    body["aggs"] = {
        "orgaos": {
            "terms": {"field": "orgaoJulgador.codigo", "size": args.top,
                      "order": {"_count": "desc"}},
            # top_hits(1) so para recuperar o NOME do orgao junto do codigo
            "aggs": {"amostra": {"top_hits": {"size": 1,
                                              "_source": {"includes": ["orgaoJulgador"]}}}},
        }
    }
    r = dj._post(args.tribunal, body)
    total = r.get("hits", {}).get("total", {}).get("value")
    agg = r.get("aggregations", {}).get("orgaos", {})
    buckets: list[dict] = []
    for b in agg.get("buckets", []):
        nome = None
        hits = b.get("amostra", {}).get("hits", {}).get("hits", [])
        if hits:
            nome = (hits[0].get("_source", {}).get("orgaoJulgador") or {}).get("nome")
        buckets.append({"codigo": b.get("key"), "nome": nome,
                        "n_processos": b.get("doc_count", 0)})
    truncado = agg.get("sum_other_doc_count", 0) > 0
    return buckets, total, truncado


def _varrer_orgaos(args) -> tuple[list[dict], int | None, bool]:
    """Fallback: varredura paginada (search_after, janela 10k respeitada) e
    contagem client-side. Universo AMOSTRADO ate --max — declarado na saida."""
    query = dj.montar_query(classe=args.classe, data_inicio=args.data_inicio,
                            data_fim=args.data_fim, grau=args.grau)
    col = dj.coletar(args.tribunal, query, max_processos=args.maxp)
    cont: dict[int, dict] = {}
    for s in col["sources"]:
        oj = s.get("orgaoJulgador") or {}
        cod = oj.get("codigo")
        try:
            cod = int(cod)
        except (TypeError, ValueError):
            continue
        if cod not in cont:
            cont[cod] = {"codigo": cod, "nome": oj.get("nome"), "n_processos": 0}
        cont[cod]["n_processos"] += 1
    buckets = sorted(cont.values(), key=lambda x: -x["n_processos"])
    total = col["total_declarado"]
    truncado = (total or 0) > len(col["sources"])
    return buckets, total, truncado


def modo_candidatos(args, doc: dict) -> None:
    doc["tribunal"] = args.tribunal
    doc["classe"] = args.classe
    try:
        buckets, total, truncado = _agregar_orgaos(args)
        metodo = "agregacao_terms"
    except RuntimeError as e:
        if "400" not in str(e):
            raise  # 401/5xx etc. -> tratado como erro_api no main
        # cluster recusou a agregacao -> varredura paginada (amostra declarada)
        buckets, total, truncado = _varrer_orgaos(args)
        metodo = "varredura_paginada"

    filtro = _normalizar(args.uf_orgao) if args.uf_orgao else None
    candidatos = [b for b in buckets
                  if b["n_processos"] > 0
                  and (not filtro or filtro in _normalizar(b["nome"] or ""))]

    doc["metodo"] = metodo
    doc["n_processos_total"] = total
    doc["n_candidatos"] = len(candidatos)
    doc["candidatos"] = candidatos
    if args.uf_orgao:
        doc["filtro_nome_orgao"] = args.uf_orgao
    if truncado:
        doc["aviso_universo"] = ("universo possivelmente incompleto (agregacao truncada "
                                 "ou amostra limitada) — aumente --top/--max se precisar")
    if not candidatos:
        doc["status"] = "amostra_insuficiente"
        doc["detalhe"] = "nenhum orgao julgador com processos para esses filtros"


def _periodo_coberto(sources: list[dict]) -> dict | None:
    datas = [dj.normalizar_data(s.get("dataAjuizamento")) for s in sources]
    datas = [d for d in datas if d]
    if not datas:
        return None
    return {"inicio": min(datas), "fim": max(datas),
            "criterio": "dataAjuizamento dos processos coletados"}


def _taxa_wilson(k: float, n: int) -> dict:
    centro, lo, hi = est.wilson_interval(k, n)
    return {"taxa": round(k / n, 4),
            "wilson": {"centro": round(centro, 4),
                       "ic95": [round(lo, 4), round(hi, 4)]}}


def modo_perfil(args, doc: dict) -> None:
    doc["tribunal"] = args.tribunal
    doc["classe"] = args.classe
    query = dj.montar_query(classe=args.classe, orgao=args.orgao,
                            data_inicio=args.data_inicio, data_fim=args.data_fim,
                            grau=args.grau)
    col = dj.coletar(args.tribunal, query, max_processos=args.maxp)
    sources = col["sources"]
    nome = next(((s.get("orgaoJulgador") or {}).get("nome")
                 for s in sources if s.get("orgaoJulgador")), None)
    doc["orgao"] = {"codigo": args.orgao, "nome": nome}
    doc["total_declarado_datajud"] = col["total_declarado"]

    if not sources:
        doc["status"] = "orgao_nao_encontrado"
        doc["detalhe"] = ("nenhum processo no DataJud para esse orgaoJulgador.codigo "
                          "com os filtros dados — confira o codigo no modo candidatos")
        return

    agg = desfecho.agregar(sources, polo_cliente=args.polo)
    n = agg["n_com_desfecho"]
    doc["n_total"] = agg["n_total"]
    doc["n_com_desfecho"] = n
    doc["contagem"] = agg["contagem"]
    doc["polo"] = args.polo
    doc["periodo_coberto"] = _periodo_coberto(sources)

    if n == 0:
        doc["status"] = "amostra_insuficiente"
        doc["detalhe"] = ("processos coletados mas nenhum com desfecho legivel pela TPU "
                          "(219/220/221 etc.) — nenhum numero emitido")
        return

    contagem = agg["contagem"]
    doc["taxas"] = {
        "procedencia": _taxa_wilson(contagem.get("PROCEDENTE", 0), n),
        "improcedencia": _taxa_wilson(contagem.get("IMPROCEDENTE", 0), n),
        "parcial": _taxa_wilson(contagem.get("PARCIALMENTE_PROCEDENTE", 0), n),
        "acordo": _taxa_wilson(contagem.get("ACORDO_HOMOLOGADO", 0), n),
    }

    exito = agg["sucessos_polo"]
    centro, lo, hi = est.wilson_interval(exito, n)
    confianca = est.nivel_confianca(n, hi - lo)
    doc["confianca"] = confianca
    bloco = {"n": n, "faixa": [round(lo, 4), round(hi, 4)],
             "wilson": {"centro": round(centro, 4),
                        "ic95": [round(lo, 4), round(hi, 4)]}}
    if confianca == "BAIXA":
        # R1: amostra rasa -> a leitura e a FAIXA; nenhum ponto central destacado.
        bloco["ponto"] = None
        bloco["leitura"] = (f"amostra pequena (n_com_desfecho={n}) — leia a faixa "
                            "[{:.0%}, {:.0%}], nao um ponto".format(lo, hi))
    else:
        bloco["ponto"] = round(exito / n, 4)
    doc["taxa_exito_polo"] = bloco


def main() -> int:
    ap = argparse.ArgumentParser(
        prog="perfil_orgao.py",
        description="Perfil estatistico por orgao julgador (DataJud/CNJ ao vivo). "
                    "Saida sempre JSON em stdout; nunca inventa numero.")
    sub = ap.add_subparsers(dest="modo")

    def _comuns(p):
        p.add_argument("--tribunal", required=True, help="alias DataJud (ex.: tjsp, tjrj, stj)")
        p.add_argument("--classe", type=int, required=True, help="codigo TPU da classe (ex.: 7)")
        p.add_argument("--data-inicio", type=_data_iso, dest="data_inicio")
        p.add_argument("--data-fim", type=_data_iso, dest="data_fim")
        p.add_argument("--grau", help="G1 / G2")
        p.add_argument("--max", type=int, default=1000, dest="maxp",
                       help="teto de processos coletados por varredura (default 1000)")
        p.add_argument("--data-verificacao", type=_data_iso, dest="data_verificacao",
                       help="YYYY-MM-DD; ausente -> data do sistema, declarada no JSON")

    c = sub.add_parser("candidatos",
                       help="lista os orgaos julgadores distintos para tribunal+classe")
    _comuns(c)
    c.add_argument("--uf-orgao", dest="uf_orgao",
                   help="filtra candidatos cujo NOME contem esse trecho (sem acento/caixa)")
    c.add_argument("--top", type=int, default=500,
                   help="teto de orgaos distintos na agregacao (default 500)")

    p = sub.add_parser("perfil",
                       help="perfil estatistico de UM orgao (desfechos + Wilson)")
    _comuns(p)
    p.add_argument("--orgao", type=int, required=True, help="orgaoJulgador.codigo")
    p.add_argument("--polo", default="ativo", choices=["ativo", "passivo"])

    args = ap.parse_args()
    if not args.modo:
        ap.print_help(sys.stderr)
        return 2

    if args.data_verificacao:
        data_v, fonte_data = args.data_verificacao, "parametro"
    else:
        data_v, fonte_data = date.today().isoformat(), "sistema"

    doc = _base_json(args.modo, data_v, fonte_data)
    try:
        if args.modo == "candidatos":
            modo_candidatos(args, doc)
        else:
            modo_perfil(args, doc)
    except RuntimeError as e:
        # HTTPError do client (401 chave morta, 4xx/5xx) — declara, nunca inventa.
        doc["status"] = "erro_api"
        doc["erro"] = str(e)
        if "401" in str(e):
            doc["hint"] = f"chave invalida/rotacionada (401) — renove em {dj.WIKI_ACESSO}"
    except (urllib.error.URLError, OSError) as e:
        doc["status"] = "sem_rede"
        doc["erro"] = str(e)
        doc["hint"] = ("sem conexao com api-publica.datajud.cnj.jus.br — verifique a rede; "
                       f"acesso e chave: {dj.WIKI_ACESSO}")

    print(json.dumps(doc, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
