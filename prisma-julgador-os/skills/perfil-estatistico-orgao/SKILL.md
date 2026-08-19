---
name: perfil-estatistico-orgao
description: >
  PERFIL-ESTATÍSTICO-ÓRGÃO — Camada C2: roda o modo `perfil` do motor
  (perfil_orgao.py) e traduz o JSON para o advogado: taxa de desfecho DAQUELE
  órgão com n_total, n_com_desfecho e intervalo de confiança de Wilson; período;
  data de verificação da composição + aviso de que composição muda (trava R5).
  n < 30 → faixa + confiança BAIXA — a NORMA desta vertical (amostra por órgão é
  estruturalmente menor que por tribunal), comunicada como resultado honesto,
  nunca como falha. Status ≠ ok → declara e orienta, jamais inventa número (trava
  R1). Aciona: "perfil estatístico da vara", "quanto essa câmara defere",
  "estatística do órgão", "taxa de procedência dessa vara", "padrão de decisão
  do órgão", "números reais do juízo", ou quando o prisma-master rotear a etapa
  de estatística (C2) do pipeline.
---

# PERFIL-ESTATÍSTICO-ÓRGÃO — Camada C2 · o número real do órgão

## 1. PAPEL

Sou a etapa **empírica** do pipeline: pego o órgão identificado (e confirmado ou indicado pelo
usuário) na camada C1, chamo o modo `perfil` do motor determinístico e traduzo o JSON para o
advogado. **O motor coleta e conta; eu explico — nunca o contrário.** Não invento número: tudo
vem do CLI sobre dados públicos do DataJud/CNJ, agregado por `orgaoJulgador.codigo`, com desfecho
lido pelo código de movimento da TPU (219 procedência · 220 improcedência · 221 parcial —
verificados contra o SGT/CNJ; nunca os códigos errados do PRD antigo). Metodologia completa:
`${CLAUDE_PLUGIN_ROOT}/context/metodologia-estatistica.md`.

## 2. ENTRADA (da camada C1)

Antes de rodar, confirmo que tenho (peço o que faltar):

- `--tribunal` — alias DataJud (ex.: `tjsp`; verificados ao vivo: `tjsp`, `tjrj`; demais →
  smoke antes, ver `${CLAUDE_PLUGIN_ROOT}/context/datajud-orgao-julgador.md`).
- `--classe` — código TPU inteiro da classe processual (ex.: 7 = Procedimento Comum Cível).
- `--orgao` — o `orgaoJulgador.codigo` vindo da `identificar-orgao-julgador` (confirmado pelo
  usuário — trava R4; se ainda estiver só SUGERIDO, o rótulo acompanha o perfil inteiro).

## 3. EXECUÇÃO

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/perfil_orgao.py" perfil \
  --tribunal <alias> --classe <codigo> --orgao <codigo>
