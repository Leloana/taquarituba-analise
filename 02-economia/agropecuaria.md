# Agropecuária de Taquarituba (SP)

Dados levantados em 20/10/2026. Todos os números de produção são **oficiais** do IBGE, salvo indicação.

## Fontes

- IBGE, Produção Agrícola Municipal (PAM), tabela 5457, 2002 a 2025: https://sidra.ibge.gov.br/tabela/5457
- IBGE, Pesquisa da Pecuária Municipal (PPM), tabelas 3939 (rebanhos) e 74 (produtos de origem animal), 2002 a 2025: https://sidra.ibge.gov.br/tabela/3939 e https://sidra.ibge.gov.br/tabela/74
- IBGE, PIB dos Municípios (peso do agro no valor adicionado): https://sidra.ibge.gov.br/tabela/5938
- MDIC Comex Stat (exportações): https://comexstat.mdic.gov.br
- Dados: `dados/pam_lavouras_taquarituba.csv`, `dados/pam_comparativo_vizinhos_2025.csv`, `dados/ppm_pecuaria_taquarituba.csv`, `dados/exportacoes_taquarituba_2015_2025.csv`, `dados/censo_agro_2017_agricultura_familiar.csv` (agricultura familiar no Censo Agro 2017, gerado por `scripts/censo_agro_familiar.py`; análise em [merenda-fornecedores.md](../05-financas-publicas/merenda-fornecedores.md#7-a-agricultura-familiar-de-taquarituba-censo-agropecuário-2017))

## Peso no PIB

Agropecuária = 15,2% do valor adicionado em 2021 (R$ 132,3 milhões). Era 16,6% em 2010 e caiu para 8% a 10% entre 2013 e 2019. Voltou a subir em 2020 com a alta de preço dos grãos. Fonte: IBGE tabela 5938. Não há quebra setorial oficial para 2022 e 2023.

## Lavouras em 2025 (PAM 2025, oficial)

Área plantada total: 49.819 ha. Valor da produção: R$ 407,7 milhões.

| Produto | Área plantada (ha) | Produção (t) | Rendimento (kg/ha) | Valor (R$ mil) | % do valor |
|---|---|---|---|---|---|
| Soja | 20.700 | 79.512 | 3.841 | 163.000 | 40,0% |
| Milho | 9.390 | 68.542 | 7.299 | 82.006 | 20,1% |
| Café arábica | 700 | 1.470 | 2.100 | 51.450 | 12,6% |
| Sorgo | 9.800 | 40.602 | 4.143 | 35.161 | 8,6% |
| Trigo | 5.400 | 21.510 | 3.983 | 25.812 | 6,3% |
| Feijão | 2.000 | 6.360 | 3.180 | 23.322 | 5,7% |
| Laranja | 400 | 16.320 | 40.800 | 19.992 | 4,9% |
| Triticale | 1.000 | 2.700 | 2.700 | 2.619 | 0,6% |
| Batata inglesa | 38 | 1.520 | 40.000 | 1.781 | 0,4% |
| Cana de açúcar | 227 | 10.215 | 45.000 | 1.389 | 0,3% |

Áreas somam mais de 49 mil ha porque milho safrinha, sorgo e trigo ocupam a mesma terra da soja em outra época do ano.

## Evolução anual 2002 a 2025 (PAM, oficial)

Área plantada em hectares; valor em R$ mil correntes. "-" = sem registro na PAM.

| Ano | Área total | Valor total | Soja ha | Milho ha | Feijão ha | Trigo ha | Cana ha |
|---|---|---|---|---|---|---|---|
| 2002 | 20.346 | 40.489 | 1.500 | 8.800 | 6.200 | - | 1.550 |
| 2003 | 22.452 | 33.819 | 1.500 | 10.000 | 3.400 | 4.500 | 1.550 |
| 2004 | 22.490 | 39.338 | 3.000 | 8.300 | 5.100 | 2.800 | 1.500 |
| 2005 | 26.306 | 35.392 | 4.000 | 12.300 | 2.800 | 3.000 | 1.575 |
| 2006 | 33.060 | 58.566 | 3.000 | 15.000 | 7.036 | 3.610 | 1.500 |
| 2007 | 24.602 | 58.540 | 3.000 | 10.000 | 4.000 | 1.000 | 3.500 |
| 2008 | 31.858 | 88.233 | 2.550 | 13.740 | 7.801 | 3.250 | 1.600 |
| 2009 | 36.150 | 61.865 | 4.000 | 12.200 | 6.000 | 2.000 | 4.000 |
| 2010 | 29.030 | 89.527 | 4.000 | 12.200 | 6.000 | - | 4.000 |
| 2011 | 24.090 | 78.762 | 6.000 | 7.600 | 3.500 | - | 4.000 |
| 2012 | 30.420 | 96.823 | 8.000 | 12.000 | 3.530 | - | 4.000 |
| 2013 | 30.420 | 83.018 | 8.000 | 12.000 | 3.530 | - | 4.000 |
| 2014 | 30.420 | 88.829 | 8.000 | 12.000 | 3.530 | - | 4.000 |
| 2015 | 37.200 | 155.756 | 13.500 | 9.500 | 3.000 | 3.500 | 3.500 |
| 2016 | 35.897 | 177.815 | 14.000 | 8.000 | 2.500 | 5.000 | 2.000 |
| 2017 | 34.947 | 146.265 | 14.500 | 8.300 | 2.500 | 4.250 | 1.000 |
| 2018 | 41.751 | 165.848 | 19.800 | 8.000 | 2.000 | 5.800 | 1.000 |
| 2019 | 42.801 | 202.225 | 20.100 | 7.700 | 2.500 | 6.000 | 1.000 |
| 2020 | 42.519 | 302.277 | 20.400 | 7.030 | 2.318 | 8.165 | 300 |
| 2021 | 46.904 | 407.650 | 22.000 | 8.600 | 2.300 | 6.000 | 300 |
| 2022 | 43.279 | 483.847 | 22.500 | 6.500 | 2.600 | 6.000 | 278 |
| 2023 | 44.445 | 317.636 | 24.500 | 6.200 | 1.145 | 6.000 | 217 |
| 2024 | 44.441 | 258.577 | 22.000 | 8.700 | 2.500 | 4.000 | 227 |
| 2025 | 49.819 | 407.733 | 20.700 | 9.390 | 2.000 | 5.400 | 227 |

Valores de 2011 a 2014 repetidos (mesma área) sugerem que o IBGE manteve estimativa sem atualização local nesses anos. Produto a produto, com produção, rendimento e valor, em `dados/pam_lavouras_taquarituba.csv`.

O que mudou:
- **Virada para a soja.** Até 2010 a cidade era de milho e feijão (a soja tinha 1.500 ha em 2002). A soja cresceu em três degraus (2011, 2015 e 2018), passou de 20 mil ha em 2019 e virou a principal cultura desde 2015. Pico de 24.500 ha em 2023; recuou um pouco em 2024 e 2025.
- **Feijão perdeu espaço** (6 mil para 2 mil ha), mas segue relevante em valor.
- **Cana praticamente sumiu** (4 mil ha de 2009 a 2014; 1 mil ha em 2017; 227 ha em 2025). No mesmo período, a empresa Taquarituba Agroindustrial S.A., com CNAE de fabricação de álcool e sede em Taquarituba, aparece como "em recuperação judicial" em documento da PGFN (https://www.gov.br/pgfn/pt-br/assuntos/divida-ativa-da-uniao/transparencia-fiscal-1/painel-dos-parcelamentos/arquivos-de-1-de-julho-de-2025/arquivos/12883-001759-2025-67-termo-e-anexo-tarjado_pesquisavel.pdf). Não encontrei fonte que ligue diretamente as duas coisas; é só coincidência temporal registrada.
- **Sorgo cresceu** (600 ha em 2010 para 9.800 ha em 2025), como cultura de segunda safra.
- **Valor oscila muito com preço e clima.** Em 2024 a soja rendeu só 2.753 kg/ha (contra 3.909 em 2023 e 3.841 em 2025) e o valor total caiu para R$ 258,6 milhões. A PAM não explica a causa; queda dessa ordem costuma ser clima, mas isso não está confirmado aqui.

## Pecuária (PPM, oficial)

Série anual 2002 a 2025 em `dados/ppm_pecuaria_taquarituba.csv`.

| Item | 2010 | 2015 | 2020 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Bovinos (cabeças) | 21.502 | 18.377 | 17.747 | 18.387 | 18.253 | 20.609 |
| Suínos (cabeças) | 15.000 | 19.982 | 23.120 | 5.426 | 5.675 | 6.389 |
| Galináceos (cabeças) | sem registro | 7.393 | 22.850 | 15.760 | 3.097 | 3.100 |
| Leite (mil litros) | 2.254 | 8.675 | 11.664 | 11.487 | 12.033 | 15.783 |
| Valor do leite (R$ mil) | 1.645 | 9.456 | 21.112 | 30.786 | 32.128 | 44.667 |

- **Leite** cresceu 7 vezes em volume desde 2010 e virou a principal renda animal (R$ 44,7 milhões em 2025, mais que o café).
- **Suinocultura** encolheu de 23 mil para 6 mil cabeças entre 2020 e 2023.
- Bovinos estáveis em torno de 18 a 21 mil cabeças. O Caravela cita "abate de bovinos" como segunda atividade que mais emprega com carteira (237 vínculos, RAIS, ano não informado na página; https://www.caravela.info/municipios/sp/taquarituba-sp).

## Exportações (Comex Stat, oficial)

| Ano | Exportações (US$ milhões FOB) | Principal produto |
|---|---|---|
| 2015 | 15,1 | Soja (13,1) |
| 2017 | 41,6 | Milho (21,0) e soja (20,2) |
| 2019 | 7,7 | Soja (7,4) |
| 2020 a 2023 | 0,1 a 0,6 | Preparações capilares, chocolate, panificação |
| 2024 | 53,7 | Café (52,7) |
| 2025 | 58,5 | Café (57,2) |

Atenção: o Comex Stat registra a exportação no município do **domicílio fiscal da empresa exportadora**, não onde o produto foi colhido. O café exportado em 2025 (US$ 57 milhões, algo como R$ 300 milhões) é várias vezes o valor de todo o café colhido no município pela PAM (R$ 51 milhões). Isso indica uma empresa comercial de café registrada em Taquarituba, não produção local [inferência]. Não identifiquei a empresa.

## Comparação com vizinhos (PAM 2025, oficial)

| Município | Área plantada (ha) | Valor lavouras (R$ milhões) | Soja (ha) | Milho (ha) | Trigo (ha) |
|---|---|---|---|---|---|
| Itaí | 86.495 | 1.010,1 | 19.600 | 16.850 | 12.100 |
| Avaré | 60.188 | 785,0 | 19.600 | 3.900 | 4.000 |
| **Taquarituba** | **49.819** | **407,7** | **20.700** | **9.390** | **5.400** |
| Fartura | 12.128 | 284,3 | 5.211 | 2.430 | sem registro |
| Taguaí | 8.615 | 255,2 | 4.180 | 137 | 830 |
| Coronel Macedo | 23.376 | 192,0 | 11.000 | 2.000 | 5.000 |
| Itaporanga | 24.297 | 171,1 | 16.200 | 1.300 | 5.000 |

Taquarituba tem a **maior área de soja** do grupo e o terceiro maior valor de lavouras. Itaí e Avaré faturam mais por terem culturas de maior valor por hectare (Itaí: batata, R$ 142,7 milhões em 2025).
