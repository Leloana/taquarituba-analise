# Merenda escolar: quem fornece verduras, frutas e leite (PNCP, 2024 a 2026)

Fonte: API do PNCP, itens e resultados de cada compra de alimentos da Prefeitura (CNPJ 46.634.218/0001-07), consultada em 29/11/2026. Download feito por [`scripts/pncp_merenda.py`](../scripts/pncp_merenda.py), que gera [`dados/pncp_alimentos_itens_2024_2026.csv`](dados/pncp_alimentos_itens_2024_2026.csv) (um item por linha, com o vencedor quando há resultado). Os processos saem de [`dados/pncp_contratacoes_2024_2026.csv`](dados/pncp_contratacoes_2024_2026.csv). Pessoa física fica anonimizada. Valores em R$ correntes.

Marcação: **[Fato]** dado do PNCP; **[Cálculo]** conta própria; **[Análise]** interpretação. "Sem resultado" quer dizer que o PNCP não mostra vencedor para o item. Isso não prova que a compra não aconteceu: o resultado pode não ter sido publicado ou a compra pode ter sido feita por outro processo.

## 1. Compras de alimentos para as escolas

**[Fato]** Processos cujo objeto cita as unidades escolares ou a alimentação escolar:

| Processo PNCP | Objeto | Itens | Itens com vencedor | Estimado (R$) | Homologado (R$) |
|---|---|---:|---:|---:|---:|
| [5/2024](https://pncp.gov.br/app/editais/46634218000107/2024/5) | Perecíveis para as escolas | 38 | 0 | 7.787.719,00 | 0 |
| [23/2024](https://pncp.gov.br/app/editais/46634218000107/2024/23) | Hortifrúti para as escolas | 43 | 43 | 2.337.903,40 | 1.962.254,90 |
| [27/2024](https://pncp.gov.br/app/editais/46634218000107/2024/27) | Estocáveis para as escolas | 91 | 0 | 3.626.883,65 | 0 |
| [43/2024](https://pncp.gov.br/app/editais/46634218000107/2024/43) | Hortifrúti para as escolas (dispensa) | 4 | 0 | 59.359,11 | 0 |
| [27/2026](https://pncp.gov.br/app/editais/46634218000107/2026/27) | Perecíveis para as escolas | 40 | 20 | 8.184.559,00 | 3.879.700,00 |
| [74/2026](https://pncp.gov.br/app/editais/46634218000107/2026/74) | Hortifrúti da agricultura familiar (Lei 11.947/2009, PNAE) | 29 | 28 | 526.061,90 | 519.611,90 |
| [115/2026](https://pncp.gov.br/app/editais/46634218000107/2026/115) | Hortifrúti para as escolas (adesão a ata de outro órgão) | 32 | 14 | 2.683.045,00 | 792.235,00 |

As compras [56/2024](https://pncp.gov.br/app/editais/46634218000107/2024/56), [89/2025](https://pncp.gov.br/app/editais/46634218000107/2025/89) e [103/2026](https://pncp.gov.br/app/editais/46634218000107/2026/103) também têm hortifrúti e laticínios, mas são para as coordenadorias, a Residência Inclusiva e o Abrigo Municipal, não para a merenda. Estão no CSV e na seção 4.

## 2. Verduras, legumes e frutas

**[Fato] 2026**

| Fornecedor | Processo | Itens | Homologado (R$) | Principais itens |
|---|---|---:|---:|---|
| W&C Alimentos EIRELI (CNPJ 10.362.443/0001-86) | 115/2026, adesão a ata | 14 | 792.235,00 | mandioquinha, alho, mandioca, laranja, cebola, cenoura, chuchu, abacaxi |
| Coop. de Agricultores Familiares de Itararé (COAF, CNPJ 11.858.978/0001-05) | 74/2026, agricultura familiar | 24 | 458.207,90 | morango, ameixa, banana prata, caqui, pitaia, milho verde, melancia |
| Produtor pessoa física | 74/2026, agricultura familiar | 3 | 48.529,00 | alface, batata, mandioca |
| Associação dos Agricultores Familiares de Itaporanga (CNPJ 32.942.933/0001-94) | 74/2026, agricultura familiar | 1 | 12.875,00 | couve manteiga |
| Jade AZ Comercial de Alimentos (CNPJ 10.670.182/0001-61) | 27/2026, perecíveis | 4 de 20 | 770.000,00 | couve-flor, mix de vegetais, ervilha e polpa de fruta congelados |

- **[Fato]** Na ata 115/2026 ficaram 18 itens sem vencedor, entre eles tomate, banana nanica, maçã, repolho, ovo, melancia e mamão.
- **[Fato]** Os contratos da agricultura familiar foram assinados em 29/07/2026 e valem até 29/07/2027. O valor dos contratos no PNCP (COAF R$ 466.748,90; pessoa física R$ 39.988,00) é um pouco diferente do homologado por item.

**[Fato] 2024:** Geykson Emanoel Chicomini (CNPJ 21.974.669/0001-54) ganhou os 43 itens do pregão 23/2024 (R$ 1,96 mi) e também o contrato da dispensa 43/2024 (R$ 59,4 mil).

## 3. Leite e laticínios da merenda

**[Fato]** Nenhum item de leite ou iogurte destinado às escolas tem vencedor publicado no PNCP:

| Processo | Itens | Quantidade | Situação no PNCP |
|---|---|---|---|
| 5/2024 (perecíveis escolas) | iogurte, iogurte integral, leite fermentado, iogurte zero lactose, queijo muçarela | 100 mil unidades de iogurte e leite fermentado; 2 t de queijo | em andamento, sem resultado |
| 27/2024 (estocáveis escolas) | leite em pó integral, leite em pó sem lactose, leite longa vida sem lactose, leite de soja | 25 t de leite em pó | em andamento, sem resultado |
| 27/2026 (perecíveis escolas) | iogurte parcialmente desnatado, sabor morango, natural e zero lactose; queijo muçarela | 71 mil unidades de iogurte; 2 t de queijo | em andamento, sem resultado |

Dos perecíveis de 2026 para as escolas, só o pão de queijo tem vencedor (Jade AZ, R$ 235 mil). Carnes de frango e suínas, alguns cortes bovinos e todos os laticínios continuam sem resultado.

## 4. Leite para as coordenadorias e o abrigo (não é merenda)

**[Fato]** Esses têm vencedor:

| Processo | Item | Fornecedor | Homologado (R$) |
|---|---|---|---:|
| 103/2026 | leite UHT integral (6.250 L), semidesnatado e sem lactose; queijo muçarela | Frigo Vale Premium Alimentos | 138.837,00 |
| 103/2026 | leite em pó e bebida láctea | Simus Comercial Distribuidora | 10.580,00 |
| 56/2024 | leite UHT integral (4.000 L) | MP Transportes e Serviços | 17.200,00 |
| 15/2025 | leite UHT integral (4.000 L), com açúcar e café | sem resultado | — |

## 5. Leitura

1. **[Análise] A agricultura familiar da merenda vem de fora.** Os três vencedores da chamada pública de 2026 são de Itararé, Itaporanga e um produtor individual. Nenhuma cooperativa ou associação de Taquarituba aparece. Isso apesar de 1.619 pessoas trabalharem na agropecuária (14,4% dos ocupados, Censo 2022, ver [emprego-e-atividades.md](../02-economia/emprego-e-atividades.md)) e de o município ter produzido 15,8 milhões de litros de leite em 2025 (ver [agropecuaria.md](../02-economia/agropecuaria.md)).
2. **[Análise] O leite não entra na chamada pública.** A chamada de 2026 só tem hortifrúti. Leite, iogurte e queijo vão para pregão, e nenhum desses pregões tem vencedor publicado. Abrir uma chamada de laticínios da agricultura familiar seria um caminho para o leite local, mas exige inspeção sanitária (SIM, SISP ou SIF), que o repositório não mostra existir no município ([analise-swot-e-propostas.md](../06-futuro/analise-swot-e-propostas.md), proposta 15).
3. **[Fato]** O pregão de perecíveis de 2024 (R$ 7,8 mi estimados) e o de estocáveis de 2024 (R$ 3,6 mi) não têm nenhum item com resultado no PNCP, nem ata publicada. Os de 2026 estão pela metade. A seção 2 de [contratacoes-pncp-2024-2026.md](contratacoes-pncp-2024-2026.md) já apontava licitações grandes sem resultado.
4. **[Não localizado]** Quanto o FNDE repassou ao município para o PNAE em 2026. Sem esse número não dá para conferir se a agricultura familiar atingiu o mínimo legal (30% do repasse).

## 6. Para pedir pela LAI

- De quem a Prefeitura comprou leite, iogurte, leite em pó e queijo para a merenda em 2024, 2025 e 2026, com notas de empenho.
- Resultado e atas dos pregões 5/2024, 27/2024 e 27/2026, itens de laticínios e carnes.
- Repasse do FNDE (PNAE) em 2024 a 2026 e quanto foi para a agricultura familiar, por fornecedor e município de origem.
- Se o município tem Serviço de Inspeção Municipal (SIM) ou adesão ao SISP ou ao SUSAF.
