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

**[Fato] 2024:** Geykson Emanoel Chicomini (CNPJ 21.974.669/0001-54, atacadista de hortifrúti com sede em Taquarituba desde 2015, segundo a Receita Federal via BrasilAPI) ganhou os 43 itens do pregão 23/2024 (R$ 1,96 mi) e também o contrato da dispensa 43/2024 (R$ 59,4 mil).

## 3. Leite e laticínios da merenda

**[Fato]** Na API de itens do PNCP, os itens de laticínios das escolas aparecem como "em andamento", sem vencedor. Mas as **atas de registro de preços** desses pregões estão publicadas no PNCP (consulta de 29/11/2026), e nelas aparece quem ganhou e por quanto. O lote de laticínios ficou com a **Jade AZ Comercial de Alimentos** (Franco da Rocha, SP) em 2024 e em 2026:

| Item | Ata 2024 (pregão 5/2024, assinada em 10/04/2024) | Ata 2026 (pregão 27/2026, assinada em 21/08/2026) |
|---|---|---|
| Queijo muçarela, 2 t | R$ 50,00/kg = R$ 100.000 (Italac) | R$ 73,00/kg = R$ 146.000 (Italac) |
| Iogurte, 30 mil un. | R$ 4,20 = R$ 126.000 (Kinagurt) | iogurte líquido R$ 4,05 = R$ 121.500 (Kinagurt) |
| Iogurte integral, 50 mil un. (2024) / iogurte desnatado banana e morango, 40 mil un. (2026) | R$ 3,70 = R$ 185.000 (Kinagurt) | R$ 6,10 e R$ 6,65 = R$ 255.000 (Kinagurt) |
| Leite fermentado, 10 mil un. | R$ 2,80 = R$ 28.000 (Kinagurt) | — |
| Iogurte zero lactose | 10 mil un. a R$ 3,90 = R$ 39.000 (Frutap) | 1 mil un. a R$ 6,98 = R$ 6.980 (Frutap) |
| **Total do lote de laticínios** | **R$ 478.000** | **R$ 529.480** |

