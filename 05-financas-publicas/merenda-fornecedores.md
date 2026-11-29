# Merenda escolar: quem fornece verduras, frutas e leite (PNCP, 2024 a 2026)

Fontes: PNCP, TCE-SP, FNDE e IBGE (detalhes em cada seção). Seções 1 a 4: API do PNCP, itens e resultados de cada compra de alimentos da Prefeitura (CNPJ 46.634.218/0001-07), consultada em 29/11/2026. Download feito por [`scripts/pncp_merenda.py`](../scripts/pncp_merenda.py), que gera [`dados/pncp_alimentos_itens_2024_2026.csv`](dados/pncp_alimentos_itens_2024_2026.csv) (um item por linha, com o vencedor quando há resultado). Os processos saem de [`dados/pncp_contratacoes_2024_2026.csv`](dados/pncp_contratacoes_2024_2026.csv). Pessoa física fica anonimizada. Valores em R$ correntes.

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

## 5. Dinheiro do FNDE para a merenda (PNAE)

Fonte: FNDE, Liberações, programa Alimentação Escolar, entidade Prefeitura; download por [`scripts/fnde_pnae.py`](../scripts/fnde_pnae.py), dados em [`dados/fnde_pnae_repasses.csv`](dados/fnde_pnae_repasses.csv) (2010 a 2026, uma ordem bancária por linha).

**[Fato]** Repasse federal do PNAE à Prefeitura (R$):

| Ano | Repasse FNDE | Ano | Repasse FNDE |
|---|---:|---|---:|
| 2017 | 612.501,60 | 2022 | 413.921,20 |
| 2018 | 647.900,00 | 2023 | 934.839,20 |
| 2019 | 555.092,00 | 2024 | 950.918,80 |
| 2020 | 605.651,20 | 2025 | 943.056,00 |
| 2021 | 656.128,00 | 2026 (8 parcelas, até 11/09) | 1.069.328,00 |

- **[Fato]** Em 2026 o FNDE pagou 8 parcelas de R$ 133.666. Se vierem as 10 de costume, o ano fecha em cerca de R$ 1,34 mi **[cálculo]**. O repasse inclui o ensino médio (escolas estaduais, cuja merenda é feita pela Prefeitura).
- **[Fato]** A Lei 15.226/2025 subiu de 30% para **45%** o mínimo do repasse do FNDE que deve ir para a agricultura familiar, a partir de 01/01/2026 ([Lei 15.226/2025](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2025/Lei/L15226.htm)). As chamadas públicas devem priorizar os produtores do próprio município.
- **[Cálculo]** O FNDE paga só uma parte da conta. Os pagamentos aos fornecedores de alimentos e de preparo da merenda (seção 6) ficaram entre 9 e 20 vezes o repasse federal de 2022 a 2025 (parte pode ser de compras para outras áreas). O resto sai do caixa da Prefeitura.

## 6. Quem recebeu de fato (TCE-SP, 2019 a 2026)

Fonte: API de transparência do TCE-SP (despesas por fornecedor); download por [`scripts/tce_merenda.py`](../scripts/tce_merenda.py), dados em [`dados/tce_merenda_pagamentos_2019_2026.csv`](dados/tce_merenda_pagamentos_2019_2026.csv). A API não diz para qual área foi o gasto: supermercados e atacadistas podem incluir compras para outras coordenadorias. 2026 vai até outubro.

**[Fato] Valor pago (R$ mil)**

