# Gastos por mandato: Bola (2017 a 2020) x Éder, 1º mandato (2021 a 2024) x Éder, 2º mandato (2025)

**Média anual de cada mandato, em R$ milhões de 2025** (corrigidos pelo IPCA médio anual, IBGE SIDRA 1737). Do 2º mandato de Éder só existe um ano fechado, 2025. Em 2026 há dados apenas de janeiro a agosto, que não entram nas médias. Cálculo em [`scripts/comparacao_mandatos.py`](../scripts/comparacao_mandatos.py). Saída em [`dados/comparacao_mandatos_2017_2025.csv`](dados/comparacao_mandatos_2017_2025.csv).

Fontes: Siconfi/DCA, Anexos I-C (receita), I-D (natureza da despesa) e I-E (função), com despesa empenhada. Pessoal e dívida vêm do Siconfi/RGF. Os índices e pareceres são do TCE-SP. Os dados de base estão em [`dados/`](dados/).

Marcação: **[Fato]** dado oficial; **[Cálculo]** conta própria; **[Análise]** interpretação.

## 1. Quanto entrou e quanto saiu

| Indicador | Bola 2017-20 | Éder 1 2021-24 | Éder 2 2025 | Éder 1 x Bola | 2025 x Bola |
|---|---:|---:|---:|---:|---:|
| Despesa total (com intraorçamentárias) | 109,7 | 154,3 | 181,1 | +41% | +65% |
| Despesa por habitante (R$ de 2025) | 4.725 | 6.341 | 7.263 | +34% | +54% |
| Receita total bruta | 121,7 | 159,4 | 204,0 | +31% | +68% |
| … dos quais: FPM (União) | 24,2 | 35,2 | 45,4 | +46% | +88% |
| … ICMS (Estado) | 26,3 | 34,5 | 40,3 | +31% | +53% |
| … FUNDEB recebido | 17,0 | 19,1 | 21,0 | +12% | +24% |
| … impostos e taxas próprios (IPTU, ISS, ITBI, taxas) | 15,1 | 19,4 | 23,0 | +29% | +52% |
| … empréstimos | 0 | 0 | 18,0 (FINISA) | — | — |

- **[Cálculo]** Sem o empréstimo de R$ 18 mi, a receita de 2025 fica em R$ 186 mi, 53% acima da média do governo Bola.
- **[Análise]** A maior parte do aumento veio de transferências: FPM e ICMS somam R$ 35 mi a mais por ano em 2025 do que na época do Bola. As receitas próprias também subiram, mas pesam menos. O governo Éder teve muito mais dinheiro para gastar. Isso explica boa parte da diferença de gasto, que não é só mérito ou culpa de quem governa. Ver [receitas.md](receitas.md).

## 2. Em que o dinheiro foi gasto (natureza da despesa)

| Natureza | Bola | Éder 1 | Éder 2 (2025) | Éder 1 x Bola | 2025 x Bola |
|---|---:|---:|---:|---:|---:|
| Pessoal e encargos | 56,6 (52% do total) | 64,7 (42%) | 77,6 (43%) | +14% | +37% |
| Outras despesas correntes (material, serviços, terceirizados, repasses) | 45,1 (41%) | 78,6 (51%) | 95,0 (52%) | +75% | +111% |
| … dos quais: repasses a entidades sem fins lucrativos | 15,0 | 24,8 | 24,6 | +65% | +63% |
| Investimentos (obras e equipamentos) | 7,7 | 10,5 | 8,0 | +36% | +4% |

