# prisma-julgador-os

**A peça lida pelo prisma de quem vai julgá-la** — órgão identificado, padrão real, tese adaptada,
revisão adversarial em 3 vozes.

O pipeline:

1. **Identificar o órgão julgador** — DataJud (CNJ) + regras de distribuição do CPC: vara única =
   juízo certo antes do protocolo; prevenção/dependência = juízo determinado; múltiplos juízos =
   universo finito de candidatos pré-computáveis. A identificação é sempre **sugerida** — você
   confirma (humildade obrigatória).
2. **Perfil estatístico do órgão** — taxa de desfecho DAQUELE órgão, com `n` e intervalo de
   confiança. Amostra rasa vira faixa + confiança baixa — resultado honesto, não falha.
3. **Jurisprudência filtrada por relator** — STJ/STF têm filtro nativo por Ministro; cada
   precedente conferido com fetch real na fonte (nenhuma ementa inventada).
4. **Matriz de aderência + reescrita orientada** — qual formulação da tese aquele órgão já acolheu,
   e a peça reescrita nessa ênfase, **sem trocar o mérito**.
5. **Revisão em 3 vozes** — o magistrado do caso, a parte contrária e a Suprema Corte R1-R4.
6. **Relatório de risco** — aderência com números honestos + pontos fracos + disclaimer fixo.

**Perfil não é previsão.** O produto analisa o padrão público do órgão no exercício da função —
nunca a pessoa física do julgador, nunca promessa de resultado (Provimento OAB 205/2021).

## Instalação

Via marketplace público (Settings → Plugins → colar a URL do repositório do marketplace).
Requer rede (DataJud ao vivo — chave pública embutida; `DATAJUD_API_KEY` opcional).

## Uso

- `/prisma` — pipeline completo
- `/perfil-orgao` — identificação + estatística do órgão
- `/juris-do-orgao` — só a varredura jurisprudencial filtrada
- `/relatorio-risco` — consolida e entrega

---

© IA Combativa — uso conforme licença. Conferência humana final é sempre do advogado.
