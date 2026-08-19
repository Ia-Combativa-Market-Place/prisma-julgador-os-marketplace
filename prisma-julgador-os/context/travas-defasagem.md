# Travas de defasagem — o `validador-prisma-vigente`

> Distintas das travas invioláveis (`travas-prisma.md`): estas pegam "o fato mudou e o modelo não
> sabe" — a chave do DataJud rotacionou, o PL virou lei (ou não), a composição da câmara mudou.
> Cada uma tem origem na DESIGN-SPEC §6 (19/08/2026) e na pesquisa-meta de 18/08/2026.

| # | Trava | Origem |
|---|---|---|
| **TV1** | **DataJud NÃO tem nome de juiz/relator** — só `orgaoJulgador` (vara/câmara). Perfil individual exige a 2ª fonte; sem ela, o produto declara "perfil do órgão". Nunca vender estatística de câmara como perfil de pessoa | pesquisa §2.1 (glossário CNJ verificado) |
| **TV2** | **A chave pública do DataJud rotaciona** (o portal antigo publica chave morta) — `smoke_test()` antes de confiar, a cada sessão de coleta; fonte de verdade: datajud-wiki/acesso | client jurimetria (medido) |
| **TV3** | **PL 2338/2023 está em tramitação** (aprovado no Senado 12/2024, na Câmara) — reobservar status antes de cada release; nunca citar como lei vigente | pesquisa §1.6 |
| **TV4** | **Res. CNJ 332/2020→615/2025 regem o Judiciário usando IA**, não o advogado analisando dado público — nunca citar como vedação nem como selo de conformidade | pesquisa §1.6 |
| **TV5** | **A lei francesa (Loi 2019-222 art. 33) NÃO se aplica ao Brasil** — aqui a publicidade é regra (CF 93 IX + 37); citar a França só como contraste, nunca como risco local | pesquisa §1.1-1.2 |
| **TV6** | Pegadinhas do client (medidas ao vivo): `dataAjuizamento` em 2 formatos no mesmo campo; janela 10k (`search_after` acima); `track_total_hits:true` para contagem exata; `movimentos` pode faltar | `datajud_client.py` |
| **TV7** | Não há precedente STJ/STF sobre perfilamento de magistrado por legaltech (gap honesto da pesquisa) — o produto não afirma "chancelado pelos tribunais", afirma "lícito pela publicidade constitucional + prática de mercado consolidada" | pesquisa §1.3 🔴 |

**Status neste build (19/08/2026):** os arts. 285 e 286 do CPC no anexo
`cpc-distribuicao-285-286.md` foram copiados **verbatim** da captura verificada do `civel-adv-os`
(`cpc-13105-15.md`), com verificação por grep de trecho literal contra a fonte + controle
negativo. As citações literais (doutrina ABJ e Turivius) de `licitude-e-limites.md` foram
verificadas por grep contra a PESQUISA-META.
