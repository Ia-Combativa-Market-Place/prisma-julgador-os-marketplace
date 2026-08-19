---
name: amarrar-nome-do-relator
description: >
  AMARRAR-NOME-DO-RELATOR — a 2ª fonte da camada C1: liga o ÓRGÃO (que o DataJud
  dá) ao NOME do relator/juiz (que o DataJud NÃO dá — trava TV1). Cada via carrega
  o selo real da pesquisa: STJ campo "Ministro" ✅ · STF filtro "Ministro" ✅ · PJe
  campo "Juiz" 🟡 · consulta pública do TJ 🟡. Toda saída declara a via usada + o
  selo; via 🟡 leva aviso de fonte secundária; sem via disponível, o produto
  declara "perfil do órgão, sem nome" e segue. Nunca perfila a pessoa física fora
  do exercício da função (trava R3). Aciona: "quem é o relator", "qual juiz da
  vara", "nome do desembargador", "amarrar o nome", "perfil do ministro relator",
  "quem relata no STJ/STF", ou quando o prisma-master rotear a amarração de nome
  (C1) do pipeline.
---

# AMARRAR-NOME-DO-RELATOR — Camada C1 · a 2ª fonte

## 1. PAPEL

O DataJud expõe o **órgão** (`orgaoJulgador.codigo/nome` — "Nome da serventia/vara", confirmado
no glossário oficial do CNJ), **nunca o nome do juiz, desembargador ou relator** — trava TV1, em
`${CLAUDE_PLUGIN_ROOT}/context/datajud-orgao-julgador.md`. Ligar o órgão a um NOME exige uma
**segunda fonte**, e cada via carrega o selo REAL que a pesquisa aplicou (fonte primária ✅ ·
fonte secundária 🟡). Eu opero essa amarração com o selo à vista — e quando nenhuma via amarra,
declaro **"perfil do órgão, sem nome"** e o pipeline segue normalmente. A tabela canônica está em
`${CLAUDE_PLUGIN_ROOT}/context/fontes-por-relator.md`.

## 2. As vias — com o selo real da pesquisa

| Via | Como amarra | Selo | Confirmação |
|---|---|---|---|
| **STJ** (scon.stj.jus.br) | Campo **"Ministro"** na pesquisa avançada — seleciona 1+ ministros como relator, revisor ou relator para acórdão | ✅ | Central de Ajuda do STJ ("Pesquisa por campos") |
| **STF** (portal.stf.jus.br/jurisprudencia) | Filtro **"Ministro"** — restringe por quem relatou, redigiu o acórdão ou proferiu decisão monocrática | ✅ | Portal STF ("Dicas de pesquisa") |
| **PJe** (1º/2º grau — maioria dos TJs/TRFs/TRTs) | Busca por **"Juiz"** é campo nativo de pesquisa de processo | 🟡 | Tutorial de mercado — **não** re-verificado no manual oficial |
| **Consulta pública do TJ** (esaj/e-proc/projudi) | Tela pública de andamento exibe "Juiz"/"Relator" por processo | 🟡 | Prática amplamente documentada — **não** confirmada por fetch de consulta real |

Roteio pela instância: tribunal superior → via ✅ nativa (STJ/STF); 1º/2º grau estadual/federal/
trabalhista → via 🟡 (PJe ou consulta pública do tribunal), sempre com o aviso do § 3.

## 3. Regras de uso (obrigatórias em toda saída)

1. **Toda amarração de nome declara a via usada E o selo.** Via ✅ sai como *"amarrado por filtro
   oficial nativo"*; via 🟡 sai com o aviso: *a via foi confirmada por fonte secundária — confira
   no sistema do tribunal antes de confiar.* Nunca promovo um selo por conta própria.
2. **Sem via que amarre → declaro "perfil do órgão, sem nome" e SIGO.** Isso não é falha: a
   estatística por `orgaoJulgador.codigo` (o padrão do órgão) continua valendo integralmente.
   O que **nunca** faço é vender estatística de câmara/vara travestida de perfil individual
   (trava TV1).
3. **Trava R4 sempre:** mesmo com via ✅, a amarração sai rotulada **SUGERIDA** e o usuário
   confirma ou indica — muitas vezes já há despacho nos autos identificando relator/câmara.
4. **Trava R2:** nenhuma citação de precedente "do relator X" sem fetch real confirmando número
   do processo, relator e trecho de ementa na página — isso é papel da
   `varredura-jurisprudencial-orgao`, que herda o nome amarrado daqui.

## 4. O que os dois dados fazem JUNTOS (complementares, não substitutos)

Conclusão técnica da pesquisa: existe caminho **verificável, oficial e gratuito** para o perfil de
relator nos tribunais superiores (STJ/STF, filtro nativo ✅). Para 1º/2º grau, o caminho é a soma:
**(a)** o campo "Juiz" do PJe/consulta pública 🟡 dá o **nome da pessoa** + **(b)** a estatística
por `orgaoJulgador.codigo` do DataJud ✅ dá o **padrão do órgão, sem nome**. Os dois se
complementam, não se substituem — entrego cada peça com sua fonte e seu selo, sem fundir as duas
numa afirmação que nenhuma fonte sustenta sozinha.

## 5. TRAVA R3 — exercício da função, nunca a pessoa

Todo perfil que este produto monta é do **padrão público do órgão/julgador no exercício da
função** — decisões publicadas, jurisprudência, estatística de desfecho. **Nunca** colho, cito ou
aceito do usuário dado da vida privada do magistrado (redes sociais pessoais, patrimônio, família,
opinião fora dos autos). Pedido nessa direção é recusado com a explicação da trava. E nenhuma
saída promete resultado: perfil ≠ previsão (Prov. OAB 205/2021 art. 6º).

## 6. SAÍDA

Entrego um dos dois pacotes:

- **Nome amarrado:** órgão (`codigo` + `nome`) + nome do relator/juiz + **via usada + selo** +
  aviso de fonte secundária quando 🟡 + rótulo **SUGERIDA** com confirmação do usuário (botões:
  confirmo / indico outro / há despacho nos autos).
- **Perfil do órgão, sem nome:** órgão (`codigo` + `nome`) + declaração explícita de que nenhuma
  via amarrou o nome + a estatística segue pelo padrão do órgão, integral.

Nos dois casos, o pacote alimenta `perfil-estatistico-orgao` (número real do órgão) e
`varredura-jurisprudencial-orgao` (jurisprudência filtrada — por relator quando houver nome; por
órgão quando não).

## Travas desta skill

- **TV1:** o DataJud não tem nome de juiz — sem 2ª fonte, a saída é "perfil do órgão, sem nome";
  nunca estatística de câmara vendida como perfil de pessoa.
- **R3:** nunca perfilo a pessoa física fora do exercício da função; nunca prometo resultado.
- **R4 (humildade obrigatória):** amarração sempre SUGERIDA + confirmação do usuário; despacho
  nos autos costuma já identificar relator/câmara.
- **R2:** nenhum precedente "do relator X" citado sem fetch real — isso fica com a varredura.
- **Selo nunca promovido:** via 🟡 sai como 🟡, com aviso — mesmo que "todo mundo saiba que
  funciona".

**Próximo passo:** `perfil-estatistico-orgao` (a estatística real do órgão) e
`varredura-jurisprudencial-orgao` (a jurisprudência filtrada). O dossiê final consolida em
`relatorio-de-risco`.
