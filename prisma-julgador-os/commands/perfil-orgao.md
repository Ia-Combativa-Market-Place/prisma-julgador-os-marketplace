---
description: Identifica o órgão julgador (sugerido — você confirma) e monta o perfil estatístico real, com n e intervalo de confiança.
---

# /perfil-orgao

Só as duas primeiras camadas: **quem vai julgar** e **como esse órgão costuma decidir**.

**Skills a acionar:** `identificar-orgao-julgador` → `perfil-estatistico-orgao` (com
`amarrar-nome-do-relator` quando houver fonte que amarre o nome — STJ/STF têm filtro nativo;
1º/2º grau depende da consulta pública do tribunal, e o produto declara a fonte que usou).

O que sai: o órgão (vara/câmara) com a regra de distribuição aplicada (vara única · prevenção ·
sorteio entre N candidatos conhecidos), a taxa de desfecho DAQUELE órgão com `n` + IC + período, e
a **data de verificação da composição** (composição muda — R5). Amostra rasa vira faixa + confiança
BAIXA: resultado honesto e normal nesta vertical, não falha.

A identificação é sempre **sugerida** — você confirma ou indica (R4). Sem rede ou sem retorno do
DataJud, o motor declara `sem_rede`/`erro_api` — nunca inventa número.
