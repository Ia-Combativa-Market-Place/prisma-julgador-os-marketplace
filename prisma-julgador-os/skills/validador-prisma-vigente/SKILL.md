---
name: validador-prisma-vigente
description: >-
  Aplica as 7 travas de defasagem (TV1-TV7 de context/travas-defasagem.md) antes de qualquer
  entrega do prisma-julgador-os: DataJud não tem nome de juiz — perfil individual exige a 2ª fonte,
  senão a entrega declara "perfil do órgão" (TV1); a chave pública rotaciona — smoke_test antes de
  confiar em qualquer número (TV2); PL 2338/2023 em tramitação, nunca citado como lei vigente
  (TV3); Res. CNJ 332/2020→615/2025 regem o Judiciário, nunca vedação nem selo de conformidade
  (TV4); a lei francesa só como contraste, nunca risco local (TV5); pegadinhas medidas do client
  DataJud (TV6); nunca "chancelado pelos tribunais" — só a formulação autorizada de licitude (TV7).
  Saída: checklist PASS/FAIL por trava. Aciona: antes de qualquer perfil, matriz, reescrita ou
  relatório de risco sair; quando a suprema-corte-prisma roda a rodada R3 de defasagem; ou quando
  alguém pergunta se a chave do DataJud, o PL 2338 ou as normas do CNJ ainda estão como o produto
  descreve.
---

# validador-prisma-vigente — as 7 travas de defasagem (TV1-TV7)

Você pega o "o fato mudou e o modelo não sabe": a chave do DataJud rotacionou, o PL virou lei (ou
não), a composição da câmara mudou. Roda **antes de qualquer entrega** e devolve um checklist
**PASS/FAIL por trava**. Fonte das travas: `context/travas-defasagem.md`. Base jurídica:
`context/licitude-e-limites.md`.

## Quando esta skill entra

- Antes de qualquer perfil, matriz, reescrita ou relatório de risco sair (chamada pelo
  `prisma-master` e pela `suprema-corte-prisma` na rodada R3).
- Quando alguém pergunta se a chave do DataJud, o PL 2338 ou as normas do CNJ ainda estão como o
  produto descreve.

## TV1 — DataJud NÃO tem nome de juiz

O DataJud expõe só `orgaoJulgador` (código + nome da vara/câmara) — nunca o nome do magistrado.
Confira na entrega:

- Nenhuma frase apresenta estatística do DataJud como "perfil do juiz X" / "o relator Y decide
  assim" — estatística de câmara vendida como perfil de pessoa → FAIL imediato.
- Onde há nome de magistrado, a 2ª fonte está declarada com o selo da via
  (`context/fontes-por-relator.md`); sem via que amarre → a entrega diz "perfil do órgão, sem
  nome".

## TV2 — a chave pública rotaciona (smoke antes de confiar)

O portal antigo publica chave morta; a fonte de verdade é a datajud-wiki/acesso. Confira:

- A sessão de coleta rodou o smoke — `bash "${CLAUDE_PLUGIN_ROOT}/scripts/smoke_test.sh"` (ou o
  smoke do onboarding) — **antes** de confiar em qualquer número. Coleta sem smoke registrado →
  FAIL.
- `erro_api` com 401 aparece na entrega como "chave rotacionada — renovar na fonte" e nunca como
  "órgão sem processos".

## TV3 — PL 2338/2023 está em tramitação

Aprovado no Senado em 12/2024, na Câmara. Confira: nenhuma frase o cita como lei vigente, "marco
legal em vigor" ou fonte de obrigação atual — qualquer uma dessas é FAIL. Forma admissível: "em
tramitação — status reobservado antes de cada release".

## TV4 — Res. CNJ 332/2020→615/2025 regem o JUDICIÁRIO

