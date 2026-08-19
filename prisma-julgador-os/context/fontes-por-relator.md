# Fontes para amarrar o NOME do relator/juiz — a "2ª fonte" da camada C1

> O DataJud dá o **órgão**, nunca o nome (ver `datajud-orgao-julgador.md`, trava TV1). Perfil
> individual de magistrado exige uma segunda fonte que amarre o nome — e cada via carrega o selo
> REAL que a PESQUISA-META §2.3 (18/08/2026) aplicou: **✅** confirmado em fonte primária ·
> **🟡** confirmado por fonte secundária/tutorial, não re-verificado na fonte oficial. O produto
> nunca promove um selo por conta própria.

---

## Tabela de vias (com os selos da pesquisa)

| Fonte | Filtro por magistrado | Selo | Fonte da confirmação |
|---|---|---|---|
| **STJ** (scon.stj.jus.br) | Campo **"Ministro"** na pesquisa avançada — permite selecionar 1+ ministros como relator, revisor ou relator para acórdão | ✅ | Central de Ajuda do STJ (centraldeajuda.stj.jus.br — "Pesquisa por campos") |
| **STF** (portal.stf.jus.br/jurisprudencia) | Filtro **"Ministro"** — restringe por quem relatou, redigiu o acórdão ou proferiu decisão monocrática | ✅ | Portal STF — "Dicas de pesquisa" de jurisprudência |
| **PJe** (1º/2º grau, a maioria dos TJs/TRFs/TRTs) | Busca por **"Juiz"** é campo nativo de pesquisa de processo | 🟡 | Confirmado por tutorial (digitei.com — "Como consultar processo no PJe"), **não** pelo manual oficial re-verificado |
| **TJs — consulta pública** (esaj/e-proc/projudi) | Tela pública de andamento processual tradicionalmente exibe o campo "Juiz"/"Relator" por processo | 🟡 | Prática amplamente documentada no mercado jurídico, **não** confirmada por fetch direto de uma consulta real (a busca exige nº de processo específico) |
| **Agregadores comerciais** (Turivius / JusBrasil / Escavador) | Já oferecem "comportamento de relatores" / "probabilidade por relator" como produto comercial | ✅ | Turivius confirmado com citação literal (ver `licitude-e-limites.md` §4) |

## Regra de uso (obrigatória em toda saída)

1. **Toda identificação de nome declara a fonte E o selo da via usada.** Saída por via ✅ (STJ/STF)
   sai como "amarrado por filtro oficial nativo"; saída por via 🟡 (PJe/consulta pública do TJ) sai
   com o aviso de que a via foi confirmada por fonte secundária — o usuário confere no sistema do
   tribunal antes de confiar.
2. **Sem via que amarre o nome → o produto declara "perfil do órgão, sem nome"** — nunca entrega
   estatística de câmara/vara travestida de perfil individual (trava TV1).
3. **Trava R4 sempre:** mesmo com via ✅, a identificação sai como **SUGERIDA** e o usuário
   confirma ou indica — muitas vezes já há despacho nos autos identificando relator/câmara.
4. **Trava R2:** nenhuma citação de precedente "do relator X" sem fetch real confirmando número do
   processo, relator e trecho de ementa na página.

## Conclusão técnica da pesquisa

Existe caminho **verificável, oficial e gratuito** para montar o perfil de um relator específico
nos tribunais superiores (STJ/STF), via filtro nativo. Para 1º/2º grau estadual, o caminho passa
por **(a)** o campo "Juiz" do PJe/consulta pública do tribunal (o nome da pessoa) 🟡 **+ (b)** a
estatística por `orgaoJulgador.codigo` do DataJud (o padrão do órgão, sem nome) ✅ — **os dois se
complementam, não se substituem.**
