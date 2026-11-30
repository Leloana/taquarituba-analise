"""Compara os gastos e as contas da Prefeitura por mandato: Bola (2017-2020), Éder 1 (2021-2024), Éder 2 (2025).

Valores em R$ de 2025 (IPCA médio anual, IBGE SIDRA 1737), média anual de cada mandato.
Entradas: dados do Siconfi já no repositório (DCA, RGF) e pareceres do TCE-SP.
Saída: 05-financas-publicas/dados/comparacao_mandatos_2017_2025.csv
"""
from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
D = RAIZ / "05-financas-publicas/dados"
IPCA = {2017: 4848.31, 2018: 5025.99, 2019: 5213.61, 2020: 5381.06, 2021: 5827.78, 2022: 6368.60,
        2023: 6661.15, 2024: 6952.07, 2025: 7300.84}
F = {a: IPCA[2025] / v for a, v in IPCA.items()}
POP = {2017: 23240, 2018: 23180, 2019: 23218, 2020: 23256, 2021: 23292, 2022: 24350, 2023: 24607,
       2024: 24863, 2025: 24932}
MAND = {"Bola (2017-2020)": [2017, 2018, 2019, 2020], "Éder 1 (2021-2024)": [2021, 2022, 2023, 2024],
        "Éder 2 (2025)": [2025]}

def serie(arq, chave, col, suf=""):
    df = pd.read_csv(D / arq, comment="#").set_index(col)
    return {int(a): float(df.loc[chave, f"{a}{suf}"] or 0) for a in IPCA}

linhas = []
def add(nome, s, real=True, mi=True, percapita=False):
    r = {"indicador": nome}
    for m, anos in MAND.items():
        v = [s[a] * (F[a] if real else 1) / (POP[a] if percapita else 1) / (1e6 if mi and not percapita else 1)
             for a in anos]
        r[m] = round(sum(v) / len(v), 2 if not percapita else 0)
    linhas.append(r)

nat = "despesas_natureza_2013_2025_siconfi_dca.csv"
rec = "receitas_2013_2025_siconfi_dca.csv"
fun = "despesas_funcao_2013_2025_siconfi_dca.csv"
add("Despesa total, com intraorçamentárias (R$ mi)", serie(nat, "Total_geral", "natureza"))
add("Despesa por habitante (R$)", serie(nat, "Total_geral", "natureza"), percapita=True)
add("Pessoal e encargos (R$ mi)", serie(nat, "Pessoal_encargos", "natureza"))
add("Outras despesas correntes: custeio, serviços, terceirizados (R$ mi)", serie(nat, "Outras_desp_correntes", "natureza"))
add("  dos quais: repasses a entidades sem fins lucrativos (R$ mi)", serie(nat, "Transf_inst_privadas_sem_fins_lucro", "natureza"))
add("Investimentos: obras e equipamentos (R$ mi)", serie(nat, "Investimentos", "natureza"))
add("Receita total bruta (R$ mi)", serie(rec, "Receita_total_bruta_exceto_intra", "item"))
for k, n in [("FPM", "FPM"), ("ICMS", "ICMS"), ("FUNDEB_recebido", "FUNDEB recebido"),
             ("Impostos_taxas_contrib_melhoria", "Impostos e taxas próprios"), ("Operacoes_credito", "Empréstimos (operações de crédito)")]:
    add(f"{n} (R$ mi)", serie(rec, k, "item"))
for k, n in [("12 Educação", "Educação"), ("10 Saúde", "Saúde"), ("15 Urbanismo", "Urbanismo"),
             ("08 Assistência Social", "Assistência social"), ("04 Administração", "Administração"),
             ("09 Previdência Social", "Previdência (RPPS)"), ("13 Cultura", "Cultura"),
             ("06 Segurança Pública", "Segurança pública"), ("20 Agricultura", "Agricultura"),
             ("01 Legislativa", "Câmara Municipal")]:
    add(f"Função {n} (R$ mi)", serie(fun, k, "funcao", "_rs"))
out = pd.DataFrame(linhas)
out.to_csv(D / "comparacao_mandatos_2017_2025.csv", index=False)
print(out.to_string())
