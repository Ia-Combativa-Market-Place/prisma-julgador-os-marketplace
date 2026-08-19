# Prisma do Julgador OS — Marketplace

**A peça lida pelo prisma de quem vai julgá-la** — órgão identificado, padrão real, tese adaptada,
revisão adversarial em 3 vozes.

## O que o plugin faz

1. **Identifica o órgão julgador** — DataJud (CNJ) + regras de distribuição do CPC: vara única =
   juízo certo antes do protocolo; prevenção = juízo determinado; múltiplos juízos = universo
   finito de candidatos pré-computáveis. Identificação sempre **sugerida** — você confirma.
2. **Perfil estatístico do órgão** — taxa de desfecho DAQUELE órgão com `n` e intervalo de
   confiança (Wilson). Amostra rasa vira faixa + confiança baixa: resultado honesto, não falha.
3. **Jurisprudência filtrada por relator** — STJ/STF têm filtro nativo por Ministro; cada
   precedente conferido com fetch real na fonte.
4. **Matriz de aderência + reescrita orientada** — qual formulação da tese aquele órgão já acolheu,
   e a peça reescrita nessa ênfase, **sem trocar o mérito**.
5. **Revisão em 3 vozes** — o magistrado do caso, a parte contrária e a Suprema Corte R1-R4.
6. **Relatório de risco** — números honestos + pontos fracos + disclaimer fixo.

**Perfil não é previsão.** O produto analisa o padrão público do órgão no exercício da função —
nunca a pessoa física do julgador, nunca promessa de resultado (Provimento OAB 205/2021).

## Instalação (Claude Cowork / Claude Code)

1. Abra **Settings → Plugins**.
2. Na aba **Pessoal**, clique **"+"** (Adicionar marketplace).
3. Cole a URL deste repositório.
4. Instale o plugin `prisma-julgador-os` e abra uma nova conversa.

Requer rede (DataJud ao vivo — chave pública embutida; `DATAJUD_API_KEY` opcional).

## Uso

- `/prisma` — pipeline completo
- `/perfil-orgao` — identificação + estatística do órgão
- `/juris-do-orgao` — varredura jurisprudencial filtrada
- `/relatorio-risco` — consolida e entrega

---

© IA Combativa. Conferência humana final é sempre do advogado responsável.
