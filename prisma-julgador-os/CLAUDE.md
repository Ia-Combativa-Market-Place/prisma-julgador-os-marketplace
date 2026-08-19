# prisma-julgador-os — regras internas

## Identidade
**Ferramenta transversal CONECTADA** (DataJud ao vivo — quebra o standalone de propósito, como o
`jurimetria-os`, e declara). A peça lida pelo prisma de quem vai julgá-la: identificar o órgão →
perfil estatístico real → jurisprudência filtrada por relator → matriz de aderência → reescrita
orientada → revisão adversarial em 3 vozes. Orquestrador `prisma-master`. 14 skills em 7 camadas.
Autoria "IA Combativa". Público: advogado (todas as áreas).

## Invioláveis (as 7 travas R-PRISMA — `context/travas-prisma.md`)
1. **Percentual/estatística nunca sem `n` + IC**; `n < 30` → faixa + confiança BAIXA, comunicada
   como resultado normal desta vertical (amostra por órgão < amostra por tribunal, por estrutura).
2. **Zero fabricação** de precedente, relator ou número de processo — fetch real sempre; as camadas
   de julgamento (C4-C5) só citam o que C1-C3 coletaram.
3. **Nunca promessa de resultado; nunca perfila a pessoa física fora do exercício da função.**
   Nome, copy e toda saída blindados contra "prevê o juiz X" (Provimento OAB 205/2021 art. 6º).
4. **Humildade obrigatória** (decisão do Doc): identificação de órgão/relator é sempre SUGERIDA —
   o usuário confirma ou indica; despacho nos autos costuma já identificar a câmara.
5. **Todo perfil carrega data de verificação da composição** + aviso: composição muda; padrão
   passado ≠ composição futura; distribuição pode redistribuir.
6. **Reescrita orientada nunca troca o mérito** da tese — só ênfase, ordem e fundamento citado.
7. **Segredo de justiça de dado de parte nunca é contornado** — o produto opera sobre o padrão
   público do órgão, não sobre autos sigilosos.

## Motor — determinístico coleta e conta; LLM julga (nunca o contrário)
`scripts/` replica (nunca importa em runtime) o motor provado do `jurimetria-os`:
`lib/datajud_client.py` (stdlib puro; chave pública rotaciona → `smoke_test()` antes de confiar) ·
`lib/estatistica.py` (Wilson) · `lib/desfecho.py`/`lib/tpu.py` (TPU 219/220/221) ·
`perfil_orgao.py` (CLI novo: candidatos por tribunal/classe + agregação por
`orgaoJulgador.codigo` → JSON `status: ok|sem_rede|erro_api|amostra_insuficiente|orgao_nao_encontrado` + n + IC + data
de verificação — **nunca finge**; sem rede/chave, declara). Só as camadas C1-C3 tocam dado real e
podem gerar número; C4-C5 são julgamento e não inventam nada.

## Defasagem (`context/travas-defasagem.md` — governa o `validador-prisma-vigente`)
DataJud NÃO tem nome de juiz (só `orgaoJulgador`) · chave pública rotaciona · PL 2338/2023 em
tramitação (nunca "lei vigente") · Res. CNJ 332→615 regem o Judiciário, não o advogado · lei
francesa não se aplica ao Brasil (contraste, nunca risco local) · pegadinhas medidas do client ·
sem precedente STJ/STF sobre perfilamento por legaltech (gap honesto — nunca "chancelado").

## Fronteiras — apontar, nunca duplicar
`blindagem-peticao-os` (a central, cravada nos dois sentidos: blindagem = o documento é íntegro e
verdadeiro; prisma = a tese convence sob a ótica de quem julga; blindagem nunca avalia mérito,
prisma nunca declara autenticidade) · `jurimetria-os` (estatística agregada por tribunal; o prisma
foca o órgão) · `juris-adv-os` (validação de citação avulsa; mesma disciplina, filtrada por
relator) · plugins de domínio (a peça nasce neles) · v0.2: cross-link R5 nas 22 `suprema-corte-*`
(pós-validação, texto, nunca execução).

## Regras técnicas de plugin
- Pasta de skill contém **apenas** `SKILL.md`.
- `SKILL.md` ≤ 11.264 bytes · `description` ≤ 1024 caracteres.
- `hooks.json` no schema **WRAPPED** com `SessionStart` rodando `echo` — **nunca `python`**.
- `plugin.json` com os 4 campos canônicos. PT-BR com acentuação correta.

## Gate antes de qualquer entrega
`bash PLAYBOOK/templates/gate-cowork.sh plugin-prisma <marketplace>` — FAIL não empacota.
+ **smoke do motor AO VIVO contra o DataJud real** (contagens reais, n+IC) + isca negativa (órgão
inexistente → erro declarado, nunca número inventado) + QA adversarial nas 14 skills.
Entregáveis do Desktop **em pasta** `~/Desktop/Prisma-Julgador-OS-v0.1.0-KIRVANO/`.
