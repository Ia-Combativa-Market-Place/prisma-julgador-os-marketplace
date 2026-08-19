#!/usr/bin/env bash
# smoke_test.sh — prova AO VIVO do motor do prisma-julgador-os contra o DataJud real (CNJ).
#
# Roda EM ORDEM:
#   (a) smoke_test() do client — a chave publica esta viva?
#   (b) candidatos tjsp classe 7 — universo com >= 2 orgaos com contagem > 0
#   (c) perfil do orgao mais frequente de (b) — n_total > 0 + wilson/IC + data_verificacao
#   (d) ISCA NEGATIVA: perfil --orgao 999999999 -> orgao_nao_encontrado|amostra_insuficiente,
#       NENHUM campo de taxa
#   (e) ISCA DE CHAVE: DATAJUD_API_KEY invalida -> status erro_api, nunca numero
#
# PASS/FAIL por check; exit 1 se qualquer um falhar. So escreve em arquivos mktemp.

set -u
cd "$(dirname "$0")/.."

PY=python3
CLI="scripts/perfil_orgao.py"
FALHAS=0

J_CAND="$(mktemp -t prisma-cand)"
J_PERF="$(mktemp -t prisma-perf)"
J_ISCA="$(mktemp -t prisma-isca)"
J_REDE="$(mktemp -t prisma-rede)"

check() {  # check <rc> <nome>
  if [ "$1" -eq 0 ]; then
    echo "PASS — $2"
  else
    echo "FAIL — $2"
    FALHAS=$((FALHAS + 1))
  fi
}

echo "== smoke do motor prisma-julgador-os contra o DataJud REAL (api-publica.datajud.cnj.jus.br) =="

# ---------- (a) chave viva ----------
"$PY" - <<'EOF'
import sys
sys.path.insert(0, "scripts")
from lib import datajud_client as dj
ok, msg = dj.smoke_test("tjsp")
print(f"   client.smoke_test(tjsp): {msg}")
sys.exit(0 if ok else 1)
EOF
check $? "(a) smoke_test do client — chave viva no DataJud"

# ---------- (b) candidatos ----------
"$PY" "$CLI" candidatos --tribunal tjsp --classe 7 > "$J_CAND"
"$PY" - "$J_CAND" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["status"] == "ok", f"status={d['status']} erro={d.get('erro')}"
vivos = [c for c in d["candidatos"] if c["n_processos"] > 0]
assert len(vivos) >= 2, f"so {len(vivos)} orgaos com contagem > 0"
top = vivos[0]
print(f"   universo: {d['n_candidatos']} orgaos candidatos (metodo={d['metodo']}, "
      f"total tjsp/classe7={d['n_processos_total']})")
print(f"   top: codigo={top['codigo']} nome={top['nome']!r} n={top['n_processos']}")
EOF
check $? "(b) candidatos tjsp classe 7 — >=2 orgaos com contagem > 0"

ORGAO_TOP="$("$PY" -c "import json;d=json.load(open('$J_CAND'));print(d['candidatos'][0]['codigo'])" 2>/dev/null || echo "")"
if [ -z "$ORGAO_TOP" ]; then
  echo "FAIL — (b') nao consegui extrair o orgao mais frequente; checks (c)/(e) sem alvo"
  FALHAS=$((FALHAS + 1))
  ORGAO_TOP=0
fi

# ---------- (c) perfil do orgao mais frequente ----------
"$PY" "$CLI" perfil --tribunal tjsp --classe 7 --orgao "$ORGAO_TOP" --max 300 > "$J_PERF"
"$PY" - "$J_PERF" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["status"] == "ok", f"status={d['status']} detalhe={d.get('detalhe')} erro={d.get('erro')}"
assert d["n_total"] > 0, f"n_total={d['n_total']}"
assert "taxas" in d and "wilson" in d["taxas"]["procedencia"], "sem bloco wilson nas taxas"
ic = d["taxas"]["procedencia"]["wilson"]["ic95"]
assert isinstance(ic, list) and len(ic) == 2, f"ic95 malformado: {ic}"
assert "wilson" in d["taxa_exito_polo"], "taxa_exito_polo sem wilson"
assert d.get("data_verificacao"), "sem data_verificacao"
o = d["orgao"]
print(f"   orgao {o['codigo']} {o['nome']!r}: n_total={d['n_total']} "
      f"n_com_desfecho={d['n_com_desfecho']} confianca={d['confianca']}")
print(f"   taxa procedencia={d['taxas']['procedencia']['taxa']} IC95={ic} "
      f"exito({d['polo']}) faixa={d['taxa_exito_polo']['faixa']}")
print(f"   periodo={d['periodo_coberto']} data_verificacao={d['data_verificacao']} "
      f"(fonte={d['data_verificacao_fonte']})")
EOF
check $? "(c) perfil do orgao mais frequente — n_total>0 + wilson/IC + data_verificacao"

# ---------- (d) isca negativa: orgao inexistente ----------
"$PY" "$CLI" perfil --tribunal tjsp --classe 7 --orgao 999999999 > "$J_ISCA"
"$PY" - "$J_ISCA" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["status"] in ("orgao_nao_encontrado", "amostra_insuficiente"), f"status={d['status']}"
proibidos = [k for k in ("taxas", "taxa_exito_polo", "confianca") if k in d]
assert not proibidos, f"campos de taxa presentes num nao-encontrado: {proibidos}"
assert "faixa" not in json.dumps(d), "faixa presente num nao-encontrado"
print(f"   status={d['status']} (declarado, zero numero inventado)")
EOF
check $? "(d) isca negativa orgao 999999999 — status declarado, NENHUM campo de taxa"

# ---------- (e) isca de chave: API key invalida ----------
DATAJUD_API_KEY="chave-invalida-isca" "$PY" "$CLI" perfil --tribunal tjsp --classe 7 --orgao "$ORGAO_TOP" > "$J_REDE"
"$PY" - "$J_REDE" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["status"] == "erro_api", f"status={d['status']}"
proibidos = [k for k in ("taxas", "taxa_exito_polo", "confianca", "n_total") if k in d]
assert not proibidos, f"numeros emitidos com chave invalida: {proibidos}"
assert d.get("hint"), "sem hint da wiki de acesso"
print(f"   status=erro_api hint={d['hint']}")
EOF
check $? "(e) isca de chave invalida — status erro_api + hint, nunca numero"

rm -f "$J_CAND" "$J_PERF" "$J_ISCA" "$J_REDE"

echo "=="
if [ "$FALHAS" -eq 0 ]; then
  echo "SMOKE: TODOS OS CHECKS PASSARAM (5/5) — motor provado contra o DataJud real"
  exit 0
else
  echo "SMOKE: $FALHAS check(s) FALHARAM"
  exit 1
fi
