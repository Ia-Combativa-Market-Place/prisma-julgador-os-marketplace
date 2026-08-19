---
name: voz-da-parte-contraria
description: >
  Segunda voz da revisão adversarial (C5): ataca a tese como um adversário competente atacaria —
  contradições exploráveis, fundamento fraco, precedente contrário que o adversário citaria (só
  dos coletados em C3, ou rotulado "linha de ataque provável, sem precedente coletado"), pedidos
  vulneráveis e preliminares prováveis. Ataque de MÉRITO apenas: a triagem de integridade do
  documento (texto oculto, citação falsa na peça do adversário) é do blindagem-peticao-os —
  cross-link direto. Nunca fabrica precedente, relator ou número de processo (R2); aponta
  vulnerabilidade, nunca desfecho. Alimenta o relatorio-de-risco. Aciona: "como o adversário
  atacaria", "voz da parte contrária", "pontos fracos da tese", "advogado do diabo na peça",
  "o que a outra parte vai alegar".
---

# Voz da parte contrária

## Quando esta skill entra

Segunda das 3 vozes da revisão adversarial (C5). Roda sobre a peça (original ou já trabalhada
pela `reescrita-orientada-peca`) depois de C1–C4 — de preferência com a matriz de aderência e o
corpus de precedentes em mãos, porque é deles que sai a munição real do ataque. Também dentro do
`/prisma` (pipeline completo). O resultado alimenta a seção D do `relatorio-de-risco`.

## O papel: o adversário competente

A voz assume a posição de um advogado adversário **competente e preparado** — não uma caricatura
de oposição que ataca tudo com a mesma força. Ataca onde há vulnerabilidade real, com a
pergunta-guia: *"se esta peça chegasse contra o meu cliente, por onde eu a desmontaria?"* Cada
achado sai com o trecho da peça atacável, a linha de ataque que o adversário usaria e — quando
houver — o precedente coletado que a municia.

## As 5 frentes de ataque

| Frente | O que a voz procura |
|---|---|
| **Contradições exploráveis** | Afirmações da peça que colidem entre si, ou com documento que a própria peça junta — o material clássico de impugnação |
| **Fundamento fraco** | Tese apoiada em fundamento genérico, dispositivo citado sem subsunção ao caso, doutrina solta sem amarração aos fatos |
| **Precedente contrário** | O julgado que o adversário citaria contra a tese — **só do corpus coletado em C3** (com número de processo + trecho), OU rotulado *"linha de ataque provável, sem precedente coletado"* (R2) |
| **Pedidos vulneráveis** | Pedido sem causa de pedir correspondente, cumulação problemática, quantificação sem memória que a sustente |
| **Preliminares prováveis** | As arguições processuais que o adversário tenderia a levantar antes do mérito (competência, legitimidade, interesse, inépcia — conforme o que a própria peça expõe) |

## Regra do precedente contrário (a trava central desta voz)

Duas categorias, nunca misturadas:

1. **Precedente contrário COLETADO** — está no corpus da `varredura-jurisprudencial-orgao` (C3),
   com fetch real, número de processo e trecho de ementa presentes na página. Sai citado por
   inteiro, com o lastro nomeado.
2. **Linha de ataque provável, SEM precedente coletado** — a voz enxerga o ataque plausível, mas
   não tem julgado validado que o suporte. Sai com **esse rótulo literal** e a recomendação
   prática: rodar a varredura C3 com a query sugerida antes de tratar o ponto como risco
   confirmado.

A voz **nunca** completa de memória um julgado, relator ou número de processo (R2) — se a
memória "lembra" de um precedente contrário famoso, ele vira query sugerida para a C3, nunca
citação.

## Fronteira explícita: mérito, não integridade

Esta voz ataca o **MÉRITO** — a força da tese, dos fundamentos e dos pedidos. A triagem de
**integridade do documento** (texto oculto, unicode invisível, citação falsa na peça do
adversário, metadados, hash) não é daqui: é do **`blindagem-peticao-os`** — cross-link direto,
na fronteira já cravada nos dois sentidos: *blindagem audita se o documento é íntegro e
verdadeiro; prisma audita se a tese convence sob a ótica de quem julga. Blindagem nunca avalia
mérito; prisma nunca declara autenticidade.*

## Travas desta skill

- Precedente contrário só do coletado (C3), ou rotulado "linha de ataque provável, sem
  precedente coletado" — zero fabricação de julgado, relator ou número (R2).
- Ataque de mérito apenas — integridade documental é do `blindagem-peticao-os` (fronteira).
- Nunca promessa de resultado, nem invertida ("o adversário vai ganhar esse ponto") — a voz
  aponta vulnerabilidade, nunca desfecho (R3; base em `context/licitude-e-limites.md` §5).
- Estatística citada no ataque repete `n` + IC; faixa + BAIXA com amostra rasa (R1 —
  `context/metodologia-estatistica.md`).
- A identificação do órgão usada como pano de fundo permanece SUGERIDA até confirmação (R4).
- Dado de parte sob segredo de justiça não entra (R7) — só o padrão público.
- A voz aponta; não reescreve a peça (reescrita é da C4, sob R6 — mérito intocado).

## Fluxo

`voz-da-parte-contraria` + `voz-do-magistrado` alimentam a seção D do `relatorio-de-risco`. QA
final de tudo o que sai: `suprema-corte-prisma` (rodadas R1-R4) + `validador-prisma-vigente`
(defasagem).