- **[Fato]** A folha subiu bem menos que o resto. O que cresceu foi o custeio, que mais que dobrou em termos reais e passou a ser a maior parte da despesa.
- **[Análise]** É a marca do governo Éder: mais serviço contratado do que servidor contratado. Entram aí a merenda terceirizada (Star Nutri), a limpeza, o transporte da Tarifa Zero, os shows e os repasses a entidades. O efeito é contraditório. Os índices de pessoal ficam baixos e seguros, mas o gasto passa a depender de contratos, e é nos contratos que o repositório encontrou mais problemas de transparência (emergenciais, adesões a atas de outros órgãos, resultados ausentes no PNCP). Ver [contratacoes-pncp-2024-2026.md](contratacoes-pncp-2024-2026.md) e [merenda-fornecedores.md](merenda-fornecedores.md).
- **[Fato]** O investimento médio é parecido nos três períodos: entre R$ 8 e 10 mi por ano, de 4% a 10% da despesa. No 1º mandato de Éder houve picos em 2022 e 2023 (R$ 15 mi e R$ 14 mi) e um vale em 2024 (R$ 5 mi). O empréstimo FINISA de 2025 ainda não virou obra empenhada; deve aparecer em 2026.

## 3. Por área (função)

| Área | Bola | Éder 1 | Éder 2 (2025) | Éder 1 x Bola | 2025 x Bola |
|---|---:|---:|---:|---:|---:|
| Educação | 28,8 | 43,0 | 51,1 | +49% | +77% |
| Saúde | 28,6 | 39,7 | 44,3 | +39% | +55% |
| Administração | 14,5 | 12,5 | 17,6 | -14% | +22% |
| Previdência (RPPS) | 9,9 | 12,9 | 16,1 | +31% | +62% |
| Urbanismo | 8,7 | 15,9 | 15,1 | +83% | +74% |
| Assistência social | 6,7 | 8,9 | 10,3 | +32% | +54% |
| Cultura | 0,9 | 1,6 | 3,0 | +68% | +217% |
| Segurança pública | 0 | 0,8 | 2,6 | nova | nova |
| Câmara Municipal | 2,4 | 2,0 | 2,6 | -16% | +11% |
| Agricultura | 0,8 | 1,0 | 0,7 | +33% | -4% |

- **[Análise]** A educação teve o maior ganho absoluto, R$ 22 mi a mais por ano em 2025 do que com o Bola. Boa parte vem do novo FUNDEB (Lei 14.113/2020), que vale desde 2021 e exige 70% para os profissionais da educação. Ou seja, não foi só escolha do prefeito.
- **[Fato]** Cerca de R$ 3 mi do salto do urbanismo em 2022 são reclassificação contábil: folha e combustível da frota de obras saíram da Administração. O resto é real (máquinas, garagem, pavimentação). Ver [cultura-e-urbanismo-o-que-mudou.md](cultura-e-urbanismo-o-que-mudou.md).
- **[Fato] O que é a "cultura" em cada período** (TCE-SP, empenhos; ver [cultura-e-urbanismo-o-que-mudou.md](cultura-e-urbanismo-o-que-mudou.md)):
  - **Bola, 2019 e 2020:** só a folha da coordenadoria e o custeio dos prédios.
  - **Éder, 2022 e 2023:** shows contratados sem licitação depois da pandemia e locação de palco e som.
  - **Éder, 2024:** editais de fomento (Lei Paulo Gustavo e PNAB), reforma de fachada e aluguel de imóvel.
  - **Éder, 2025:** de R$ 3,03 mi, R$ 1,93 mi foram "festividades". Desse valor, cerca de R$ 1,8 mi são shows contratados sem licitação, quase todos para a FACITA. O restante do ano foi folha (R$ 0,49 mi), outros custeios (R$ 0,48 mi) e energia (R$ 0,11 mi).
  - **[Análise]** O salto de 2025 é a FACITA, mas a função não é só a festa. Por outro lado, a FACITA custou mais do que aparece na Cultura: a organizadora (Estrela Som, R$ 835,6 mil no PNCP) não aparece nesses empenhos.
