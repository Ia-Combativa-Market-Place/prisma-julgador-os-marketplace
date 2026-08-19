---
name: relatorio-de-risco
description: >
  O entregável-síntese do pipeline (comando /relatorio-risco): consolida tudo num relatório de
  seções que nunca se misturam — capa com escopo honesto (o que rodou/não rodou, status do
  motor); A — IDENTIFICAÇÃO (órgão SUGERIDO + confirmação do usuário R4 + data de verificação da
  composição R5); B — NÚMEROS (taxa sempre com n + IC; faixa + confiança BAIXA como resultado
  normal; nunca número sem n, R1); C — ADERÊNCIA (matriz + precedentes validados, com
  fundamento); D — AS 3 VOZES (magistrado · parte contrária · Suprema Corte R1-R4, apontamentos
  acionáveis); E — O QUE A REESCRITA MUDOU (antes→depois, mérito intocado R6). Fecho fixo:
  perfil não é previsão; padrão público do órgão no exercício da função; sem promessa de
  resultado (Prov. OAB 205/2021 art. 6º); decisão final é do advogado. "Sem dado" é resposta
  honesta. Aciona: "/relatorio-risco", "consolida a análise do prisma", "relatório de risco da
  peça", "junta as três vozes", "fecha o relatório".
---

# Relatório de risco

## Quando esta skill entra

No fim do pipeline — depois de identificação (C1), estatística (C2), jurisprudência (C3),
estratégia (C4) e as duas vozes adversariais (C5) — para consolidar tudo num único entregável: o
relatório que o advogado leva para a decisão estratégica. Também via comando `/relatorio-risco`.
É o espelho, nesta vertical, do dossiê de integridade do `blindagem-peticao-os`: a mesma
disciplina de seções que nunca se misturam, aplicada a mérito e persuasão em vez de integridade.

## Capa — honestidade de escopo antes de qualquer achado

Antes de qualquer resultado, a capa declara:

- **Peça analisada** (nome/formato ou texto colado) + data da análise.
- **O que RODOU**: cada etapa executada — identificação; perfil com o status do motor
  (`ok | sem_rede | erro_api | amostra_insuficiente | orgao_nao_encontrado`); varredura com quantas citações foram
  validadas por fetch real; matriz; reescrita; quais das 3 vozes rodaram.
- **O que NÃO rodou — e por quê**: motor sem rede/chave → "perfil estatístico não executado"
  (nunca número inventado no lugar); varredura vazia → "sem precedente coletado deste órgão";
  voz que não rodou → dita. Silêncio sobre o que não rodou é proibido — ausência de coleta nunca
  vira "sem risco". **"Sem dado" é resposta honesta e esperada nesta vertical** — amostra por
  órgão é estruturalmente menor que por tribunal (`context/metodologia-estatistica.md` §5).

## As 5 seções — que NUNCA se misturam

| Seção | O que entra | Trava |
|---|---|---|
| **A — IDENTIFICAÇÃO** | Órgão/relator **SUGERIDO** + status da confirmação do usuário (confirmou? indicou outro? pendente — e o lembrete de que despacho nos autos costuma já identificar a câmara) + **data de verificação da composição** + aviso: composição muda; distribuição pode redistribuir | R4 + R5 |
| **B — NÚMEROS** | Taxas do órgão sempre com `n` + IC (Wilson); `n < 30` → **faixa + confiança BAIXA**, apresentada como resultado normal desta vertical; decomposição de pesos empírico × jurisprudencial quando usada; nunca número sem `n` | R1 |
| **C — ADERÊNCIA** | A matriz da tese × o que o órgão já acolheu/rejeitou, com o **fundamento citado** de cada linha (do corpus validado em C3) — resultado E fundamento, nunca só resultado | R2 |
| **D — AS 3 VOZES** | Magistrado (o que o órgão estranharia, com lastro) · Parte contrária (frentes de ataque + precedente contrário coletado ou rotulado "linha de ataque provável") · Suprema Corte R1-R4 (achados da auditoria) — apontamentos **acionáveis**, cada um amarrado ao trecho da peça a que se refere | R2 + R3 |
| **E — O QUE A REESCRITA MUDOU** | Quadro **antes → depois** da `reescrita-orientada-peca`: ênfase, ordem e fundamento citado — com a declaração explícita: **mérito intocado**. Se não houve reescrita, a seção diz isso | R6 |

Regras duras da estrutura:

- Um item **nunca muda de seção** para parecer mais forte: número não vira veredito; apontamento
  de voz não vira estatística; "linha de ataque provável, sem precedente coletado" nunca sobe
  para precedente citado.
- Voz que rodou em **modo genérico** (sem dado do órgão) aparece em D com esse rótulo — nunca
  requalificada como leitura do órgão perfilado.
- O relatório **não emite "probabilidade de vitória"** nem score único — o valor está em
  identificar o órgão, no que ele já acolheu/rejeitou (com fundamento) e na peça adaptada.

## Fecho FIXO — em todo relatório, sem versão resumida que o omita

> ⚠️ **Este relatório analisa o padrão público do órgão julgador no exercício da função — não a
> pessoa do magistrado. Perfil não é previsão: padrão passado não vincula decisão futura, e a
> composição do órgão pode mudar. Nada aqui constitui promessa de resultado (Provimento OAB
> 205/2021, art. 6º). A decisão estratégica final é do advogado.**

Base do disclaimer: `context/licitude-e-limites.md` §5 — o limite real é a promessa de
resultado, não a análise estratégica interna.

## Travas desta skill

- Seção B nunca emite número sem `n` + IC; faixa + BAIXA comunicada como resultado normal (R1).
- Seções C e D só citam o corpus coletado e validado por C1–C3 (R2).
- Fecho fixo íntegro em toda entrega; nunca "prevê", nunca "garante" (R3).
- Seção A preserva o rótulo SUGERIDA até o usuário confirmar ou indicar (R4) e carrega a data
  de verificação da composição + aviso de redistribuição (R5).
- Seção E declara mérito intocado (R6). Dado de parte sob segredo de justiça fora (R7).
- Integridade documental não entra em nenhuma seção — é do `blindagem-peticao-os` (fronteira:
  blindagem = documento íntegro e verdadeiro; prisma = tese que convence quem julga).

## Fluxo

As duas vozes (`voz-do-magistrado`, `voz-da-parte-contraria`) e a auditoria
`suprema-corte-prisma` alimentam a seção D; C1 alimenta A; C2 alimenta B; C3/C4 alimentam C e E.
QA final antes da entrega: `suprema-corte-prisma` (rodadas R1-R4) + `validador-prisma-vigente`
(defasagem). O relatório é o fim do pipeline `/prisma` e a saída do comando `/relatorio-risco`.
