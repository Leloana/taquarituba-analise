# Taquarituba (SP): análise geral do município

[Portal da Transparência](https://psoltaquarituba.com.br/transparencia) · [Cidade em números](https://psoltaquarituba.com.br/transparencia/painel) · [Dados abertos](https://psoltaquarituba.com.br/transparencia/dados)

Dossiê público montado em 20/10/2026 (educação atualizada em 12/11/2026) com dados abertos (IBGE, DATASUS, SEADE, Atlas Brasil, TSE, Siconfi/Tesouro, TCE-SP, CGU, Câmara e Prefeitura de Taquarituba) e imprensa regional. Código IBGE 3553807, sudoeste paulista, às margens da Represa de Jurumirim.

Cada número nos arquivos detalhados traz fonte com URL e ano, e vem marcado como dado oficial, cálculo próprio ou inferência/análise. O que não foi encontrado está dito explicitamente em cada pasta. Pesquisa feita com apoio de IA (Claude), vale conferir na fonte antes de citar.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [01-demografia](01-demografia/) | População 1991 a 2026, natalidade, mortalidade e causas, pirâmide etária 2010 e 2022, IDHM, educação (IDEB 2025, Censo Escolar 2024 a 2026, abandono e distorção idade-série) |
| [02-economia](02-economia/) | PIB 2002 a 2023, renda 1991 a 2022, desigualdade, classe social estimada, emprego formal, agropecuária, Bolsa Família, exportações |
| [03-bairros](03-bairros/) | Ficha por bairro (renda, infraestrutura, equipamentos, demandas na Câmara), comparação 2010 x 2022 por setor censitário |
| [04-politica](04-politica/) | Eleições municipais 1996 a 2024, gerais 1998 a 2026, eleitorado, perfil ideológico, prefeitura e Câmara, leis 2021 a 2026 |
| [05-financas-publicas](05-financas-publicas/) | LOA/LDO/PPA, receitas e despesas 2013 a 2025, pessoal, dívida, pareceres do TCE 2009 a 2024, IEG-M, emendas parlamentares, contratações no PNCP 2024 a 2026 e inconsistências |
| [06-futuro](06-futuro/) | Planos de governo 2024, projetos estruturantes, desafios, SWOT e propostas |
| [07-cultura](07-cultura/) | Identidade, calendário, equipamentos culturais e incentivos da Prefeitura ao setor |
| [08-estrategia](08-estrategia/) | Brechas e rota para uma candidatura de futuro: juventude, universidade, emprego qualificado, fiscalização |
| [09-mulheres](09-mulheres/) | Políticas para mulheres: leis e estrutura (conselho, Guardiã Maria da Penha, abrigo regional), atendimentos 2026, gasto 2021 a 2026, violência registrada 2024 a 2026, pedidos de LAI |
| [10-saude-mental](10-saude-mental/) | Suicídio 2010 a 2026 (taxa cerca de 2,5 vezes a do estado), perfil, gasto com o CAPS I e com prevenção 2023 a 2025 |
| [11-projetos](11-projetos/) | **Projetos de ação do PSOL Taquarituba.** Projeto 1: [Representantes locais](11-projetos/representantes-locais/), lista dos 25 bairros e zonas, mapa de lideranças, foco em Aleixos, Vila Santa Rita e Parque São Roque, reunião de 08/01/2027 |

Cada pasta tem um `README.md` com o resumo e uma subpasta `dados/` com os CSVs.

## Retrato em números

| Tema | Indicador | Valor | Ano |
|---|---|---|---|
| População | Censo / estimativa IBGE | 24.350 / 24.932 | 2022 / 2025 |
| População | Crescimento anual | +0,74% a.a. (cerca de 0,3% sem o presídio, inferência) | 2010 a 2022 |
| Natalidade | Nascidos vivos / taxa bruta | 275 / 11,3 por mil | 2022 |
| Mortalidade | Óbitos / taxa bruta | 242 / 9,9 por mil | 2022 |
| Mortalidade infantil | Média | 9,7 por mil (SP 10,8) | 2020 a 2024 |
| Idade | Mediana / índice de envelhecimento | 36 anos / 93,6 (era 53 em 2010) | 2022 |
| IDHM | Geral | 0,701 (SP 0,783) | 2010 |
| PIB | Total / per capita | R$ 1,279 bi / R$ 52.530 | 2023 |
| PIB | Crescimento real | +136% (SP +24%) | 2010 a 2023 |
| Renda | Rendimento domiciliar per capita médio / mediano | R$ 1.515 / R$ 1.102 | 2022 |
| Renda | Evolução real | cerca de +18% (SP -6%), estimativa | 2010 a 2022 |
| Classe social | Predominante | D, seguida de C (estimativa por faixas de salário mínimo) | 2022 |
| Emprego formal | Assalariados / salário médio | 5.040 / cerca de 2 SM | 2024 |
| Orçamento | LOA | R$ 192,45 mi | 2026 |
| Receita | Dependência de transferências | 80,6% da receita corrente | 2025 |
| Educação | IDEB rede pública, anos iniciais / finais / médio | 7,0 / 5,4 / 4,9 (SP 6,5 / 5,2 / 4,3) | 2025 |
| Educação | Matrículas / abandono no ensino médio público | 5.630 / 5,2% (SP 3,5%) | 2025 |
| Gasto | Educação / saúde | 30,1% / 26,1% da despesa | 2025 |
| Pessoal | Despesa / receita corrente líquida | 38,98% (limite 54%) | ago/2026 |
| Contratações | Contratos no PNCP / alertas de inconsistência | R$ 50,4 mi / 124 | 2024 a 2026 |
| Emendas federais | Pagas | R$ 11,2 mi (R$ 5,7 mi em 2025 e 2026) | 2016 a 2026 |
| Eleitorado | Eleitores | 18.117 | out/2026 |

## Gráficos

Gerados por [`scripts/graficos.py`](scripts/graficos.py) a partir dos CSVs (`pip install matplotlib pandas && python scripts/graficos.py`).

### Demografia
![População](graficos/01-populacao.svg)
![Pirâmide etária](graficos/02-piramide-etaria.svg)
![Nascimentos e óbitos](graficos/03-nascimentos-obitos.svg)
![Causas de óbito](graficos/04-causas-obito.svg)

### Economia e renda
![PIB real](graficos/05-pib-real.svg)
![PIB per capita na região](graficos/06-pib-per-capita-vizinhos.svg)
![Setores](graficos/07-setores-economia.svg)
![Classes sociais](graficos/08-classes-sociais.svg)

### Bairros
![Mapa de renda](graficos/20-mapa-renda-setores.svg)
![Renda por bairro](graficos/09-renda-por-bairro.svg)

### Política
![Presidente](graficos/10-presidente.svg)
![Câmara por partido](graficos/11-camara-partidos.svg)
![Voto x renda](graficos/16-voto-x-renda-dispersao.svg)
![Voto por faixa de renda](graficos/17-voto-por-faixa-renda.svg)

Método e limitações do voto por renda (estimativa ecológica, 8 locais de votação) em [04-politica/voto-por-renda.md](04-politica/voto-por-renda.md).

### Finanças públicas
![Receitas](graficos/12-receitas-dependencia.svg)
![Despesas por função](graficos/13-despesas-funcao-2025.svg)
![Pessoal e LRF](graficos/14-pessoal-lrf.svg)
![Emendas federais](graficos/15-emendas-federais.svg)
![Gasto real por área](graficos/18-gasto-real-por-area.svg)
![Investimentos reais](graficos/19-investimentos-real.svg)

![Urbanismo por natureza](graficos/21-urbanismo-composicao.svg)
![Cultura por natureza](graficos/22-cultura-composicao.svg)
![Shows sem licitação](graficos/23-shows-facita.svg)

Análise completa do gasto acima da inflação em [05-financas-publicas/gasto-real-por-area.md](05-financas-publicas/gasto-real-por-area.md) e do que fez cultura e urbanismo saltarem em [05-financas-publicas/cultura-e-urbanismo-o-que-mudou.md](05-financas-publicas/cultura-e-urbanismo-o-que-mudou.md).

### Mulheres
![Violência doméstica e quem leva a vítima](graficos/26-violencia-domestica-quem-leva.svg)
![Taxa regional](graficos/27-violencia-domestica-regiao.svg)

### Estratégia
![Saída de jovens](graficos/24-saida-de-jovens.svg)
![Câmara 2024 e quociente](graficos/25-camara-2024-quociente.svg)

## Principais conclusões

1. **População cresce devagar e envelhece.** O crescimento recente é inflado pela Penitenciária (cerca de 1.200 presos). Sem ela, a migração líquida é negativa. Os nascimentos caíram de 384 (2000) para 275 (2022), e em 2021 houve mais mortes que nascimentos.
2. **A economia cresceu muito acima do estado**, puxada por serviços e pelo agro (soja, milho, trigo, leite e pecuária de corte). O PIB per capita é o maior da vizinhança. A renda das famílias, porém, segue baixa: a mediana fica abaixo de um salário mínimo por pessoa, o salário formal médio está parado em cerca de 2 SM há 20 anos e a informalidade é de cerca de 35%. Parte do PIB (exportação de café por empresa sediada ali) não vira renda local.
3. **A desigualdade caiu** (Gini 0,58 em 1991 para 0,48 em 2010; pobreza de 36,6% para 7,7%). Na cidade, os bairros de maior renda formam o vetor leste da Av. Mario Covas. A Vila Santa Rita e a Vila Ouro Branco são os mais pobres. A diferença de infraestrutura entre bairros está na drenagem, não em água, esgoto ou asfalto.
4. **Na política local, o PSDB governou de 2001 a 2020; desde 2021 governa o PP de Éder Miano** (eleito em 2020), reeleito em 2024 com 58%, com maioria apertada na Câmara (6 a 5) e controle da Mesa. A Câmara cassou o prefeito em 2022 e a cassação foi anulada. As contas de 2020 a 2024 foram aprovadas.
5. **O eleitorado é de centro-direita a direita.** Foi tucano até 2014 e é bolsonarista desde 2018 (Flávio Bolsonaro com 58,6% e Tarcísio com 67,2% no 1º turno de 2026). O PSDB praticamente sumiu, e o PT tem um piso de cerca de um terço nas eleições nacionais.
6. **As contas estão dentro dos limites legais, mas são dependentes, com pouco investimento e déficits recentes cobertos por caixa.** O TCE registrou déficit orçamentário em 2022, 2023 e 2024 (cerca de 5% ao ano), coberto por caixa de anos anteriores; em 2025 o resultado foi positivo por causa do empréstimo, e sem ele haveria déficit de cerca de R$ 3,1 mi. De cada 5 reais da receita corrente, 4 vêm de transferências (FPM, ICMS, FUNDEB, SUS). Educação e saúde ficam acima dos mínimos (exceção: ensino em 2019, que levou a parecer desfavorável do TCE). O pessoal está folgado em relação ao limite da LRF. O maior risco fiscal é o passivo atuarial da previdência própria (cerca de R$ 151 mi). A dívida subiu com o FINISA (R$ 25 mi contratados, R$ 18 mi recebidos em 2025). O IEG-M caiu de B para C+, com planejamento em C há dez anos, e o TCE apontou em 2024 que 8 de 10 escolas e 7 de 11 unidades de saúde estavam sem AVCB.
7. **Futuro:** o PPA 2026-2029 prioriza usina fotovoltaica, recapeamento, estádio, ESF e CAPS. O novo parque industrial prometido não tem dotação, a duplicação da SP-255 não tem data e o Plano Diretor é de 2006. As oportunidades estão no agro de maior valor, no turismo da represa e na habitação. Veja a [análise SWOT e propostas](06-futuro/analise-swot-e-propostas.md).

## Limitações

- Não existem dados oficiais por bairro para Taquarituba: o recorte foi reconstruído cruzando setores censitários do IBGE, CEPs e OpenStreetMap ([método](03-bairros/README.md)).
- Ainda não foram publicados: PIB municipal 2024, Gini municipal 2022, IDHM pós-2010 e índices do TCE de 2025.
- Classe social é estimativa por renda, não pelo Critério Brasil.
- Emendas estaduais estão incompletas (painéis do Governo SP em Power BI).