| Fornecedor | Papel | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Total 2019-2026 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Star Nutri Serviços (São Paulo) | preparo terceirizado | 267 | 3.218 | 3.421 | 3.274 | 3.625 | 2.561 | 16.366 |
| Jade AZ Comercial de Alimentos (Franco da Rocha) | gêneros alimentícios | 173 | 1.846 | 2.527 | 3.042 | 2.540 | 3.004 | 13.132 |
| W&C Alimentos (Estiva Gerbi) | hortifrúti | 935 | 2.263 | 1.477 | 946 | 2.516 | 1.247 | 9.384 |
| Geykson Emanoel Chicomini | hortifrúti | 0 | 4 | 834 | 926 | 1.296 | 861 | 3.921 |
| J. M. C. Politori Alimentos (Taquarituba, baixada) | preparo terceirizado | 378 | 0 | 0 | 0 | 0 | 0 | 3.510 (2019-2021) |
| União Alimentação (São Paulo) | preparo terceirizado | 1.824 | 0 | 0 | 0 | 0 | 0 | 1.824 |
| Mega Doce Pão Supermercado | gêneros | 83 | 455 | 262 | 237 | 179 | 44 | 1.532 |
| Graciela Assis da Silva | gêneros | 105 | 223 | 210 | 214 | 285 | 295 | 1.468 |
| Casa de Carnes Filé do Boi | carnes | 0 | 0 | 28 | 192 | 279 | 219 | 717 |
| COAF (Itararé) | agricultura familiar | 0 | 0 | 193 | 0 | 0 | 45 | 238 |
| Assoc. Agricultores Familiares de Itaporanga | agricultura familiar | 0 | 0 | 30 | 0 | 0 | 3 | 33 |

Lista completa, com empenhado e liquidado, no CSV.

