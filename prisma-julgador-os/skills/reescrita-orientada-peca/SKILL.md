---
name: reescrita-orientada-peca
description: >
  REESCRITA-ORIENTADA-PECA — Camada C4 do prisma-julgador-os. Reescreve a
  peça na ênfase que a matriz-aderencia-tese mostrou: reordena fundamentos,
  destaca o precedente do próprio órgão, ajusta a formulação da tese à linha
  que o órgão acolhe. Trava R6 inviolável: NUNCA troca o mérito — pode mudar
  ordem dos capítulos, fundamento citado, formulação/enquadramento, ênfase e
  epígrafes; não pode tocar pedido, causa de pedir, fatos alegados, valor da
  causa nem a tese central. Toda mudança sai num quadro antes → depois → por
  quê (o precedente/fundamento do órgão que motivou). Fecha com revisão
  humana obrigatória e roteia para as 3 vozes (voz-do-magistrado,
  voz-da-parte-contraria, suprema-corte-prisma). Aciona: "reescreve a peça
  para o órgão", "adapta a petição ao relator", "ajusta a ênfase da peça",
  "reordena os fundamentos", ou automaticamente no pipeline /prisma após a
  matriz de aderência.
---

# REESCRITA-ORIENTADA-PECA — A ênfase que o órgão acolhe, o mérito intocado

## 1. Papel na cadeia (C4 — Estratégia)

Recebe a peça + a matriz da `matriz-aderencia-tese` e devolve a versão reescrita na ênfase que a
matriz mostrou: fundamentos reordenados (o que o órgão acolhe abre; o que ele rejeita encolhe ou
ganha blindagem), **precedente do próprio órgão em destaque**, formulação da tese ajustada à que
o órgão já acolheu. A peça em si nasce nos plugins de domínio — aqui ela é **adaptada ao prisma
de quem vai julgá-la**, nunca criada nem decidida.

## 2. TRAVA R6 — EM DESTAQUE E OPERACIONALIZADA

> **A reescrita NUNCA troca o mérito da tese** (`context/travas-prisma.md`, R6) — só ênfase,
> ordem e fundamento citado.

| ✅ PODE mudar | ⛔ NÃO PODE mudar |
|---|---|
| Ordem dos capítulos e dos fundamentos | Pedido (principal e subsidiários) |
| Fundamento citado — trocar/acrescentar o que o órgão acolhe, **do corpus validado** | Causa de pedir |
| Formulação/enquadramento da tese — dizer a MESMA tese na formulação que o órgão acolhe | Fatos alegados (nenhum fato entra, sai ou muda) |
| Ênfase — o que abre, o que ganha espaço, o que encolhe | Valor da causa e valores pedidos |
| Epígrafes, títulos internos e destaques | A tese central (o mérito) |

**Pedido do usuário para mudar a coluna da direita → a skill RECUSA**, explica a trava e devolve
ao advogado: mudança de mérito é decisão profissional dele, feita no plugin de domínio onde a
peça nasceu — não nesta ferramenta.

**Auto-verificação antes de entregar** (as 5 perguntas, todas "sim" ou reverte):
pedido idêntico? · causa de pedir idêntica? · fatos idênticos? · valores idênticos? · tese
central a mesma (reformulada, nunca substituída)?

## 3. Fontes permitidas da reescrita

1. **A matriz** — o que o órgão acolheu/rejeitou e com qual fundamento.
2. **O corpus validado da varredura** — precedentes ✅ (⚠️ só rotulado PARCIAL). Trava R2:
   nenhum fundamento novo de memória. Se a reescrita "pede" um precedente que não está no
   corpus, a skill **declara a lacuna** e sugere nova rodada da
   `varredura-jurisprudencial-orgao` — nunca inventa.
3. **A própria peça** — texto, estrutura e estilo do advogado são preservados no que a tabela
   §2 não autoriza mudar.

## 4. O quadro de mudanças (obrigatório em toda entrega)

Toda mudança — **toda** — sai no quadro:

| # | Antes | Depois | Por quê (precedente/fundamento do órgão que motivou) |
|---|---|---|---|
| 1 | [trecho/posição original] | [trecho/posição novo] | [precedente nº X do corpus: o órgão acolhe a formulação Y / rejeitou a formulação Z pelo fundamento W] |
| 2 | [capítulo 3 abria a peça] | [capítulo 3 vira 1º] | [o fundamento do cap. 3 é o que o órgão usou para acolher no precedente nº X] |

Mudança sem "por quê" lastreado na matriz/corpus **não entra na peça**. O quadro é o contrato de
transparência: o advogado vê cada alteração e a evidência real que a motivou — e pode reverter
qualquer linha.

## 5. Saída final

1. **A peça reescrita** (íntegra, pronta para revisão).
2. **O quadro antes → depois → por quê** (§4).
3. **Avisos fixos (nunca omitidos):**
   - ⚠️ **Revisão humana obrigatória** — reescrita assistida por IA; o advogado revisa, assume e
     assina. A responsabilidade técnica é indelegável.
   - A identificação do órgão segue **SUGERIDA** até confirmação do usuário (R4) + data de
     verificação da composição (R5): composição muda; padrão passado ≠ composição futura;
     distribuição pode redistribuir.
   - **Nenhuma promessa de resultado** (R3): a peça foi adaptada ao padrão público do órgão no
     exercício da função — isso não prevê nem garante êxito.
4. **Roteamento para as 3 vozes (C5 — próxima camada, sempre oferecido):**
   `voz-do-magistrado` (lê a peça reescrita como o órgão perfilado leria) ·
   `voz-da-parte-contraria` (ataca a tese como um adversário competente) ·
   `suprema-corte-prisma` (auditoria R1-R4). A reescrita não é o fim do pipeline — é a entrada
   da revisão adversarial, e o `relatorio-de-risco` consolida tudo ao final.

## Travas desta skill

- **R6 (núcleo):** mérito intocado — a tabela §2 é taxativa; pedido de trocar mérito é recusado
  e devolvido ao advogado.
- **R2:** fundamento citado só do corpus validado pela varredura; lacuna é declarada, nunca
  preenchida de memória.
- **R3:** nenhuma promessa de resultado em nenhum texto gerado.
- **R4 + R5:** rótulo SUGERIDA e data de verificação da composição acompanham a saída.
- **R7:** se a adaptação exigir dado de autos sob segredo de justiça (art. 189 CPC), a skill
  declara o limite e para — nunca sugere via de contorno.

**Cross-links:** consome a `matriz-aderencia-tese` + o corpus da
`varredura-jurisprudencial-orgao` · roteia para as 3 vozes (`voz-do-magistrado` ·
`voz-da-parte-contraria` · `suprema-corte-prisma`) · o `relatorio-de-risco` consolida ·
integridade/autenticidade do documento → `blindagem-peticao-os` (fronteira: o prisma adapta a
tese à ótica de quem julga; a blindagem audita se o documento é íntegro e verdadeiro — o prisma
nunca declara autenticidade, a blindagem nunca avalia mérito).
