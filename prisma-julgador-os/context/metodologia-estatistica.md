# Metodologia estatística — perfil do órgão com honestidade amostral

> Baseado na referência validada do `jurimetria-os` (`references/modelo-estatistico.md` — código
> testado numericamente com doctests, jun/2026; espelha `estatistica.py`), MAIS o reforço
> específico desta vertical (PESQUISA-META §4.2): **amostra por órgão é estruturalmente menor que
> amostra por tribunal** — faixa + confiança BAIXA é a NORMA aqui, comunicada como resultado
> honesto, nunca como falha. Determinístico, zero dependências externas (só stdlib `math`).
> Nenhum número de saída sem intervalo de confiança associado (trava R1).

---

## 1. Intervalo de Wilson (por que > Wald)

Intervalo de confiança de uma proporção. Sem continuity correction. `z = 1.96` para 95%
(0.90→1.645 · 0.95→1.96 · 0.99→2.576).

```
p̂      = sucessos / n
z²      = z·z
denom   = 1 + z²/n
centro  = (p̂ + z²/2n) / denom
margem  = (z/denom) · √( p̂(1−p̂)/n + z²/4n² )
IC      = [centro − margem, centro + margem]   (clampado em [0,1])
```

**O centro NÃO é p̂** — é p̂ com *shrinkage* em direção a 0.5, o que torna o estimador robusto em
proporção extrema e amostra pequena — exatamente o regime desta vertical.

**Por que > Wald:** o Wald degenera em proporção extrema — 10/10 (100%) → Wald dá `[1,1]`
(intervalo nulo, falso); Wilson dá `[0.72, 1.0]`. 0/10 → Wald dá `[0,0]`; Wilson dá `[0, 0.28]`.

Exemplos numéricos verificados (doctests): 7/10 → `[0.40, 0.89]` · 0/10 → `[0.00, 0.28]` ·
10/10 → `[0.72, 1.00]`.

## 2. A regra n < 30 → faixa + confiança BAIXA (trava R1)

Nível de confiança classifica por **duas** variáveis — volume (`n`) E precisão (largura do IC =
`ic_high − ic_low`):

| Nível | Condição |
|---|---|
| **ALTA** | `n ≥ 200` **E** largura ≤ 0.20 |
| **MÉDIA** | `n ≥ 30` **E** largura ≤ 0.35 |
| **BAIXA** | caso contrário |

Exemplos verificados: `(n=10, larg=0.495)→BAIXA` · `(n=100, larg=0.192)→MÉDIA` ·
`(n=250, larg=0.15)→ALTA`.

Com `n < 30`, o número **nunca** sai como percentual cravado: sai como **faixa** (ponto ± metade
da largura do IC, clampado em [0,1]) + selo **BAIXA** + aviso explícito. O número vira referência
qualitativa, nunca previsão.

## 3. Pesos adaptativos (empírico × jurisprudencial)

Quanto menor a amostra, menos peso o empírico merece. Rampa contínua e monotônica, com
`w_e + w_j = 1`:

```
fator = min(1, n_com_desfecho / piso_robusto)
w_e   = w_e_base · fator
w_j   = 1 − w_e
```

Defaults: `w_e_base = 0.6` · `piso_robusto = 200` · `piso = 30`.

| n | w_e | w_j |
|---|---|---|
| 0 | 0.00 | 1.00 (só jurisprudência) |
| 100 | 0.30 | 0.70 |
| 200+ | 0.60 | 0.40 |

Com amostra rasa — o caso típico por órgão — o número é dominado pela jurisprudência coletada
(camada C3), e a saída **declara a decomposição** (peso de cada fonte), nunca esconde.

## 4. TPU — os códigos de desfecho (219/220/221)

Desfecho é lido pelo **código do MOVIMENTO** na Tabela Processual Unificada (TPU/CNJ), verificado
contra o SGT/CNJ na validação do `jurimetria-os`:

| Código | Desfecho |
|---|---|
| **219** | Procedência |
| **220** | Improcedência |
| **221** | Procedência em parte |
| 466 | Homologação de acordo |

⚠️ Lição registrada da família: o PRD do `jurimetria-os` afirmava "movimento 12223 + complemento
3/4/5" — estava **errado**; a verificação ao vivo contra o SGT/CNJ corrigiu para 219/220/221
(filhos do 385) antes de o motor contar desfecho errado com cara de preciso. Nunca reintroduzir os
códigos do PRD.

## 5. O reforço desta vertical: faixa + BAIXA é a NORMA, não a exceção

**Amostra por órgão é estruturalmente menor que amostra por tribunal** (PESQUISA-META §4.2): um
único juiz/câmara julga uma fração do volume do tribunal inteiro. O gap `n_com_desfecho` pequeno
vai ser a **norma** desta vertical, não a exceção. Consequências obrigatórias:

1. O produto **declara isso de saída** (onboarding + capítulo "Limites e escopo"), não como pedido
   de desculpas eventual.
2. "Faixa + confiança BAIXA" é comunicado como **resultado honesto e esperado** — o valor do
   produto não está em cravar percentual, está em identificar o órgão, levantar o que ele já
   acolheu/rejeitou (com fundamento citado) e adaptar a peça.
3. Todo perfil carrega **data de verificação da composição** + aviso de que composição muda
   (aposentadoria, promoção, convocação) e a distribuição pode redistribuir (trava R5).
4. Percentual/estatística **nunca** sem `n` + IC, em nenhuma profundidade do pipeline (trava R1) —
   o contrato do motor devolve `amostra_insuficiente` em vez de número seco.
