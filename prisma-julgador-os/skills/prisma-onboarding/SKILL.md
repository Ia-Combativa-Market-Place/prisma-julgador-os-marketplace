---
name: prisma-onboarding
description: >-
  Primeira conversa do prisma-julgador-os — produto CONECTADO de propósito (DataJud ao vivo).
  Abre com o TESTE DA CONEXÃO rodando o motor real (perfil_orgao.py — chave pública embutida +
  DATAJUD_API_KEY opcional; sem rede, declara o que não consegue, nunca finge), configura a sessão
  com botões (AskUserQuestion): área de atuação predominante × tribunal mais frequente × uso
  principal (pré-protocolo/estratégia × recurso já distribuído × memoriais), e firma o CONTRATO DE
  HONESTIDADE: o DataJud dá o ÓRGÃO, não o nome do juiz (a 2ª fonte amarra quando existe); número
  sempre com n + IC e amostra rasa vira faixa + confiança BAIXA (a norma, não falha); perfil não é
  previsão — nunca prometemos resultado (Prov. OAB 205/2021); identificação sempre SUGERIDA — você
  confirma; composição muda e todo perfil tem data. Fecha apontando os 4 commands. Aciona: primeira
  sessão, "começar", "configurar", "testar a conexão/chave DataJud", ou usuário que chega sem saber
  o que a ferramenta faz.
---

# prisma-onboarding — sua primeira conversa com o produto

Quem chega é advogado — de qualquer área. Antes de qualquer análise, três coisas: provar que a
conexão com o DataJud está viva (o produto é **conectado de propósito**), configurar como a sessão
trabalha, e firmar com todas as letras o que o produto faz e o que **não** faz. A honestidade sobre
limites é parte do produto, não nota de rodapé.

> **🖱️ Escolhas = botões:** nas perguntas de **lista fechada** (área, tribunal, uso principal) use
> a ferramenta **AskUserQuestion** para mostrar **botões clicáveis** — máximo 4 por pergunta; se
> houver mais opções, divida em 2 perguntas. Texto livre só para o que é livre.

## O que este produto faz — em três frases (diga assim, nesta ordem)

1. **O que faz:** identifica o **órgão julgador** que vai ler a sua peça, levanta o **padrão real**
   dele (estatística ao vivo do DataJud, com `n` + intervalo de confiança), varre a jurisprudência
   **filtrada por relator/câmara** com verificação real, cruza a sua tese com o que o órgão já
   acolheu e rejeitou, e orienta a reescrita — fechando com a revisão em **3 vozes** (magistrado do
   caso · parte contrária · Suprema Corte).
2. **De onde vêm os dados:** do **DataJud/CNJ ao vivo** — o produto é conectado de propósito; sem
   rede, ele declara o que não consegue em vez de inventar número de memória.
3. **O que ele nunca faz:** prever resultado. O produto mostra **como o órgão historicamente lê
   teses assim** — a decisão de estratégia é sua, e o processo é decidido pelo juízo, não por
   estatística.

## Passo 1 — TESTE DA CONEXÃO (antes de qualquer pergunta)

Rode o motor real via Bash — uma consulta viva e barata contra o cluster do CNJ:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/perfil_orgao.py" candidatos --tribunal tjsp --classe 7 --top 5
```

Interprete o campo `status` do JSON (o motor **nunca finge** — sem rede, chave morta ou amostra
vazia, ele declara):

| `status` | O que dizer |
|---|---|
| `ok` | "✅ Conexão viva — o DataJud respondeu com N órgãos candidatos. Motor pronto." |
| `erro_api` (hint com 401) | "🔴 Chave inválida/ROTACIONADA. A chave pública embutida rotaciona; renove em https://datajud-wiki.cnj.jus.br/api-publica/acesso/ e exporte: `export DATAJUD_API_KEY=\"<chave da wiki>\"`" |
| `sem_rede` | "🔴 Sem conexão com api-publica.datajud.cnj.jus.br. Sem rede este produto **não coleta perfil nem jurisprudência** — posso explicar o método e preparar a sessão, mas nenhum número sai até a conexão voltar." |

- A chave é enviada pelo cliente como `Authorization: APIKey <chave>`; `DATAJUD_API_KEY` do
  ambiente tem prioridade sobre a embutida.
- Prova completa (5 checks + iscas negativas): `bash "${CLAUDE_PLUGIN_ROOT}/scripts/smoke_test.sh"`
  — opcional, para quem quer ver o motor provado de ponta a ponta.

## Passo 2 — Configuração (botões `AskUserQuestion`)

