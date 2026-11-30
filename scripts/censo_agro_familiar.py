"""Agricultura familiar no Censo Agropecuário 2017 (IBGE): Taquarituba, vizinhos, origem dos fornecedores da merenda e SP.

Fonte: API SIDRA (https://apisidra.ibge.gov.br), tabelas 6880 (estabelecimentos e área), 6885 (pessoal ocupado,
com e sem laço de parentesco) e 6912 (leite de vaca), todas por "Tipologia" (agricultura familiar sim/não, Lei 11.326).
Uso: python scripts/censo_agro_familiar.py
Saída: 02-economia/dados/censo_agro_2017_agricultura_familiar.csv (formato longo)
"""
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "02-economia" / "dados" / "censo_agro_2017_agricultura_familiar.csv"
MUN = {
    "3553807": "Taquarituba", "3512605": "Coronel Macedo", "3515400": "Fartura", "3521804": "Itaí",
    "3522802": "Itaporanga", "3553005": "Taguaí", "3554201": "Tejupá", "3523206": "Itararé",
}
TIPO = "c829/46302,46303,46304"  # Total, Agricultura familiar - não, Agricultura familiar - sim
CONSULTAS = {
    "6880": f"v/183,184/p/all/{TIPO}/c12517/113601/c12568/113197/c220/110085",
    "6885": f"v/10099,185,2052,2002,2053,2003/p/all/{TIPO}/c2/6794/c223/46571",
    "6912": f"v/2072,2073,2074,2075,2377,2080,2378/p/all/{TIPO}/c218/46502/c3244/47078",
}


def main():
    linhas = []
    for tab, q in CONSULTAS.items():
        url = f"https://apisidra.ibge.gov.br/values/t/{tab}/n6/{','.join(MUN)}/n3/35/{q}"
        d = requests.get(url, timeout=120).json()
        cab = d[0]
        for r in d[1:]:
            linhas.append({
                "tabela_sidra": tab,
                "cod_ibge": r["D1C"],
                "local": r["D1N"].replace(" (SP)", ""),
                "variavel": r["D2N"],
                "unidade": r["MN"],
                "tipologia": next(r[k] for k in r if k.endswith("N") and r[k].startswith(("Total", "Agricultura familiar"))
                                  and cab[k].startswith("Tipologia")),
                "valor": r["V"],
                "fonte": f"IBGE Censo Agropecuário 2017, SIDRA tabela {tab} https://sidra.ibge.gov.br/tabela/{tab}",
            })
    df = pd.DataFrame(linhas)
    df.to_csv(SAIDA, index=False)
    print(f"{len(df)} linhas em {SAIDA}")


if __name__ == "__main__":
    main()
