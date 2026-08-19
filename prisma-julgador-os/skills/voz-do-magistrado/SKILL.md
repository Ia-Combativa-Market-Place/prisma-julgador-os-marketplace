---
name: voz-do-magistrado
description: >
  Primeira voz da revisão adversarial (C5): lê a peça como o ÓRGÃO PERFILADO a leria — nunca a
  pessoa física do juiz. Insumos obrigatórios: perfil estatístico do órgão (C2), precedentes
  validados (C3) e matriz de aderência (C4); a voz nunca inventa "esse órgão não gosta de X" sem
  lastro coletado — sem dado do órgão, a leitura é a de um julgador diligente genérico e isso é
  dito na primeira linha. Saída: o que o órgão tenderia a estranhar/rejeitar (com o
  precedente/fundamento que motivou cada apontamento), trechos que pedem reforço e o que já está
  alinhado. Toda saída abre com o rótulo "leitura simulada com base no padrão público coletado —
  não é manifestação do magistrado" (R3: nunca perfila a pessoa; nunca prevê). Alimenta o
  relatorio-de-risco. Aciona: "como o juiz vai ler isso", "leitura do magistrado", "o que a
  câmara vai achar da peça", "voz do magistrado", "revisão pela ótica do órgão".
---

# Voz do magistrado

## Quando esta skill entra

Primeira das 3 vozes da revisão adversarial (C5). Roda depois que o pipeline coletou o lastro:
órgão identificado (C1), perfil estatístico (C2), jurisprudência validada (C3) e matriz de
aderência (C4) — sobre a peça original ou já trabalhada pela `reescrita-orientada-peca`. Também
dentro do `/prisma` (pipeline completo). O resultado alimenta a seção D do `relatorio-de-risco`.

## O que esta voz É — e o que ela NUNCA é

É uma **leitura simulada do padrão público do órgão no exercício da função** — construída
exclusivamente sobre o que C1–C3 coletaram. Nunca é:

- **previsão** de como o julgador vai decidir (trava R3 — Provimento OAB 205/2021, art. 6º; base
  em `context/licitude-e-limites.md` §5: o limite real é a promessa de resultado, não a análise);
- **perfil da pessoa física** do magistrado — gosto pessoal, vida privada, ideologia (R3);
- **manifestação do magistrado** — e toda saída carrega o rótulo fixo abaixo, sem versão
  resumida que o omita.

> **Rótulo fixo (abre toda saída desta voz):** *"Leitura simulada com base no padrão público
> coletado — não é manifestação do magistrado, nem previsão de decisão."*

## Insumos obrigatórios (a voz não inventa)

| Insumo | Origem | Se faltar |
|---|---|---|
| Perfil estatístico do órgão (taxas com `n` + IC) | `perfil-estatistico-orgao` (C2) | Modo genérico declarado (abaixo) |
| Precedentes validados com fetch real | `varredura-jurisprudencial-orgao` (C3) | Modo genérico declarado |
| Matriz de aderência da tese | `matriz-aderencia-tese` (C4) | Roda sem o cruzamento tese×órgão — e diz |

**A regra que governa tudo (R2):** a voz **nunca** afirma "este órgão não gosta de X" ou "esta
câmara rejeita Y" sem que exista, no corpus coletado, o precedente ou o número que motivou o
apontamento. Cada apontamento nomeia o seu lastro — número de processo + trecho de ementa (do
corpus C3) ou taxa com `n` + IC (do C2). A voz não completa nada de memória.

## Modo genérico — declarado, nunca disfarçado

Sem dado do órgão (motor com `amostra_insuficiente`/`sem_rede`/`erro_api`, varredura vazia ou
órgão ainda não confirmado), a leitura é a de um **julgador diligente genérico** — atenção à
fundamentação, à coerência entre causa de pedir e pedido, à prova do que se alega — **e a saída
diz isso na primeira linha**: *"Sem dado coletado deste órgão — leitura de julgador diligente
genérico, não do órgão perfilado."* O modo genérico não cita precedente (não há corpus) e nunca
finge especificidade. "Sem dado" é resultado honesto e esperado nesta vertical
(`context/metodologia-estatistica.md` §5: amostra por órgão é estruturalmente menor).

## Saída — 3 blocos, cada um com lastro

1. **O que este órgão tenderia a estranhar ou rejeitar** — cada ponto acompanhado do precedente
   ou fundamento coletado que o motivou. Sem lastro, o ponto não entra neste bloco (pode, no
   máximo, aparecer como observação de julgador diligente genérico, rotulada como tal).
2. **Trechos que pedem reforço** — onde a peça diverge da linha que o órgão acolhe (da matriz
   C4), com o fundamento já validado que preencheria o gap. A voz aponta; quem reescreve é a
   `reescrita-orientada-peca` (C4), sob R6.
3. **O que está alinhado** — o que a peça já faz na linha do órgão, também com lastro: alinhado
   COM o quê (precedente ou taxa citados).

Todo número repetido nesta voz sai com `n` + IC; com `n < 30`, como faixa + confiança BAIXA,
comunicada como resultado normal (R1 — `context/metodologia-estatistica.md`).

## Travas desta skill

- Nenhum apontamento específico do órgão sem lastro coletado (R2); sem dado → modo genérico
  declarado na primeira linha.
- Rótulo fixo em toda saída; nunca "prevê", nunca "garante" (R3).
- A identificação usada aqui permanece **SUGERIDA** até o usuário confirmar ou indicar (R4) — a
  voz repete o status que recebeu da C1, nunca o apaga.
- Perfil citado repete a **data de verificação da composição** + aviso de que composição muda e
  distribuição pode redistribuir (R5).
- Número nunca sem `n` + IC; faixa + BAIXA é a norma com amostra rasa (R1).
- Dado de parte sob segredo de justiça não entra (R7) — só o padrão público do órgão.
- Mérito da tese intocado: esta voz aponta, não reescreve (reescrita é da C4, sob R6).

## Fluxo

`voz-do-magistrado` + `voz-da-parte-contraria` alimentam a seção D do `relatorio-de-risco`.
QA final de tudo o que sai: `suprema-corte-prisma` (rodadas R1-R4) + `validador-prisma-vigente`
(defasagem). A peça em si nasce nos plugins de domínio; a integridade documental (texto oculto,
citação falsa) é do `blindagem-peticao-os` — fronteira, nunca duplicação.