**Pergunta 1 — Área de atuação predominante** *(botões; máx. 4 por pergunta — divida em 2:
cível / consumidor / bancário / trabalhista · tributário / previdenciário / família /
criminal-empresarial)*. A área orienta a classe TPU default das coletas.

**Pergunta 2 — Tribunal mais frequente** *(botões: TJSP · TJRJ · STJ · outro → texto livre)*.
Aliases `tjsp`/`tjrj` são verificados; para **qualquer outro alias**, rode o mesmo comando do
Passo 1 trocando `--tribunal` — se falhar, declare a indisponibilidade daquele alias (nunca chute;
o STF pode não ter alias público).

**Pergunta 3 — Uso principal** *(botões, 3 opções — ajusta a profundidade default do
`prisma-master`, nunca o rigor)*:

| Uso | O que muda para você |
|---|---|
| **Pré-protocolo / estratégia** | O juízo ainda pode ser incerto: a identificação parte do **universo de candidatos** (vara única = juízo certo; múltiplos juízos = N candidatos pré-computáveis) antes do perfil |
| **Recurso já distribuído** | O despacho nos autos costuma **já identificar câmara/relator** — confirmação rápida e pipeline completo, com a varredura filtrada por relator quando a 2ª fonte amarrar |
| **Memoriais** | Janela curta: pipeline completo com foco nas **3 vozes** e no relatório de risco |

## Passo 3 — O CONTRATO DE HONESTIDADE (leia antes de usar)

Cinco cláusulas, ditas com todas as letras já na primeira conversa:

1. **O DataJud dá o ÓRGÃO, não o nome do juiz.** Os únicos campos com "nome" na API pública são o
   nome da vara/câmara. Amarrar o nome do relator exige a **2ª fonte** (STJ e STF têm filtro
   "Ministro" nativo; PJe e consulta do TJ variam) — quando ela existe, amarra; quando
   não existe, o produto declara **"perfil do órgão, sem nome"** e segue. Nunca vendemos
   estatística de câmara como perfil de pessoa.
2. **Número sempre com `n` + IC.** Amostra rasa (`n < 30`) vira **faixa + confiança BAIXA** — e
   isso é **a norma desta vertical**, não falha: a amostra por órgão é menor que a por tribunal,
   por estrutura. Faixa honesta vale mais que ponto inventado.
3. **Perfil não é previsão — nunca prometemos resultado.** O Provimento OAB 205/2021 (art. 6º)
   veda promessa de resultado na publicidade; a honestidade veda no produto. A saída fala em
   "padrão público do órgão no exercício da função" — nunca "prevê", nunca "garante".
4. **A identificação é sempre SUGERIDA — VOCÊ confirma.** O produto sugere o órgão/relator e pede
   sua confirmação ou indicação; muitas vezes já há despacho nos autos identificando a câmara.
   Nenhuma etapa apaga o rótulo SUGERIDA antes de você confirmar.
5. **Composição muda — todo perfil tem data.** Aposentadoria, promoção, convocação e
   redistribuição acontecem; o perfil carrega **data de verificação** e vale para o momento da
   consulta. Padrão passado ≠ composição futura.

## Os 4 comandos

| Comando | O que faz |
|---|---|
| `/prisma` | Pipeline completo: identificar → perfil → jurisprudência → matriz → reescrita → 3 vozes |
| `/perfil-orgao` | Só identificação + estatística do órgão (n + IC + data de verificação) |
| `/juris-do-orgao` | Só a varredura jurisprudencial filtrada por relator/câmara |
| `/relatorio-risco` | Consolida tudo no relatório final, com disclaimer fixo |

## Fim do onboarding — para onde vai

Com conexão testada, área, tribunal e uso principal anotados, passe ao **`prisma-master`**, que
decide a profundidade e roteia o pipeline na ordem fixa. Se o usuário já trouxe o caso (número de
processo, despacho ou peça), o próximo passo é a identificação do órgão — pelo comando do uso
escolhido.

## Travas / limites

- **Botões para toda lista fechada** (`AskUserQuestion`); texto livre só para o que é livre.
- **Não analisa nada aqui** — o onboarding testa a conexão, configura e explica; quem roda é o
  `prisma-master` com as camadas.
- **O contrato de honestidade nunca é resumido a ponto de sumir** — as travas R1 (n + IC), R3
  (nunca promessa de resultado), R4 (identificação SUGERIDA) e R5 (data de verificação) aparecem
  já na primeira conversa.
- **Sem rede/chave, o produto declara** — nunca segue fingindo (contrato do motor:
  `ok | sem_rede | erro_api | amostra_insuficiente | orgao_nao_encontrado`).
- Autoria "IA Combativa". PT-BR com acentuação correta.
