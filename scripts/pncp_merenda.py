"""Itens e fornecedores das compras de alimentos da Prefeitura de Taquarituba no PNCP (2024 a 2026).

Lê os processos de 05-financas-publicas/dados/pncp_contratacoes_2024_2026.csv cujo objeto é compra de
alimentos (merenda, hortifrúti, perecíveis, estocáveis, agricultura familiar, leite) e baixa, para cada um,
os itens e o resultado (fornecedor vencedor) pela API do PNCP.

Fonte: API pública do PNCP, https://pncp.gov.br/api/pncp/v1/orgaos/46634218000107/compras/{ano}/{seq}/itens
Uso: python scripts/pncp_merenda.py
Saída: 05-financas-publicas/dados/pncp_alimentos_itens_2024_2026.csv (um item x fornecedor por linha;
itens sem resultado aparecem com fornecedor vazio). Pessoa física fica anonimizada, como em pncp_contratos.py.
"""
import re
import time
from pathlib import Path

import pandas as pd
import requests

CNPJ = "46634218000107"
BASE = f"https://pncp.gov.br/api/pncp/v1/orgaos/{CNPJ}/compras"
RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "05-financas-publicas" / "dados"
SAIDA = DADOS / "pncp_alimentos_itens_2024_2026.csv"

# Objeto de compra de comida (exclui ração, fórmulas infantis/dietas e serviços de preparo)
INCLUI = re.compile(r"alimento|aliment[íi]cio|hortifrut|merenda|agricultura familiar|11\.947|leite", re.I)
EXCLUI = re.compile(r"ra[çc][ãa]o|f[óo]rmulas? infant|presta[çc][ãa]o de servi|prepar|evento|pra[çc]a de aliment|psiqui|grama|loca[çc][ãa]o", re.I)

S = requests.Session()


def get(url, tentativas=5):
    for i in range(tentativas):
        try:
            r = S.get(url, timeout=60)
            if r.status_code == 204:
                return []
            r.raise_for_status()
            return r.json()
        except Exception:
            if i == tentativas - 1:
                raise
            time.sleep(2 * (i + 1))


def itens(ano, seq):
    out, pag = [], 1
    while True:
        d = get(f"{BASE}/{ano}/{seq}/itens?pagina={pag}&tamanhoPagina=500") or []
        out += d
        if len(d) < 500:
            return out
        pag += 1


def main():
    proc = pd.read_csv(DADOS / "pncp_contratacoes_2024_2026.csv", comment="#", dtype=str)
    alvo = proc[proc["objeto"].fillna("").str.contains(INCLUI) & ~proc["objeto"].fillna("").str.contains(EXCLUI)]
    linhas = []
    for _, p in alvo.iterrows():
        ano, seq = int(p["ano_compra"]), int(p["sequencial"])
        for it in itens(ano, seq):
            base = {
                "controle_pncp_compra": p["controle_pncp"],
                "ano_compra": ano,
                "modalidade": p["modalidade"],
                "objeto_compra": p["objeto"][:200],
                "numero_item": it["numeroItem"],
                "descricao_item": it["descricao"],
                "quantidade": it.get("quantidade"),
                "unidade": it.get("unidadeMedida"),
                "valor_total_estimado_rs": it.get("valorTotal"),
                "situacao_item": it.get("situacaoCompraItemNome"),
            }
            res = get(f"{BASE}/{ano}/{seq}/itens/{it['numeroItem']}/resultados") if it.get("temResultado") else []
            if not res:
                linhas.append({**base, "fornecedor_cnpj_cpf": "", "fornecedor": "", "valor_homologado_rs": ""})
            for r in res:
                pj = r.get("tipoPessoa") == "PJ"
                linhas.append({
                    **base,
                    "fornecedor_cnpj_cpf": r.get("niFornecedor") if pj else "(pessoa física)",
                    "fornecedor": r.get("nomeRazaoSocialFornecedor") if pj else "(pessoa física)",
                    "valor_homologado_rs": r.get("valorTotalHomologado"),
                })
            time.sleep(0.1)
        print(f"{ano}/{seq}: ok")
    df = pd.DataFrame(linhas)
    cab = (f"# Fonte: PNCP, API {BASE}/{{ano}}/{{seq}}/itens e /resultados, consultada em "
           f"{pd.Timestamp.today():%d/%m/%Y}. Gerado por scripts/pncp_merenda.py.\n")
    SAIDA.write_text(cab + df.to_csv(index=False), encoding="utf-8")
    print(f"{len(df)} linhas em {SAIDA}")


if __name__ == "__main__":
    main()