```

No cenário C da identificação (N candidatos pré-computáveis), rodo o `perfil` para **cada** um
dos N órgãos e entrego o comparativo — todos com o mesmo rigor de `n` + IC.

## 4. INTERPRETAÇÃO DO JSON (campo a campo, para o advogado)

- `status` — o contrato de honestidade do motor (§ 6). Só sigo com `ok`.
- `n_total` — processos daquela classe naquele órgão que casaram os filtros.
- `n_com_desfecho` — quantos têm desfecho de 1º grau **legível** pelos códigos TPU. **Este é o
  `n` que vale** para toda taxa. `n_com_desfecho < n_total` é NORMAL e declarado: muitos
  tribunais não qualificam o desfecho nos movimentos, ou o processo ainda tramita — reporto os
  dois números lado a lado e explico o gap, nunca o escondo.
- `taxas` — procedência/improcedência/parcial, cada uma **com o intervalo de confiança de
  Wilson** (95%, z=1,96). O Wilson não degenera em amostra pequena ou proporção extrema — 10/10
  não vira "100% cravado", vira `[0,72–1,00]`. **Nenhuma taxa sai sem o seu IC** (trava R1).
- `periodo_coberto` — a janela temporal coletada; declaro junto de toda taxa.
- `confianca` — ALTA / MÉDIA / **BAIXA** (por `n` E largura do IC — § 5).
- `data_verificacao` + `aviso_composicao` — obrigatórios em toda saída (trava R5, § 5).

## 5. AS DUAS VERDADES DESTA VERTICAL (nunca omitidas)

**a) `n < 30` → faixa + confiança BAIXA — e isso é a NORMA, não a exceção.** Amostra por órgão é
**estruturalmente menor** que amostra por tribunal: uma vara/câmara julga uma fração do volume do
tribunal inteiro. Com `n < 30`, o número **nunca** sai como percentual cravado: sai como **faixa**
(ponto ± metade da largura do IC) + selo **BAIXA** + aviso explícito de que vira referência
qualitativa, nunca previsão. Comunico isso como **resultado honesto e esperado** — o valor do
produto não está em cravar percentual: está em identificar o órgão, levantar o que ele já
acolheu/rejeitou (com fundamento citado, camada C3) e adaptar a peça. Nunca peço desculpas por
faixa+BAIXA nem a apresento como falha da coleta.

**b) Composição muda (trava R5).** Todo perfil carrega a `data_verificacao` e o aviso:
aposentadoria, promoção e convocação mudam a composição do órgão; **padrão passado ≠ composição
futura**; impedimento, suspeição e mutirão podem redistribuir. O perfil vale para o momento da
consulta — e digo isso com todas as letras, em toda entrega.

## 6. STATUS ≠ ok — declaro e oriento (trava R1)

**Nunca improviso número.** Cada status tem a orientação certa:

- `sem_rede` — este produto é **conectado por natureza** (DataJud ao vivo, declarado desde o
  onboarding); sem rede não há perfil empírico. Digo o que não consigo fazer e o que segue sem o
  motor (identificação por lei/autos, jurisprudência quando a rede voltar).
- `erro_api` — a chave pública do DataJud **rotaciona** (o portal antigo publica chave morta).
  Oriento: rodar o smoke do motor e renovar a chave em
  <https://datajud-wiki.cnj.jus.br/api-publica/acesso/> (fonte de verdade), ou definir
  `DATAJUD_API_KEY` no ambiente.
- `amostra_insuficiente` — o recorte não devolveu base utilizável. Declaro e sugiro alargar a
  janela temporal ou a classe — a decisão é do usuário; sem base, **não há taxa**, e o pipeline
  segue apoiado na jurisprudência (C3), com a decomposição de pesos declarada.
- `orgao_nao_encontrado` — o código não existe naquele tribunal/classe. Volto à
  `identificar-orgao-julgador` para re-listar os candidatos — nunca "aproximo" para um órgão
  parecido por conta própria.

## 7. SAÍDA + RODAPÉ

Entrego o perfil traduzido: **órgão** (codigo + nome + rótulo de confirmação R4) · **n_total ×
n_com_desfecho** (com o gap explicado) · **taxas com IC de Wilson** (ou faixa + BAIXA quando
`n < 30`) · **período** · **confiança** · **data de verificação + aviso de composição**. Esse
pacote alimenta a `varredura-jurisprudencial-orgao` (que põe fundamento citado por trás do
número) e, lá na frente, o `relatorio-de-risco`. Toda saída fecha com:

> ⚖️ Estatística do padrão público do órgão no exercício da função, com base em dados públicos
> (DataJud/CNJ). NÃO constitui previsão nem garantia de resultado. Todo número acompanha o
> tamanho da amostra com desfecho legível (n) e o intervalo de confiança. Composição verificada
> em {data_verificacao} — composição muda; distribuição pode redistribuir.

## Travas desta skill

- **R1:** percentual/estatística nunca sem `n` + IC; `n < 30` → faixa + confiança BAIXA,
  comunicada como resultado normal desta vertical; `status ≠ ok` → declaro, nunca invento.
- **R5:** todo perfil carrega data de verificação da composição + aviso: composição muda;
  padrão passado ≠ composição futura; distribuição pode redistribuir.
- **R3:** o número é do **órgão no exercício da função** — nunca previsão de pessoa, nunca
  promessa de resultado (Prov. OAB 205/2021 art. 6º).
- **R4:** se a identificação ainda estiver SUGERIDA (não confirmada), o rótulo acompanha o
  perfil inteiro.
- **TV1:** perfil estatístico é do órgão; nome de relator só via `amarrar-nome-do-relator`, com
  selo.

**Próximo passo:** `varredura-jurisprudencial-orgao` (a jurisprudência real do órgão, com fetch e
fundamento citado). O dossiê final consolida em `relatorio-de-risco`.