- **[Fato]** Áreas que só existem com Éder: segurança (Guarda, depois Polícia Municipal) e transporte (Tarifa Zero, R$ 1,3 a 1,4 mi por ano desde 2023).
- **[Fato]** Em 2025 a Administração voltou a subir (+41% sobre a média do 1º mandato), e a Câmara também (+31%).
- **[Análise]** A agricultura ficou praticamente parada nos três períodos, abaixo de R$ 1 mi por ano, num município cuja economia é agropecuária. Nisso Bola e Éder não diferem.

## 4. Contas, limites e dívida

| Indicador | Bola 2017-20 | Éder 1 2021-24 | Éder 2025 |
|---|---|---|---|
| Parecer do TCE-SP | 3 favoráveis e **1 desfavorável (2019)**. A Câmara aprovou as contas de 2019 mesmo assim | 4 favoráveis | ainda não julgado |
| Ensino (mínimo 25%) | 26,2 / 25,7 / **24,8** / 28,7% | 27,7 / 28,4 / 31,5 / 28,7% | — |
| Saúde (mínimo 15%) | 32,6 / 32,7 / 32,3 / 30,3% | 28,2 / 32,6 / 29,1 / **23,8%** | — |
| Pessoal / receita corrente líquida (máximo 54%), média pelo TCE | 44,2% | 37,6% | 37,6% (RGF) |
| Resultado orçamentário (TCE) | superávit nos 4 anos (2,2% a 4,3%) | superávit em 2021; **déficit de 5,1% a 5,7% em 2022, 2023 e 2024**, coberto por sobras de anos anteriores | superávit de R$ 14,9 mi, mas só por causa do empréstimo de R$ 18 mi |
| Dívida consolidada (fim do período) | R$ 4,3 mi (2020) | R$ 4,8 mi (2024) | **R$ 29,5 mi** (FINISA de R$ 25 mi e parcelamento previdenciário) |

- **[Fato]** O governo Bola foi mais apertado, mas fechou todos os anos no azul. Mesmo assim, em 2019 deixou o ensino abaixo do mínimo constitucional, o único parecer desfavorável do TCE na série de 2009 a 2024.
- **[Fato]** O 1º mandato de Éder gastou mais do que arrecadou em três dos quatro anos, cobrindo a diferença com o superávit financeiro de exercícios anteriores. **[Análise]** Parte desse caixa foi acumulada nos superávits do governo Bola e no de 2021. Em 2025 trocou o déficit por dívida: o FINISA multiplicou a dívida consolidada por seis.
- **[Fato]** O passivo atuarial do RPPS é de R$ 151 mi (RGF, 2º quadrimestre de 2026). Ele cresce nos dois governos e não depende de quem governa. Ver [contas-e-tce.md](contas-e-tce.md).

## 5. Leitura

1. **[Análise] Éder gastou muito mais porque recebeu muito mais.** A despesa real por habitante subiu 54% de Bola para 2025, quase no mesmo ritmo da receita sem o empréstimo (+53%). A diferença entre os governos está mais em como gastaram do que em quanto.
2. **[Análise] Bola: folha pesada, caixa no azul, pouca obra.** Pessoal chegou a 52% da despesa, o investimento ficou baixo (vale de R$ 2,1 mi em 2017) e houve tropeço no ensino em 2019.
3. **[Análise] Éder: mais serviço contratado, áreas novas, déficit e depois dívida.** O custeio dobrou, e entraram cultura, segurança, transporte e urbanismo. A folha ficou proporcionalmente menor. O preço foi déficit de 2022 a 2024 e a dívida do FINISA em 2025. A saúde caiu para 23,8% em 2024, o menor nível desde 2009, ainda que acima do mínimo de 15%.
4. **[Análise] Para comparar o 2º mandato, um ano é pouco.** 2025 já mostra um padrão (Administração, Cultura e dívida em alta), mas a comparação justa vai depender de 2026 a 2028.

**Limites:** os valores são empenhados, não pagos. As médias escondem picos de anos isolados. A população salta em 2022 por causa do Censo, o que reduz um pouco o gasto por habitante a partir daí. A receita própria de 2017 tem plano de contas diferente e não é 100% comparável.
