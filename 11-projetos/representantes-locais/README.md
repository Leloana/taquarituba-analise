# Projeto Representantes locais

Projeto nº 1 do PSOL Taquarituba. Aberto em 16/12/2026.

**Objetivo:** reconhecer todos os bairros de Taquarituba e quem são as lideranças de cada um, para se conectar com elas, entender as demandas de cada bairro e a visão política de quem representa os moradores. Começa por três bairros: **Aleixos, Vila Santa Rita de Cássia e Parque São Roque**.

**Próximo marco: sexta-feira, 08/01/2027.** Pauta principal da reunião: marcar as datas dos encontros com as lideranças e com a população desses três bairros, e organizar a análise de demandas, problemas e soluções.

> **Aviso sobre dados pessoais (o repositório é público).** Aqui só entram pessoas com papel público (dirigente de associação, liderança citada em notícia ou site oficial, ocupante de cargo) e só contatos institucionais publicados, sempre com a fonte. Telefone ou WhatsApp pessoal, endereço de casa e a "visão política" de cada liderança ficam **fora do GitHub**: preencham numa cópia privada da planilha (por exemplo `dados/bairros_representantes_preenchido.csv`, que o `.gitignore` já ignora, ou uma planilha compartilhada só com o núcleo). Peça sempre autorização da pessoa antes de anotar contato pessoal.

---

## 1. Lista de bairros

A cidade não tem bairros oficiais no IBGE. O repositório já tinha uma divisão reconstruída a partir dos 76 setores censitários de 2022 e dos 33 bairros da base de CEP dos Correios (método em [../../03-bairros/README.md](../../03-bairros/README.md), ficha completa em [../../03-bairros/bairros.md](../../03-bairros/bairros.md)). Este projeto reaproveita essa lista: são **25 zonas com moradores** (20 urbanas ou núcleos, 5 rurais), que juntam os 33 bairros dos Correios.

A planilha de trabalho é [dados/bairros_representantes.csv](dados/bairros_representantes.csv): uma linha por zona, com população e renda de 2022, prioridade (1 = foco inicial), entidades públicas já encontradas com fonte e colunas **em branco** para preencher em campo (liderança, papel público, contato institucional, fonte, demandas ouvidas, datas, status, responsável do partido).

| # | Zona | Pop. 2022 | Renda média do responsável | Entidade já encontrada |
|---|---|---|---|---|
| 1 | Centro (com Jardim Bela Vista e Altos da Cidade) | 6.456 | R$ 2.715 | |
| 2 | Vila Ouro Branco | 1.012 | R$ 1.487 | |
| 3 | Loteamento Dona Carmélia | 820 | R$ 3.194 | |
| **4** | **Parque São Roque** | **1.843** | **R$ 1.693** | **AMAB Parque São Roque** |
| 5 | Jardim dos Ipês / Residencial Jurema | 489 | R$ 2.046 | |
| 6 | Pedro Mário de Barros | 1.243 | R$ 1.976 | |
| 7 | Jardim Santa Virgínia | 1.105 | R$ 2.392 | |
| **8** | **Vila Santa Rita de Cássia / Moacir Rodrigues de Almeida (CDHU)** | **1.297 (cerca de 2.000 com o CDHU de 2026)** | **R$ 1.407** | |
| 9 | Residencial Carolina, Alvorada e Morada do Sol | 325 | R$ 5.614 | Assoc. dos Proprietários de Lotes do Jd. Morada do Sol |
| 10 | Residencial Zico Marcolino | 170 | R$ 5.835 | |
| 11 | Residencial Novo Centro, Colina Verde e Jd. Novo Centro I | 963 | R$ 3.875 | |
| 12 | Conj. Hab. Dona Amélia Firmo de Melo | 838 | R$ 1.708 | Assoc. de Moradores (só em agregador) |
| 13 | Nova Vila Mendes / Jardim São Pedro | 343 | R$ 3.191 | |
| 14 | Vila Mendes / Conj. Hab. Carlos Eduardo Rodrigues | 460 | R$ 2.124 | Assoc. de moradores citada na Lei 1.694/2013 |
| 15 | Vila do Trabalhador | 586 | R$ 1.904 | |
| 16 | Vila São Vicente | 1.310 | R$ 1.657 | |
| 17 | Pasquale Sangiacomo | 309 | R$ 2.319 | |
| 18 | Distrito Industrial e entorno | 342 | R$ 2.198 | |
| **19** | **Bairro dos Aleixos (com Conj. Sangiacomo)** | **1.031** | **R$ 2.013** | |
| 20 | Porto Taquari | 176 | R$ 2.676 | Assoc. de Moradores (só em agregador) |
| 21 | Bairro do Barreiro (rural norte) | 346 | R$ 2.137 | |
| 22 | Rural sul / Bairro do Muniz | 312 | R$ 1.874 | APRUBAM (produtores rurais) |
| 23 | Rural leste (Chácara Lajeado) | 338 | R$ 3.085 | |
| 24 | Rural norte e nordeste | 913 | R$ 2.130 | |
| 25 | Rural sudeste | 173 | R$ 3.617 | |

