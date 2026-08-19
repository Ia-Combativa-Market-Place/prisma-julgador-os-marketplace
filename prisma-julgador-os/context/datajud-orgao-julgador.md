# DataJud — o que a API pública expõe sobre o órgão julgador

> Baseado na referência técnica validada do `jurimetria-os` (`references/datajud-api.md` —
> verificado ao vivo, curl HTTP 200, jun/2026) + PESQUISA-META §2.1 (✅ evidência dupla: arquivo
> interno já verificado por curl + fetch direto do glossário oficial do CNJ em 18/08/2026).
> Código que contraria isto está errado. O cliente Python usa só stdlib (`urllib`), zero
> dependências.

---

## 1. A verdade central: o DataJud expõe o ÓRGÃO, não o nome do juiz ✅

Confirmado no **glossário oficial** do DataJud-Wiki
(datajud-wiki.cnj.jus.br/api-publica/glossario): os únicos campos com "nome" são
`orgaoJulgador.nome` e `movimentos.orgaoJulgador.nomeOrgao`, ambos descritos como *"Nome da
serventia/vara"* — **não há campo de nome de juiz, desembargador ou relator na API pública do
DataJud.**

**Implicação direta (trava TV1):** o DataJud sozinho perfila o **órgão** (ex.: "3ª Vara Cível da
Comarca de Campinas", "5ª Câmara de Direito Privado do TJSP") com estatística real — mas **não**
perfila a pessoa do julgador. Amarrar nome de magistrado ao órgão exige a **2ª fonte** (ver
`fontes-por-relator.md`); sem ela, o produto declara **"perfil do órgão, sem nome"**. Nunca vender
estatística de câmara como perfil de pessoa.

## 2. Estrutura real da resposta

`hits.total.value` (+ `relation`) e `hits.hits[]._source.{...}`:

```
numeroProcesso
classe        { codigo, nome }
assuntos      [ { codigo, nome } ]          # SEMPRE array
orgaoJulgador { codigo, nome }              # nome da VARA/CÂMARA (institucional)
tribunal, grau ("G1"/"G2"), dataAjuizamento
movimentos    [ { codigo, nome, dataHora,
                  complementosTabelados [ { codigo, valor, nome, descricao } ] } ]
```

## 3. Endpoint, autenticação e chave

```
POST https://api-publica.datajud.cnj.jus.br/api_publica_{alias}/_search
Content-Type: application/json
Authorization: APIKey <chave>
```

É um Elasticsearch exposto — o body é uma query ES (`bool`/`term`/`range`/`sort`).

- Header **`Authorization: APIKey <chave>`** (literal: a palavra `APIKey`, espaço, chave).
- O cliente usa `DATAJUD_API_KEY` do ambiente; se ausente, cai na chave **pública** embutida.
- **A chave pública ROTACIONA (trava TV2):** o portal antigo do CNJ publica uma chave **MORTA**
  (retorna 401). Fonte de verdade para renovação:
  <https://datajud-wiki.cnj.jus.br/api-publica/acesso/>. **Sempre rodar `smoke_test()` antes de
  confiar na chave, a cada sessão de coleta.**
- Auth inválida → HTTP **401** `security_exception` — o cliente declara "chave
  inválida/rotacionada, renove na wiki", nunca segue fingindo.

## 4. Aliases por tribunal

`api_publica_{alias}`: `tjsp`, `tjrj` ✅ verificados · demais TJs (`tjmg`, `tjrs`...), `stj`,
`tst`, `trf1..trf6`, `trt1..trt24` 🟡 confirmar via smoke-test · **STF pode NÃO ter alias
público**. Regra: antes de coletar de um alias novo, smoke-test (`match_all` size:0); se falhar,
não chutar — declarar indisponibilidade.

## 5. Query filtrada por órgão (o filtro central desta vertical)

Filtros numéricos via `term` (`classe.codigo`, `assuntos.codigo`, **`orgaoJulgador.codigo`**);
data via `range` em `dataAjuizamento`; **sempre `track_total_hits: true`**; `sort` obrigatório
para paginar.

```json
{
  "size": 100,
  "track_total_hits": true,
  "query": { "bool": {
    "must":   [ {"term": {"classe.codigo": 7}},
                {"term": {"orgaoJulgador.codigo": 9533}} ],
    "filter": [ {"term": {"grau": "G1"}},
                {"range": {"dataAjuizamento": {"gte": "2023-01-01", "lte": "2024-12-31"}}} ]
  }},
  "sort": [ {"@timestamp": {"order": "asc"}} ]
}
```

## 6. Pegadinhas medidas ao vivo (trava TV6 — todas observadas no cluster real)

1. **`dataAjuizamento` em 2 formatos no MESMO campo** — ISO (`2024-01-26T...`) e cru
   (`20210202175107`). O `range` **só casa com ISO / `yyyy-MM-dd`**. Filtrar em `yyyyMMdd` →
   **0 hits SEM erro** (falha silenciosa). Normalizar a saída para ISO no parser.
2. **Janela máxima `from+size` = 10.000** — acima disso, erro. Usar **`search_after`** com o
   `sort` do último hit da página.
3. **`sort` = SÓ `[{"@timestamp":{"order":"asc"}}]`** — o cluster do DataJud **proíbe fielddata em
   `_id`**: usar `_id` como tie-breaker dá **HTTP 400**.
4. **`hits.total.value` satura em 10.000** sem `track_total_hits: true`.
5. **`movimentos` pode ESTAR AUSENTE** → `source.get("movimentos", [])`, nunca indexar direto.
6. **`orgaoJulgador.codigo` é STRING dentro de `movimentos[]`** (`"10440"`) mas **INT na raiz**
   (`9533`) — cast com cuidado; o filtro desta vertical usa o campo da raiz.
7. **O mesmo processo aparece em graus diferentes** (`_id` = `TJSP_G1_...` vs `TJSP_G2_...`) —
   filtrar por `grau` e nunca dupla-contar 1º com 2º grau.
8. `complementosTabelados` é opcional dentro de cada movimento; `valor`/`codigo` é id numérico,
   não texto.

## 7. Contrato do motor desta vertical

O CLI `perfil_orgao.py` (replicado do padrão `jurimetria-os`, nunca importado em runtime) lista
órgãos candidatos por tribunal/classe e agrega desfechos por `orgaoJulgador.codigo` → JSON com
`n`, IC, período e **data de verificação**. Contrato de status (conferido contra o CLI real):
`ok | sem_rede | erro_api | amostra_insuficiente | orgao_nao_encontrado` — **nunca finge**: sem
rede, sem chave viva (o 401 sai como `erro_api` com hint da wiki de acesso), sem amostra ou com
órgão inexistente, ele declara, não inventa número. Flags: `--tribunal <alias>` · `--classe
<código TPU>` · `--orgao <orgaoJulgador.codigo>` · `--data-verificacao YYYY-MM-DD` (sem o flag,
usa a data do sistema e declara `data_verificacao_fonte: "sistema"`).