- **[Fato]** A ata é o teto registrado por 12 meses, e não o valor pago. A Prefeitura compra conforme a necessidade. Os pagamentos do TCE-SP saem por fornecedor e não por produto, então **não dá para saber quanto foi pago só em laticínios**.
- **[Fato]** As atas completas: em 2024, a Jade AZ ficou com R$ 7,09 mi, quase todos os lotes de perecíveis, e a Casa de Carnes Filé do Boi (Taquarituba) com outro lote. Em 2026, a Jade AZ ficou com R$ 7,19 mi e a Filé do Boi com o lote 5 (carnes suínas, R$ 469,9 mil). Arquivos: [ata 2024](https://pncp.gov.br/pncp-api/v1/orgaos/46634218000107/compras/2024/5/atas/1/arquivos/2), [atas 2026](https://pncp.gov.br/pncp-api/v1/orgaos/46634218000107/compras/2026/27/atas/1/arquivos/1).
- **[Cálculo]** De uma ata para a outra, o preço do quilo de muçarela subiu 46% (R$ 50 para R$ 73). O IPCA do período foi bem menor.
- **[Fato]** Leite em pó: o pregão de estocáveis de 2024 (27/2024) previa 25 t de leite em pó integral, com R$ 854 mil estimados, mas **não tem ata nem resultado no PNCP**. Não se sabe quem forneceu nem por quanto.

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
| Geykson Emanoel Chicomini (Taquarituba) | hortifrúti | 0 | 4 | 834 | 926 | 1.296 | 861 | 3.921 |
| J. M. C. Politori Alimentos (Taquarituba, baixada) | preparo terceirizado | 378 | 0 | 0 | 0 | 0 | 0 | 3.510 (2019-2021) |
| União Alimentação (São Paulo) | preparo terceirizado | 1.824 | 0 | 0 | 0 | 0 | 0 | 1.824 |
| Mega Doce Pão Supermercado | gêneros | 83 | 455 | 262 | 237 | 179 | 44 | 1.532 |
| Graciela Assis da Silva | gêneros | 105 | 223 | 210 | 214 | 285 | 295 | 1.468 |
| Casa de Carnes Filé do Boi | carnes | 0 | 0 | 28 | 192 | 279 | 219 | 717 |
| COAF (Itararé) | agricultura familiar | 0 | 0 | 193 | 0 | 0 | 45 | 238 |
| Assoc. Agricultores Familiares de Itaporanga | agricultura familiar | 0 | 0 | 30 | 0 | 0 | 3 | 33 |

Lista completa, com empenhado e liquidado, no CSV.

- **[Fato] O PNCP mostra só parte das compras.** A Jade AZ recebeu R$ 3,0 mi em 2024 e R$ 2,5 mi em 2025. No pregão de perecíveis de 2024 (5/2024), o PNCP não mostra vencedor por item, mas tem a ata de registro de preços, que dá à Jade AZ R$ 7,09 mi (seção 3). Já o pregão de estocáveis de 2024 (27/2024) não tem resultado nem ata.
- **[Fato]** O preparo da merenda é terceirizado desde 2019: Politori até 2021, União em 2021 e Star Nutri desde então. O pregão para um novo contrato (55/2025, R$ 4,87 mi) segue sem resultado, e em 16/11/2026 a Prefeitura contratou a Star Nutri **em caráter emergencial** por R$ 342.580,41 por um mês ([contrato 135/2026](https://pncp.gov.br/app/contratos/46634218000107/2026/135)).
- **[Fato]** Jade AZ e NTB Comercial, que também recebeu em 2025, ficam em Franco da Rocha (SP) e têm sócios com o sobrenome Assunção (Receita Federal, via BrasilAPI). Vale conferir se disputaram os mesmos pregões.

**Agricultura familiar x repasse do FNDE**

**[Fato] 2011 a 2022, dado oficial do FNDE.** O painel "Aquisição da Agricultura Familiar no PNAE" soma todas as compras declaradas pela Prefeitura, inclusive de agricultor pessoa física. Dados em [`dados/fnde_pnae_agricultura_familiar_2011_2022.csv`](dados/fnde_pnae_agricultura_familiar_2011_2022.csv).

| Ano | Comprado da agricultura familiar (R$ mil, aprox.) | % do repasse | Mínimo legal |
|---|---:|---:|---:|
| 2011 | 0 | 0% | 30% |
| 2012 | 53 | 12,4% | 30% |
| 2013 | 24 | 5,1% | 30% |
| 2014 | 14 | 2,9% | 30% |
| 2015 | 12 | 2,3% | 30% |
| 2016 | 0 | 0% | 30% |
| 2017 | 6 | 1,0% | 30% |
| 2018 | sem dado no painel | — | 30% |
| 2019 | 5 | 1,0% | 30% |
| 2020 | 0 | 0% | 30% |
| 2021 | 0 | 0% | 30% |
| 2022 | 0 | 0% | 30% |

- **[Fato]** Para comparação, o painel mostra 45,15% para o Brasil em 2022 (todas as entidades executoras).
- **[Fato]** Houve chamada pública da agricultura familiar em 2018 ([Chamada Pública 002/2018](https://www.taquarituba.sp.gov.br/public/admin/globalarq/licitacao/arquivo/ddecac1c5a8b460d73ccde30aba1f1df.pdf)), e em 2019 o então vereador Éder Miano Pereira pediu a "readequação dos contratos de aquisição de alimentos e gêneros alimentícios da agricultura familiar para alimentação escolar" ([Requerimento 25/2019](https://camarataquarituba.sp.gov.br/index1.php?pag=T0RVPU9UST1PRFk9T1dFPU9UST1PR009T1RVPU9XUT1PVGc9T1dVPQ%3D%3D&ano=2019&tp=3&codAutor=&numFom=&ementaForm=&subtipo=&pg=4)). Os contratos de 2019 somaram cerca de R$ 5 mil (1% do repasse), segundo o FNDE.

**[Cálculo] 2023 a 2026, estimativa própria.** O FNDE ainda não publicou esses anos. A conta abaixo usa só pagamentos do TCE-SP a cooperativas e associações; compras de agricultor pessoa física não aparecem identificadas na API do TCE.

| Ano | Repasse FNDE (R$) | Pago a cooperativa/associação da agricultura familiar (R$) | % | Mínimo legal |
|---|---:|---:|---:|---:|
| 2023 | 934.839 | 223.041 | 23,9% | 30% |
| 2024 | 950.919 | 0 | 0% | 30% |
| 2025 | 943.056 | 0 | 0% | 30% |
| 2026 (até out.) | 1.069.328 | 47.500 | 4,4% | 45% |

Só houve chamada pública da agricultura familiar no PNCP em 2026 (seção 2). Se executado por inteiro, o contrato de 2026 (R$ 519,6 mil) daria cerca de 39% do repasse anual estimado, ainda abaixo dos 45%. **[Cálculo]**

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
- **[Fato]** Existe laticínio com sede no município: Leite dos Anjos (razão social Ariane de Almeida Ltda, CNPJ 04.386.068/0001-01), ativo desde 05/04/2001, CNAE 10.52-0-00 (fabricação de laticínios), empresa de pequeno porte, no bairro Lageado (Receita Federal, via BrasilAPI). O CNPJ não aparece entre os credores da Prefeitura no TCE-SP de 2019 a 2026 nem entre os vencedores no PNCP. **Não localizado:** se o laticínio fornece para o Viva Leite (programa estadual, pago pelo Estado).
- **[Relato da proprietária, por mensagem, 29/11/2026]** Consultada sobre esta análise, a proprietária do Leite dos Anjos confirmou que não vende para a Prefeitura. Ela contou o seguinte:
  - Vende para o governo estadual por licitação, inclusive para a penitenciária. Entrega quando ganha a licitação.
  - O resto das vendas vai para supermercados e padarias.
  - Capta e vende de 3.000 a 4.000 litros por dia, a maior parte na região. Em Taquarituba vende pouco.
  - O laticínio tem registro no **SISP** (Serviço de Inspeção de São Paulo, estadual). Com ele, os produtos podem ser vendidos em todo o Estado de São Paulo, inclusive para a Prefeitura e para a merenda. Ou seja, a falta de registro sanitário não impede a venda ao município.
  - Nunca ficou sabendo dos pregões de laticínios da merenda (5/2024 e 27/2026) e por isso não participou.
  - Não disse se as vendas ao Estado incluem o Viva Leite, nem de onde vem o leite que capta.
- **[Fato]** A Penitenciária de Taquarituba (Secretaria da Administração Penitenciária, UASG 380265) compra perecíveis por pregão eletrônico próprio, por exemplo o [Pregão 90016/2024](https://alertalicitacao.com.br/!licitacao/CN-380265-5-900162024) (gêneros perecíveis de setembro a outubro de 2024). Essas compras são do Estado e não passam pelas contas da Prefeitura. **Não verificado:** quais itens o laticínio ganhou e por quanto.
- **[Cálculo]** 3.000 a 4.000 litros por dia dão de 1,1 a 1,5 milhão de litros por ano. Para comparar: em 2017 os 95 produtores familiares de leite do município produziram 1,85 milhão de litros (tabela acima). Isso mostra a escala, mas não quer dizer que o laticínio compre esse leite.
- **Não localizado:** crédito do Pronaf por município (a API do Banco Central, SICOR, respondeu com erro em 29/11/2026) e número de CAF/DAP ativas (site do MDA fora do ar).

## 8. Estruturas para a agricultura familiar: galpão, tanques-rede e hidroponia

**[Fato] Convênios federais.** Consulta ao Portal da Transparência (119 convênios federais com Taquarituba, em 29/11/2026). Os ligados à agropecuária:

| Nº | Início | Órgão | Objeto | Valor (R$) |
|---|---|---|---|---:|
| 444439 | 31/12/2001 | Ministério da Agricultura | Estímulo à produção agropecuária | 50.000 |
| 444808 | 31/12/2001 | Ministério da Agricultura | Estímulo à produção agropecuária / desenvolvimento rural | 200.000 |
| 605810 | 21/12/2007 | Ministério do Desenvolvimento Agrário | Aquisição e instalação de tanques de resfriamento de leite | 40.740 |
| 636698 | 24/11/2008 | Ministério da Agricultura | Patrulha mecanizada | 97.500 |
| 754138 | 31/12/2010 | Ministério da Agricultura | Patrulha agrícola mecanizada e implementos | 97.500 |
| 901845 | 31/12/2020 | Ministério da Agricultura | Equipamento de mecanização agrícola | 114.600 |
| 908924 | 31/12/2020 | Ministério da Agricultura | Aquisição de equipamentos | 100.275 |

Nenhum convênio federal de 2009 a 2016 trata de galpão, tanques-rede ou hidroponia. Se essas estruturas vieram de fora do município, vieram do Estado.

**[Fato] Galpão de Agronegócios.**
- O tornado de 22/09/2013 destruiu o "galpão de agronegócios" da Prefeitura, junto com a rodoviária e um centro esportivo ([Exame](https://exame.com/brasil/apos-tornado-taquarituba-ainda-pode-perder-industrias/); [Estado de Minas](https://www.em.com.br/app/noticia/nacional/2013/09/29/interna_nacional,454286/taquarituba-passa-por-mutirao-solidario-apos-tornado.shtml)). O Estado anunciou que custearia a reconstrução.
- A Moção 47/2013, aprovada em 25/11/2013, credita ao prefeito Miderson Zanello Milléo a obtenção de R$ 230.000 do governo estadual para a reconstrução do Galpão de Agronegócios ([Câmara](https://camarataquarituba.sp.gov.br/index1.php?pag=T1RjPU9EZz1PVFU9T0dFPU9EWT1PR0k9T1RZPU9XST0%3D&idver=1&idleg=&tpBusca=mocao&palavraChave=&dataInicial=&dataFinal=&id_protocolo_dinamico=&pg=4)).
- Hoje o Almoxarifado Municipal fica na Av. Dorival Dognani, 1.283, Distrito Industrial ([edital da Prefeitura](https://www.taquarituba.sp.gov.br/public/admin/globalarq/licitacao/arquivo/50f12382d176937458f7e87ffd6e9316.pdf)); a garagem e as coordenadorias de Obras e de Limpeza ficam no nº 1.087.
- **[Relato, não verificado]** Moradores contam que o galpão veio de um programa do governo estadual destinado à agricultura familiar, com boxes para os produtores revenderem, e que hoje é usado como almoxarifado. **Não localizado:** o convênio estadual original (ano, programa, finalidade), a prova de que o galpão reconstruído é o prédio do almoxarifado e a data da mudança de uso. Se a finalidade do convênio era a agricultura familiar, a mudança de uso pode ser questionada junto ao TCE-SP e à Secretaria de Agricultura do Estado.

**[Fato] Tanques-rede.**
- Em maio de 2010, técnicos do Instituto GIA e do Ministério da Pesca e Aquicultura apresentaram na Câmara de Taquarituba, em assembleia do CONSAD Sudoeste Paulista, um projeto de piscicultura em tanques-rede na represa de Jurumirim ([CATI Regional Avaré](http://avarecati.blogspot.com/2010/05/)).
- Um diagnóstico de campo feito de julho a outubro de 2011 (convênio MPA e Instituto GIA; monografia de Zootecnia da UFPR) registra que o projeto de tanques-rede promovido pela Prefeitura para a comunidade de pescadores da Ponte de Taquarituba foi **abandonado**: os tanques ficaram num braço de rio poluído, em local ruim para o manejo e longe da comunidade, com relato de muita mortandade de peixes ([monografia](https://gia.org.br/portal/wp-content/uploads/2019/12/MONO_SHERON_16.11.pdf)). **Não localizado:** origem do recurso, quantidade de tanques e destino atual.

**Hidroponia.** **[Relato, não verificado]** Moradores contam que o município recebeu uma estrutura completa de hidroponia. O programa estadual Hortalimento (Decreto 50.233/2005, Codeagro) repassa a prefeituras, por convênio, recursos para estufa hidropônica, mas **não foi localizado** registro de Taquarituba no programa.

## 9. Os pregões de alimentos cumpriram as regras de divulgação e de preferência à pequena empresa?

Verificação feita em 29/11/2026 nos três pregões grandes de alimentos da merenda. Fontes: dados e editais no PNCP (API `/compras/{ano}/{seq}` e `/arquivos`), Diário Oficial do Estado de SP e buscas no Diário Oficial do município e na Gazeta de S.Paulo. O site da Prefeitura e o Diário Oficial do município não abriram por acesso automatizado, então o que segue não esgota a checagem. Esta seção não é parecer jurídico.

| PNCP | Pregão / processo | Objeto | Edital no PNCP | Fim das propostas | Dias úteis | Critério | Cota ou itens só para ME/EPP |
|---|---|---|---|---|---:|---|---|
| [5/2024](https://pncp.gov.br/app/editais/46634218000107/2024/5) | 005/2024, proc. 009/2024 | Perecíveis (inclui iogurte e queijo) | 08/02/2024 | 15/03/2024 | 24 | menor preço por lote | não |
| [27/2024](https://pncp.gov.br/app/editais/46634218000107/2024/27) | 013/2024, proc. 022/2024 | Estocáveis (inclui leite em pó, 25 t) | 05/04/2024 | 03/05/2024 | 19 (10 após a retificação) | menor preço por lote | não |
| [27/2026](https://pncp.gov.br/app/editais/46634218000107/2026/27) | 009/2026, proc. 040/2026 | Perecíveis (lote 7: mussarela e iogurtes, R$ 624 mil) | 24/03/2026 | 06/04/2026 | **8** | menor preço por lote | não |

**[Fato] Prazo.** Para compra de bens pelo menor preço, a Lei 14.133/2021 (art. 55, I, a) exige pelo menos 8 dias úteis entre a divulgação do edital e o fim das propostas. Os três pregões cumprem o prazo. O de 2026 ficou exatamente no mínimo: 8 dias úteis, já descontada a Sexta-feira Santa de 03/04/2026. Se houve feriado municipal no período, o prazo ficou abaixo do mínimo **[cálculo]**.

**[Fato] Divulgação.** A lei exige o edital completo no PNCP e, desde que o Congresso derrubou o veto ao art. 54, § 1º, também o extrato no Diário Oficial e em jornal diário de grande circulação.
- Os três editais estão no PNCP.
- O pregão 013/2024 (estocáveis) foi retificado. O aviso da retificação saiu no Diário Oficial do Estado de 18/04/2024 (Caderno Municípios), com o edital novo disponível a partir de 18/04/2024. Mas o **edital retificado não foi publicado no PNCP**, que tem só o edital original de 05/04/2024. O art. 55, § 1º, manda divulgar as modificações do edital "na mesma forma" da divulgação inicial.
- Em outros pregões de 2024 a 2026, a Prefeitura publicou os avisos no Diário Oficial do município, no do Estado e na Gazeta de S.Paulo, jornal da capital. **Não localizado:** o extrato dos pregões 005/2024 e 009/2026 no Diário Oficial do município e em jornal.
- **[Análise]** Mesmo cumprindo a lei, publicar num jornal da capital e num portal nacional quase não alcança o produtor da cidade. É coerente com o relato da proprietária do Leite dos Anjos, que nunca soube dos pregões. A lei não obriga a convidar fornecedores locais, mas também não impede: a Prefeitura poderia avisá-los.

**[Fato] Pequena empresa.** Os três editais são de "ampla concorrência", sem lote ou cota reservados a microempresas e empresas de pequeno porte (ME/EPP). Eles só aplicam o empate ficto, a preferência prevista quando a ME/EPP fica até 5% acima da melhor proposta. A Lei Complementar 123/2006 (art. 48) manda reservar para ME/EPP os itens de até R$ 80 mil e, na compra de bens divisíveis, uma cota de até 25%. Permite ainda dar prioridade a empresas locais e regionais. Só dispensa isso nos casos do art. 49, por exemplo quando não há pelo menos três ME/EPP competitivas na região ou quando a reserva é desvantajosa. **Os editais não trazem justificativa com base no art. 49.**
- Por que os itens foram juntados em lotes? O edital diz que as empresas do ramo "se mostram mais interessadas" em grandes quantidades. Com isso, um laticínio que faz iogurte e queijo teria de disputar um lote de R$ 624 mil.
- **[Análise]** Alimentos são bens divisíveis, e o Leite dos Anjos é empresa de pequeno porte. A falta de cota reservada e de justificativa é um ponto que o TCE-SP pode examinar. Se houve justificativa, ela deve estar no processo, e não no edital.

**[Fato]** Em 2024 o vereador Virgílio Eugenio de Almeida pediu à Prefeitura cópia integral do pregão 005/2024 (Requerimento 35/2024, Câmara Municipal). Não localizei a resposta.

**[Fato] O leite da merenda é em pó.** O maior item de leite é o leite em pó integral do pregão de estocáveis: 25 toneladas, R$ 854 mil estimados em 2024. Os laticínios frescos são mussarela e iogurte. Um laticínio local só entra nesses itens, a não ser que a Prefeitura passe a comprar leite fluido.

## 10. Leitura

1. **[Fato] Taquarituba nunca chegou ao mínimo da agricultura familiar.** Pelo FNDE, de 2011 a 2022 o melhor ano foi 2012 (12,4%); de 2020 a 2022 foi zero, enquanto o Brasil chegou a 45% em 2022. De 2023 a 2026, pelos pagamentos a cooperativas e associações, foram 23,9%, 0%, 0% e 4,4% (até outubro). Em nenhum ano com dado desde 2011 a regra do art. 14 da Lei 11.947/2009 foi cumprida, em três governos diferentes. Isso pode ser cobrado pelo Conselho de Alimentação Escolar (CAE) e é verificado na prestação de contas ao FNDE.
2. **[Análise] Há produtor local, mas ele não chega à merenda.** São 346 estabelecimentos familiares e 95 produtores familiares de leite. Mesmo assim, os vencedores da chamada de 2026 vieram principalmente de Itararé e Itaporanga, onde a agricultura familiar é mais organizada em cooperativa e associação. A lei manda priorizar o produtor local, mas para isso ele precisa se apresentar com CAF e projeto de venda, sozinho ou em grupo.
3. **[Análise] O leite é o caso mais claro.** Há laticínio no município desde 2001, o SIM existe desde 2022 e a produção de leite cresceu 7 vezes desde 2010. Mesmo assim, leite, iogurte e queijo da merenda ficaram fora da chamada da agricultura familiar de 2026 e foram para os pregões de perecíveis por lote, ganhos pela Jade AZ, de Franco da Rocha, com iogurte Kinagurt e queijo Italac (seção 3). Uma chamada pública de leite e derivados atenderia ao mesmo tempo a regra dos 45% e a economia da cidade. A proprietária do laticínio local confirma que não vende para a Prefeitura. A empresa já vende para o setor público, mas para o Estado (penitenciária), por licitação. Ou seja, tem capacidade de entrega, registro sanitário estadual (SISP) e experiência com compras públicas, mas diz que nunca soube dos pregões de laticínios da Prefeitura. Os editais estão no PNCP, então a publicação formal existiu. Só que um fornecedor local, que já disputa licitações do Estado, não chegou a saber deles. Isso sugere que a Prefeitura não divulga as compras entre os produtores da cidade, ou que essa divulgação não chega a eles. Um ponto de cautela: ela é empresa (Ltda). Na chamada da agricultura familiar, quem pode vender são produtores e grupos com CAF. Por isso, a Prefeitura compraria dela pelos pregões comuns, ou compraria leite dos produtores familiares que entregam ao laticínio, se eles se organizarem com CAF.
4. **[Fato]** Na API de itens do PNCP, o pregão de perecíveis de 2024 (R$ 7,8 mi estimados) não tem nenhum item com resultado, e o de 2026 está pela metade. Mesmo assim, os dois têm ata de registro de preços publicada. Já o de estocáveis de 2024 (R$ 3,6 mi) não tem resultado nem ata, mas os pagamentos do TCE mostram que as compras foram feitas. É falha de publicação no PNCP, que a Lei 14.133/2021 torna obrigatória, já apontada na seção 2 de [contratacoes-pncp-2024-2026.md](contratacoes-pncp-2024-2026.md).
5. **[Fato]** O preparo da merenda está há um ano sem licitação concluída e agora roda com contrato emergencial.
6. **[Análise]** Estruturas pensadas para o pequeno produtor (tanques-rede em 2010 e 2011, galpão de agronegócios) foram abandonadas ou tiveram destino incerto. Falta documentar o caso do galpão antes de qualquer conclusão.

## 11. Para pedir pela LAI

- Prestação de contas do PNAE ao FNDE (SIGPC) de 2023, 2024 e 2025, com o valor gasto em agricultura familiar e o percentual atingido.
- De quem a Prefeitura comprou leite, iogurte, leite em pó e queijo para a merenda em 2024, 2025 e 2026, com notas de empenho.
- Resultado e atas dos pregões 5/2024, 27/2024 e 27/2026 (laticínios e carnes) e do pregão 55/2025 (preparo da merenda).
- Comprovantes de publicação dos avisos dos pregões 005/2024, 013/2024 (original e retificação) e 009/2026 no Diário Oficial do município e em jornal de grande circulação, com nome do jornal e data.
- Justificativa, com base no art. 49 da LC 123/2006, para não reservar cota nem itens para ME/EPP nesses pregões. Estudo que embasou a compra por lote.
- Resposta da Prefeitura ao Requerimento 35/2024 da Câmara (cópia do pregão 005/2024).
- Chamadas públicas da agricultura familiar de 2019 a 2025, se houve, e por que não houve produtor de Taquarituba entre os vencedores em 2026.
- Quantos estabelecimentos estão registrados no SIM/POA e quais produtos.
- Pareceres do CAE (Conselho de Alimentação Escolar) sobre as contas do PNAE de 2023 a 2025.
- Galpão de Agronegócios: convênio estadual original (ano, programa, valor e finalidade), convênio da reconstrução de 2013/2014 (R$ 230 mil), lei municipal que autorizou, endereço do prédio e desde quando é usado como almoxarifado.
- Tanques-rede e estufa de hidroponia: origem do recurso, termo de recebimento, registro no patrimônio municipal e localização atual.