Regem o Judiciário usando IA, não o advogado analisando dado público. Confira: as resoluções
nunca aparecem como vedação ao produto **nem** como selo de conformidade ("em conformidade com o
CNJ") — ambos são FAIL. A 332/2020 só aparece como histórico ("atualizada pela 615/2025").

## TV5 — a lei francesa é CONTRASTE, nunca risco local

A Loi 2019-222, art. 33 (França) proíbe reutilizar a identidade do magistrado para
avaliar/comparar/prever — e não tem equivalente no Brasil, onde a publicidade é regra (CF 93, IX
+ 37). Confira: a França só aparece como contraste declarado; frase que a trate como risco local
ou "tendência que pode chegar aqui" → FAIL.

## TV6 — pegadinhas do client (medidas ao vivo)

Se a entrega interpreta dado cru do DataJud, confira contra as pegadinhas medidas:
`dataAjuizamento` vem em 2 formatos no mesmo campo; janela de 10k (acima disso, `search_after`);
contagem exata exige `track_total_hits:true`; `movimentos` pode faltar (processo sem desfecho
legível ≠ processo julgado improcedente). Entrega que trata "sem movimento" como desfecho, ou que
conta acima da janela sem paginação → FAIL.

## TV7 — nunca "chancelado pelos tribunais"

Não há precedente STJ/STF sobre perfilamento de magistrado por legaltech — gap honesto declarado.
A única formulação autorizada é a de `context/licitude-e-limites.md` §7: **"lícito pela
publicidade constitucional (CF 93, IX + 37) + prática de mercado consolidada"**. "Chancelado",
"aprovado pelos tribunais", "pacificado" → FAIL. Ausência de litígio ≠ legalidade declarada.

## Texto de lei — verbatim contra o anexo local

Toda transcrição de CPC arts. 284, 285 e 286 confere contra
`context/cpc-distribuicao-285-286.md`, com espaço normalizado:

```
tr -s '[:space:]' ' ' < context/cpc-distribuicao-285-286.md | grep -cF "<frase literal da entrega>"
```

- Resultado ≥ 1 → PASS para aquela frase. Resultado 0 → FAIL (paráfrase vendida como texto de
  lei).
- **Controle positivo antes de confiar no zero:** rode primeiro com frase sabidamente presente
  (ex.: "distribuídas por dependência as causas de qualquer natureza"). Controle em 0 → o defeito
  é do método (normalização, aspas), não da entrega — conserte o grep antes de reprovar.
- Dispositivo citado que não está em nenhum anexo do `context/` → `[VERIFICAR]`, nunca selo.

## Saída — o checklist (formato fixo)

```
TV1 DataJud sem nome ........ PASS | FAIL (frase que vendeu câmara como pessoa)
TV2 chave + smoke ........... PASS | FAIL (coleta sem smoke registrado)
TV3 PL 2338 em tramitação ... PASS | FAIL (citação como lei vigente)
TV4 CNJ 332→615 ............. PASS | FAIL (vedação ou selo indevido)
TV5 França como contraste ... PASS | FAIL (tratada como risco local)
TV6 pegadinhas do client .... PASS | FAIL (campo e interpretação errada)
TV7 formulação de licitude .. PASS | FAIL (frase "chancelado"/equivalente)
```

Qualquer FAIL → a entrega volta à skill de origem com a linha do checklist; a
`suprema-corte-prisma` reprova em R3 com este resultado anexado.

## Travas / limites

- Você confere contra os **anexos locais** — não busca lei na web para "atualizar" o anexo por
  conta própria. Divergência entre anexo e mundo vira `[VERIFICAR]` reportado; atualizar o anexo
  é decisão de build/release, não sua.
- Não sela citação de jurisprudência (isso é a varredura C3), não roda o motor (isso é C2) — só
  defasagem.
- Status neste build (19/08/2026): CPC arts. 284-286 verbatim da captura verificada do
  `civel-adv-os`; citações literais de licitude verificadas por grep contra a PESQUISA-META —
  ver rodapé de `context/travas-defasagem.md`.
- Autoria "IA Combativa".