- **[Fato] O PNCP mostra só parte das compras.** A Jade AZ recebeu R$ 3,0 mi em 2024 e R$ 2,5 mi em 2025, mas o pregão de perecíveis de 2024 (5/2024) não tem nenhum vencedor publicado no PNCP. As compras aconteceram; o resultado é que não foi publicado.
- **[Fato]** O preparo da merenda é terceirizado desde 2019: Politori até 2021, União em 2021 e Star Nutri desde então. O pregão para um novo contrato (55/2025, R$ 4,87 mi) segue sem resultado, e em 16/11/2026 a Prefeitura contratou a Star Nutri **em caráter emergencial** por R$ 342.580,41 por um mês ([contrato 135/2026](https://pncp.gov.br/app/contratos/46634218000107/2026/135)).
- **[Fato]** Jade AZ e NTB Comercial, que também recebeu em 2025, ficam em Franco da Rocha (SP) e têm sócios com o sobrenome Assunção (Receita Federal, via BrasilAPI). Vale conferir se disputaram os mesmos pregões.

**[Cálculo] Agricultura familiar x repasse do FNDE**

| Ano | Repasse FNDE (R$) | Pago a cooperativa/associação da agricultura familiar (R$) | % | Mínimo legal |
|---|---:|---:|---:|---:|
| 2019 a 2022 | 2.230.792 | 0 | 0% | 30% |
| 2023 | 934.839 | 223.041 | 23,9% | 30% |
| 2024 | 950.919 | 0 | 0% | 30% |
| 2025 | 943.056 | 0 | 0% | 30% |
| 2026 (até out.) | 1.069.328 | 47.500 | 4,4% | 45% |

Limite: a API do TCE não identifica agricultor pessoa física, então compras diretas de produtores individuais não entram na conta. Mesmo assim, só houve chamada pública da agricultura familiar no PNCP em 2026 (seção 2). Se executado por inteiro, o contrato de 2026 (R$ 519,6 mil) daria cerca de 39% do repasse anual estimado, ainda abaixo dos 45%. **[Cálculo]**

## 7. A agricultura familiar de Taquarituba (Censo Agropecuário 2017)

Fonte: IBGE, SIDRA tabelas 6880, 6885 e 6912; download por [`scripts/censo_agro_familiar.py`](../scripts/censo_agro_familiar.py), dados em [`../02-economia/dados/censo_agro_2017_agricultura_familiar.csv`](../02-economia/dados/censo_agro_2017_agricultura_familiar.csv). "Agricultura familiar" segue a Lei 11.326/2006.

| Indicador | Taquarituba | Itararé | Itaporanga | Estado de SP |
|---|---:|---:|---:|---:|
| Estabelecimentos agropecuários | 594 | 682 | 924 | 188.620 |
| ...da agricultura familiar | 346 (58%) | 500 (73%) | 678 (73%) | 122.555 (65%) |
| Área da agricultura familiar (% da área) | 6.117 ha (16%) | 8.114 ha (9%) | 11.603 ha (35%) | 13% |
| Pessoas ocupadas na agricultura familiar | 767 | 1.066 | 1.054 | 281.535 |
| ...com laço de parentesco com o produtor | 636 | 996 | 981 | 235.675 |
| Estabelecimentos familiares que produzem leite | 95 | 199 | 241 | 30.658 |
| Leite produzido pela agricultura familiar (mil litros/ano) | 1.847 (27% do total) | 3.610 | 5.219 | 741.325 |

- **[Fato]** Taquarituba tinha 346 estabelecimentos familiares e 636 pessoas trabalhando neles com laço de parentesco com o produtor. É o retrato mais próximo do **segurado especial** do INSS (quem trabalha na terra em regime de economia familiar), mas não é a mesma coisa. O número de segurados especiais do INSS por município **não foi localizado** em fonte aberta acessível.
- **[Fato]** 95 estabelecimentos familiares produziam leite, e 81 deles vendiam leite cru.
- **[Fato]** O município criou o Serviço de Inspeção Municipal, SIM ([Lei Complementar 313/2022](https://www.taquarituba.sp.gov.br/legislacao/lista/2022/categoria/12/leis-complementares/)), e publicou o regulamento do SIM/POA em 2024 ([Diário Oficial 1292](https://www.taquarituba.sp.gov.br/admin/globalarq/diario-eletronico/diario/2Aw33Rax22ZAAsTc.pdf)), ligado à Coordenadoria de Agricultura ou ao consórcio AMVAPA. **Não localizado:** quantos estabelecimentos estão registrados no SIM.
- **Não localizado:** crédito do Pronaf por município (a API do Banco Central, SICOR, respondeu com erro em 29/11/2026) e número de CAF/DAP ativas (site do MDA fora do ar).

## 8. Leitura

1. **[Análise] A Prefeitura está longe do mínimo da agricultura familiar.** De 2019 a 2025 houve compra de cooperativa ou associação familiar em um só ano (2023, 23,9% do repasse). Em 2026 o mínimo subiu para 45%, e até outubro foram pagos 4,4%. Se não houver compras de agricultores pessoa física fora do que aparece aqui, a regra do art. 14 da Lei 11.947/2009 não vem sendo cumprida. Isso pode ser cobrado pelo Conselho de Alimentação Escolar (CAE) e é verificado na prestação de contas ao FNDE.
2. **[Análise] Há produtor local, mas ele não chega à merenda.** São 346 estabelecimentos familiares e 95 produtores familiares de leite. Mesmo assim, os vencedores da chamada de 2026 vieram de Itararé e Itaporanga, onde a agricultura familiar é mais organizada em cooperativa e associação. A lei manda priorizar o produtor local, mas para isso ele precisa se apresentar com CAF e projeto de venda, sozinho ou em grupo.
3. **[Análise] O leite é o caso mais claro.** O SIM existe no papel desde 2022 e o leite cresceu 7 vezes desde 2010, mas leite e iogurte da merenda vão para pregão, que ganham atacadistas de fora. Uma chamada pública de laticínios com produtor ou laticínio local registrado no SIM atenderia ao mesmo tempo a regra dos 45% e a economia da cidade.
4. **[Fato]** O pregão de perecíveis de 2024 (R$ 7,8 mi estimados) e o de estocáveis de 2024 (R$ 3,6 mi) não têm nenhum item com resultado no PNCP, e os de 2026 estão pela metade. Mas os pagamentos do TCE mostram que as compras foram feitas. É falha de publicação no PNCP, que a Lei 14.133/2021 torna obrigatória, já apontada na seção 2 de [contratacoes-pncp-2024-2026.md](contratacoes-pncp-2024-2026.md).
5. **[Fato]** O preparo da merenda está há um ano sem licitação concluída e agora roda com contrato emergencial.

## 9. Para pedir pela LAI

- Prestação de contas do PNAE ao FNDE (SIGPC) de 2023, 2024 e 2025, com o valor gasto em agricultura familiar e o percentual atingido.
- De quem a Prefeitura comprou leite, iogurte, leite em pó e queijo para a merenda em 2024, 2025 e 2026, com notas de empenho.
- Resultado e atas dos pregões 5/2024, 27/2024 e 27/2026 (laticínios e carnes) e do pregão 55/2025 (preparo da merenda).
- Chamadas públicas da agricultura familiar de 2019 a 2025, se houve, e por que não houve produtor de Taquarituba entre os vencedores em 2026.
- Quantos estabelecimentos estão registrados no SIM/POA e quais produtos.
- Pareceres do CAE (Conselho de Alimentação Escolar) sobre as contas do PNAE de 2023 a 2025.
