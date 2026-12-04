from pathlib import Path

import numpy as np
import pandas as pd


COLUNAS = {
    "InvoiceNo": "fatura",
    "StockCode": "codigo",
    "Description": "descricao",
    "Quantity": "quantidade",
    "InvoiceDate": "data",
    "UnitPrice": "preco",
    "CustomerID": "cliente",
    "Country": "pais",
}


def ler_retail(raiz: Path) -> pd.DataFrame:
    arquivo = raiz / "data" / "online_retail.xlsx"
    if not arquivo.is_file():
        raise FileNotFoundError(
            "Baixe a planilha Online Retail indicada no README e salve em "
            "data/online_retail.xlsx."
        )
    raw = pd.read_excel(arquivo, engine="openpyxl",
                        dtype={"InvoiceNo": "string", "StockCode": "string"})
    return raw.rename(columns=COLUNAS)


def preparar_vendas(raw: pd.DataFrame) -> pd.DataFrame:
    dados = raw.copy()
    for coluna in ("fatura", "codigo", "descricao", "pais"):
        dados[coluna] = dados[coluna].astype("string").str.strip().replace("", pd.NA)
    dados["data"] = pd.to_datetime(dados["data"], errors="coerce")
    dados["cliente"] = dados["cliente"].astype("Int64")
    dados = dados.drop_duplicates().copy()
    dados["receita"] = dados["quantidade"] * dados["preco"]
    campos = ["fatura", "codigo", "quantidade", "preco", "data", "pais"]
    anomalo = dados[campos].isna().any(axis=1) | dados["preco"].le(0) | dados["quantidade"].eq(0)
    cancelado = dados["fatura"].str.startswith("C", na=False)
    retorno = dados["quantidade"].lt(0)
    dados["tipo"] = np.select(
        [anomalo, cancelado, retorno],
        ["Anômalo", "Cancelamento C", "Retorno ou ajuste sem C"],
        default="Venda",
    )
    return dados
