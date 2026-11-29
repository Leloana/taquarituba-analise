"""Repasses do FNDE à Prefeitura de Taquarituba pelo PNAE (alimentação escolar), por ano, parcela e modalidade.

Fonte: FNDE, Liberações - Consultas Gerais (https://www.fnde.gov.br/pls/simad/internet_fnde.LIBERACOES_01_PC),
programa C7 (Alimentação Escolar), entidade Prefeitura, município 355380.
Uso: python scripts/fnde_pnae.py [ano_inicial] [ano_final]
Saída: 05-financas-publicas/dados/fnde_pnae_repasses.csv (uma ordem bancária por linha)
"""
import html
import re
import sys
import time
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "05-financas-publicas" / "dados" / "fnde_pnae_repasses.csv"
URL = "https://www.fnde.gov.br/pls/simad/internet_fnde.liberacoes_result_pc"
MESES = {"JAN": 1, "FEV": 2, "MAR": 3, "ABR": 4, "MAI": 5, "JUN": 6, "JUL": 7, "AGO": 8, "SET": 9, "OUT": 10,
         "NOV": 11, "DEZ": 12}


def etapa(txt):
    t = txt.upper()
    for chave, nome in [("MAIS EDUCA", "Mais Educação"), ("CRECHE", "Creche"), ("PR", "Pré-escola"),
                        ("FUND", "Ensino fundamental"), ("MEDIO", "Ensino médio"), ("MÉDIO", "Ensino médio"),
                        ("EJA", "EJA"), ("AEE", "AEE")]:
        if chave == "PR" and "PRÉ" not in t and "PRE-" not in t and "PRE " not in t:
            continue
        if chave in t:
            return nome
    return txt.strip()


def ano(a):
    dados = {"p_ano": a, "p_verifica": "sigef", "p_programa": "C7", "p_cgc": "", "p_uf": "SP",
             "p_municipio": "355380", "p_tp_entidade": "02"}
    r = requests.post(URL, data=dados, timeout=120)
    r.encoding = "latin-1"
    linhas = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", r.text, re.S | re.I):
        c = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S | re.I)]
        if len(c) >= 5 and re.match(r"\d{2}/[A-Z]{3}/\d{4}", c[0]):
            d, m, y = c[0].split("/")
            linhas.append({
                "ano_referencia": a,
                "data_pagamento": f"{y}-{MESES[m]:02d}-{d}",
                "ordem_bancaria": c[1],
                "valor_rs": float(c[2].replace(".", "").replace(",", ".")),
                "parcela": c[3],
                "modalidade_fnde": re.sub(r"\s+", " ", c[4]).strip(),
                "etapa": etapa(c[4]),
                "fonte": "FNDE Liberações, programa C7, entidade Prefeitura (CNPJ 46.634.218/0001-07)",
            })
    return linhas


def main():
    ini = int(sys.argv[1]) if len(sys.argv) > 1 else 2013
    fim = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    tudo = []
    for a in range(ini, fim + 1):
        l = ano(a)
        print(a, len(l), round(sum(x["valor_rs"] for x in l), 2))
        tudo += l
        time.sleep(1)
    pd.DataFrame(tudo).to_csv(SAIDA, index=False)
    print(f"{len(tudo)} linhas em {SAIDA}")


if __name__ == "__main__":
    main()