Fonte da população e da renda: Censo 2022, agregados por setor ([IBGE](https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/)), somados por zona em [../../03-bairros/dados/bairros_agregado_censo2022.csv](../../03-bairros/dados/bairros_agregado_censo2022.csv). A unidade prisional (1.150 presos) ficou fora da lista.

---

## 2. Os três bairros de foco

Por que esses três **[análise]**: estão no "anel popular" de renda baixa, juntos somam cerca de 4.200 moradores em 2022 (perto de 4.900 com o CDHU de 2026), têm drenagem entre as piores da cidade (exceto o São Roque) e estão entre os bairros com mais pedidos na Câmara. Na eleição presidencial de 2022, Vila Santa Rita e Aleixos foram os únicos locais de votação onde Lula venceu com folga, e no municipal de 2024 deram maioria a Éder Miano (PP) ([../../04-politica/voto-por-renda.md](../../04-politica/voto-por-renda.md)).

### 2.1 Bairro dos Aleixos

- **Onde:** núcleo urbano isolado, cerca de 8 km a noroeste da sede, pela Rodovia Alfredo de Oliveira Carvalho. Inclui o Conj. Hab. Dona Maria Antonia Ferme Sangiacomo.
- **Números [IBGE 2022]:** 1.031 moradores, renda média do responsável R$ 2.013 (núcleo urbano R$ 1.650 a R$ 1.860), alfabetização 87,7% a 89,7%, **bueiro em só 10,3%** dos domicílios.
- **Demandas já registradas na Câmara (45 proposições, 2020 a 2026):** rondas da PM e GCM, torre de celular, farmácia municipal, recape, casas populares, Tarifa Zero. Leis autorizativas de 2024 preveem farmácia, ambulância e base da GCM no bairro (Leis 1.958 a 1.960). Doação de área para Minha Casa Minha Vida na R. José Maria Tomasi (Lei 1.999/2025). Detalhes e links em [../../03-bairros/bairros.md](../../03-bairros/bairros.md#19-bairro-dos-aleixos).
- **Pontos de encontro possíveis:** ESF Bairro dos Aleixos (R. Joaquim Rodrigues Primo), EE Prof. José Aparecido Castelucci e EM Profa. Célia de Castilhos Ferreira (R. José Maria Tomazi), Praça Vereador Adelino Dognani.
- **Voto:** local EM Célia de Castilhos, 534 votantes no 2º turno de 2022. Lula 57,1% em 2022, Lula 44,4% no 1º turno de 2026, Éder 54,2% em 2024 (o menor dele entre os locais de renda baixa).
- **Entidades e lideranças públicas encontradas:** **nenhuma associação de moradores** registrada em lei municipal ou nos agregadores consultados. A busca por "Aleixo" na legislação da Prefeitura só traz atos de servidores, ponto de táxi e equipamentos ([Prefeitura, legislação](https://www.taquarituba.sp.gov.br/legislacao/index/categoria/page/1/busca?descricao=Aleixo)). Lideranças a identificar em campo: igreja ou capela, direção das escolas e APM da EM Célia de Castilhos (a APM consta em [Solutudo](https://www.solutudo.com.br/sp/taquarituba/social)), equipe da ESF, comerciantes da praça.

### 2.2 Vila Santa Rita de Cássia e Loteamento Moacir Rodrigues de Almeida

- **Onde:** extremo sudeste da sede. Recebeu o CDHU "Taquarituba H", 253 casas entregues em 21/01/2026.
- **Números [IBGE 2022]:** 1.297 moradores (cerca de 2.000 com o CDHU, inferência), **a menor renda da cidade** (R$ 1.407 de média, mediana de 1 salário mínimo), alfabetização 88,8%, 25% de crianças até 14 anos, **bueiro em 14,9%**.
- **Demandas já registradas na Câmara (39 proposições):** estrada Santa Rita x Pedro Barros, iluminação, bueiros, USF no anexo do Parque Linear, lixo e lotes sujos, regularização fundiária com o Itesp, Tarifa Zero para o novo conjunto. Detalhes em [../../03-bairros/bairros.md](../../03-bairros/bairros.md#8-vila-santa-rita-de-cássia-e-loteamento-moacir-rodrigues-de-almeida).
- **Pontos de encontro possíveis:** EMEI Profa. Maria de Lourdes M. Rolim dos Santos (R. Ângelo de Oliveira, 534, também local de votação), EE Dr. José Pires de Carvalho (R. Pedro Sia, 190), EMEI Profa. Jacyra Lopes Rodrigues. Não há ESF própria no CNES.
- **Voto:** 1.564 votantes no 2º turno de 2022. Lula 57,8% em 2022 e 43,7% no 1º turno de 2026; Éder 66,4% em 2024, o maior entre os locais.
- **Entidades e lideranças públicas encontradas:** **nenhuma associação de moradores** encontrada. Há APMs das três escolas ([Solutudo](https://www.solutudo.com.br/sp/taquarituba/social)). **[Análise]** o conjunto CDHU é novo (moradores sorteados entre 4.096 inscritos em 2025): é provável que ainda não exista organização própria, o que é uma oportunidade de ajudar a formar uma associação.

### 2.3 Parque São Roque

- **Onde:** extremo sul da mancha urbana, perto do Recinto de Exposições.
- **Números [IBGE 2022]:** 1.843 moradores, um dos maiores bairros; renda média R$ 1.693, mediana de 1 salário mínimo na maioria dos setores; a melhor drenagem da cidade (84,5%).
- **Demandas já registradas na Câmara (53 proposições, o segundo bairro mais citado):** recape, bueiro na R. Etelvina Vaz, limpeza do córrego Lajeado, iluminação, lombadas e pontos de ônibus. Creche no bairro está no plano de governo do prefeito ([../../06-futuro/README.md](../../06-futuro/README.md)). Detalhes em [../../03-bairros/bairros.md](../../03-bairros/bairros.md#4-parque-são-roque).
- **Pontos de encontro possíveis:** ESF Parque São Roque (R. José Boaventura Leitão, 34), EMEI Parque São Roque, CRAS Parque São Roque, Recinto Chico Mineiro.
- **Voto:** não há local de votação no bairro **[inferência]**: os moradores devem votar na EMEI Maria de Lourdes (Santa Rita) ou nos locais do centro.
- **Entidade com papel público encontrada: AMAB, Associação de Moradores e Amigos de Bairro do Parque São Roque.**
  - CNPJ 03.303.360/0001-50, aberta em 01/09/1998, situação ativa, sede na R. Arthur Vaz, 280 ([Solutudo, dados da Receita](https://www.solutudo.com.br/associacao-de-moradores-e-amigos-de-bairro-do-parque-sao-roque-514029)).
  - Declarada de utilidade pública pela **Lei 1.644, de 31/08/2011** ([Prefeitura](https://www.taquarituba.sp.gov.br/legislacao/detalhe/1761/declara-de-utilidade-publica-a-amab-associacao-de-moradores-e-amigos-de-bairro-do-parque-sao-roque-de-taquarituba-e-da-outras-providencias/)).
  - Convênio com a Prefeitura pela **Lei 1.694, de 12/09/2013**, junto com uma associação do Conj. Hab. Carlos Eduardo Rodrigues ([Prefeitura](https://www.taquarituba.sp.gov.br/legislacao/detalhe/1652/dispoe-sobre-celebracao-de-convenios-e-da-outras-providencias-associacao-de-moradores-bairros-parque-sao-roque-e-conjunto-habitacional-carlos-eduardo-rodrigues/)).
  - **Diretoria atual: não encontrada em fonte pública.** O telefone e o e-mail do cadastro na Receita parecem ser de um escritório de contabilidade, não da diretoria, por isso não foram registrados como contato. Caminho: ir à sede, perguntar na ESF ou no CRAS, ou consultar o quadro de sócios e administradores no comprovante de CNPJ da Receita Federal.
  - Não se sabe se a associação ainda está em atividade: o último ato encontrado é de 2013.

### 2.4 Vereadores que mais levam pedidos desses bairros

São pessoas com mandato público, úteis para entender quem já "atende" cada bairro. Contagem de indicações e requerimentos que citam o bairro na ementa, 2020 a 2026, a partir de [../../03-bairros/dados/camara_proposicoes_2020_2026.csv](../../03-bairros/dados/camara_proposicoes_2020_2026.csv) (cálculo próprio; contando só autoria individual ou em dupla):

| Bairro | Mais citados como autores |
|---|---|
| Aleixos | Bruno BBC (Bruno Vieira de Oliveira, PP), 13; Dr. Ricardo Almeida (PSD), Virgílio Leiloeiro (PSDB) |
| Vila Santa Rita | Mauricio Pascucci (PSD), Bruno BBC (PP), José Antunes Fogaça, 4 cada; Dr. Cleber Machado (União), 3 |
| Parque São Roque | Bruno BBC (PP), 15; Dr. Cleber Machado (União) e José Antunes Fogaça, 5 cada |

Partido de 2024 segundo o [TSE](https://resultados.tse.jus.br/oficial/ele2024/619/dados/sp/sp71773-c0013-e000619-u.json). José Antunes Fogaça não está entre os eleitos de 2024 (pedidos do mandato anterior). **[Análise]** Bruno BBC, da base do prefeito, é a presença mais forte da Câmara em dois dos três bairros.

---

## 3. Como identificar as lideranças

Ordem sugerida para cada bairro:

1. **Entidades formais:** associação de moradores (diretoria registrada), APM das escolas, conselhos locais de saúde, clubes e times de várzea, cooperativas e associações rurais.
2. **Igrejas:** pároco ou coordenador da comunidade católica, pastores das igrejas evangélicas do bairro.
3. **Serviços públicos no bairro:** equipe da ESF (agentes comunitários de saúde conhecem cada rua), CRAS, direção das escolas. São interlocutores institucionais, não lideranças políticas, e não devem ser expostos.
4. **Lideranças informais:** quem organiza abaixo-assinado, festa, mutirão, grupo de WhatsApp do bairro; comerciantes antigos.
5. **Ex-candidatos a vereador do bairro** (lista em [../../04-politica/dados/vereadores_candidatos_1996_2024.csv](../../04-politica/dados/vereadores_candidatos_1996_2024.csv)).

Para cada liderança, anotar na cópia privada da planilha: nome, papel, como chegou até ela, contato que ela autorizou, demandas que ela aponta, leitura política (com quem tem relação, como vê a Prefeitura e a Câmara, abertura para o partido).

---

## 4. Cronograma

| Data | O quê |
|---|---|
| 16/12/2026 | Projeto aberto, lista de bairros e levantamento inicial feitos (este documento) |
| até 07/01/2027 | Primeira ronda de identificação nos três bairros: visitar a sede da AMAB no São Roque, conversar com ESF, escolas e igrejas no Aleixos e na Santa Rita; preencher a planilha privada |
| **08/01/2027 (sexta)** | **Reunião principal:** marcar as datas dos encontros com as lideranças e com a população de cada bairro, definir local, horário, responsável e divulgação |
| a definir na reunião | Encontro com lideranças: Aleixos |
| a definir na reunião | Encontro com lideranças: Vila Santa Rita / CDHU |
| a definir na reunião | Encontro com lideranças: Parque São Roque |
| a definir na reunião | Assembleias ou rodas de conversa abertas com os moradores dos três bairros |
| depois dos encontros | Análise: demandas, problemas e soluções por bairro; devolutiva aos moradores; escolha dos próximos bairros |

## 5. Roteiro dos encontros

Perguntas para lideranças e moradores (adaptar ao público):

1. Quais são os três maiores problemas do bairro hoje?
2. O que melhorou e o que piorou nos últimos anos?
3. Quem a população procura quando tem um problema (vereador, Prefeitura, igreja, associação)?
4. Já pediram alguma coisa à Prefeitura ou à Câmara? Foi atendido?
5. Qual seria a solução para cada problema? Quem deveria fazer?
6. Como a liderança vê a gestão atual e a Câmara? O que espera de um partido de oposição?
7. Pode participar de um próximo encontro? Indica outras pessoas?

Para levar aos encontros: o resumo de dados do bairro (seção 2), a lista de pedidos já feitos na Câmara (para mostrar o que se repete e não foi resolvido) e um formulário simples de cadastro com consentimento.

## 6. Análise de demandas, problemas e soluções

Depois de cada encontro, registrar em uma tabela por bairro: **demanda**, **quantas vezes apareceu**, **já está na Câmara?** (cruzar com o CSV de proposições), **órgão responsável** (Prefeitura, Estado, Sabesp, CDHU, outro), **solução proposta**, **custo ou caminho** (indicação, pedido de informação via e-SIC, emenda, mobilização). Isso alimenta o programa e as pautas de fiscalização da pasta [08-estrategia](../../08-estrategia/).

## 7. O que não foi encontrado e próximos passos

- Diretoria atual da AMAB Parque São Roque: não publicada online.
- Associações de moradores no Aleixos e na Vila Santa Rita: nenhuma encontrada em lei municipal nem nos agregadores consultados. Pode existir sem registro online.
- A lista de leis de utilidade pública e convênios da Prefeitura pode ter outras associações de bairro; a busca foi feita só pelos termos "associação" e "Aleixo" ([Prefeitura, legislação](https://www.taquarituba.sp.gov.br/legislacao)).
- Vale um pedido via e-SIC à Prefeitura pedindo a lista de entidades de bairro cadastradas, com convênio ou com utilidade pública.

Pesquisa feita com apoio de IA (Claude) em 16/12/2026. O projeto foi pedido como "Projeto Representas llocais"; o nome confirmado é **Projeto Representantes locais**.
