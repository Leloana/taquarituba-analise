"""Pagamentos da Prefeitura de Taquarituba aos fornecedores de alimentos e de preparo da merenda (TCE-SP, 2019 a 2026).

Fonte: API de transparência do TCE-SP, https://transparencia.tce.sp.gov.br/api/json/despesas/taquarituba/{ano}/{mes}
(empenhos, liquidações, pagamentos e anulações por fornecedor; a API não traz função nem item, só fornecedor e valor).
Os fornecedores são escolhidos pelo CNPJ: vencedores das compras de alimentos no PNCP (pncp_alimentos_itens_2024_2026.csv),
empresas de preparo de merenda e agricultura familiar. A lista está em FORNECEDORES.

Uso: python scripts/tce_merenda.py [pasta_cache]
Saída: 05-financas-publicas/dados/tce_merenda_pagamentos_2019_2026.csv (fornecedor x ano x evento)
"""
import json
import sys
import time
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "05-financas-publicas" / "dados" / "tce_merenda_pagamentos_2019_2026.csv"
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/tce")
CACHE.mkdir(parents=True, exist_ok=True)
URL = "https://transparencia.tce.sp.gov.br/api/json/despesas/taquarituba/{a}/{m}"

# CNPJ -> (nome curto, papel)
FORNECEDORES = {
    "19891214000123": ("Star Nutri Serviços", "preparo da merenda (terceirizado)"),
    "22946881000170": ("União Alimentação e Serviços Terceirizados", "preparo da merenda (terceirizado)"),
    "14728211000150": ("J. M. C. Politori Alimentos", "preparo da merenda (terceirizado)"),
    "10670182000161": ("Jade AZ Comercial de Alimentos", "gêneros alimentícios"),
    "13656358000119": ("NTB Comercial de Alimentos", "gêneros alimentícios"),
    "10362443000186": ("W&C Alimentos", "hortifrúti"),
    "21974669000154": ("Geykson Emanoel Chicomini", "hortifrúti"),
    "34506955000137": ("Da Roça Hortifruti (Taguaí)", "hortifrúti"),
    "55267061000101": ("Hortfort Atacado e Varejo", "hortifrúti"),
    "08528442000117": ("Nutricionale Comércio de Alimentos", "gêneros alimentícios"),
    "03612312000144": ("Nutriport Comercial", "gêneros alimentícios"),
    "21993310000124": ("Casa de Carnes Filé do Boi", "carnes e frios"),
    "07866845000103": ("Mega Doce Pão Supermercado", "gêneros alimentícios"),
    "30252665000153": ("Graciela Assis da Silva", "gêneros alimentícios"),
    "05248275000162": ("Gabriel e Gabriel Supermercado", "gêneros alimentícios"),
    "11858978000105": ("COAF - Coop. de Agricultores Familiares de Itararé", "agricultura familiar"),
    "32942933000194": ("Assoc. dos Agricultores Familiares de Itaporanga", "agricultura familiar"),
}


def baixar(a, m):
    f = CACHE / f"d{a}_{m}.json"
    for t in range(8):
        try:
            return json.loads(f.read_text())
        except Exception:
            pass
        r = requests.get(URL.format(a=a, m=m), timeout=120)
        f.write_bytes(r.content)
        try:
            return json.loads(r.content)
        except Exception:
            time.sleep(15 * (t + 1))
    raise RuntimeError(f"falhou {a}/{m}")


def main():
    hoje = pd.Timestamp.today()
    linhas = []
    for a in range(2019, hoje.year + 1):
        for m in range(1, 13):
            if a == hoje.year and m > hoje.month:
                break
            for r in baixar(a, m):
                if "PREFEITURA" not in r["orgao"]:
                    continue
                cnpj = "".join(c for c in r["id_fornecedor"] if c.isdigit())[-14:]
                if cnpj not in FORNECEDORES:
                    continue
                v = float(r["vl_despesa"].replace(".", "").replace(",", "."))
                linhas.append({"ano": a, "cnpj": cnpj, "evento": r["evento"], "v": v})
            time.sleep(1)
    df = pd.DataFrame(linhas)
    out = df.groupby(["cnpj", "ano", "evento"], as_index=False)["v"].sum()
    out["fornecedor"] = out["cnpj"].map(lambda c: FORNECEDORES[c][0])
    out["papel"] = out["cnpj"].map(lambda c: FORNECEDORES[c][1])
    out = out.rename(columns={"v": "valor_rs"})[["fornecedor", "cnpj", "papel", "ano", "evento", "valor_rs"]]
    cab = (f"# Fonte: TCE-SP, API de transparência municipal (despesas por fornecedor), consultada em {hoje:%d/%m/%Y}. "
           "Só Prefeitura. Gerado por scripts/tce_merenda.py.\n")
    SAIDA.write_text(cab + out.round(2).to_csv(index=False), encoding="utf-8")
    print(f"{len(out)} linhas em {SAIDA}")


if __name__ == "__main__":
    main()
