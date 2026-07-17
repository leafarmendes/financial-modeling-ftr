"""Versao alternativa com pandas (RO1). Le o mesmo CSV, agrega por mes e compara com relatorio.json."""
import json
from pathlib import Path

import pandas as pd

ARQUIVO_CSV = Path("transacoes.csv")
ARQUIVO_JSON = Path("relatorio.json")
LIMITE_SUSPEITO = 10000.00


def limpar(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["id"] = pd.to_numeric(df["id"], errors="coerce")
    df["data"] = pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df["cliente_id"] = df["cliente_id"].fillna("").astype(str).str.strip()
    df["tipo"] = df["tipo"].fillna("").astype(str).str.strip().str.lower()
    mask = (
        df["id"].notna()
        & df["data"].notna()
        & df["valor"].notna()
        & (df["valor"] > 0)
        & (df["cliente_id"] != "")
        & df["tipo"].isin(["credito", "debito"])
    )
    return df[mask]


def agregar(df: pd.DataFrame) -> pd.DataFrame:
    df = df.assign(mes=df["data"].dt.strftime("%Y-%m"))
    credito = df[df["tipo"] == "credito"].groupby("mes")["valor"].sum().rename("total_credito")
    debito = df[df["tipo"] == "debito"].groupby("mes")["valor"].sum().rename("total_debito")
    qtd = df.groupby("mes").size().rename("quantidade")
    media = df.groupby("mes")["valor"].mean().rename("media")
    maior = df.groupby("mes")["valor"].max().rename("maior_valor")
    menor = df.groupby("mes")["valor"].min().rename("menor_valor")
    resumo = pd.concat([qtd, credito, debito, media, maior, menor], axis=1).fillna(0)
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]
    return resumo.sort_index()


def comparar_com_json(resumo: pd.DataFrame) -> bool:
    with open(ARQUIVO_JSON, encoding="utf-8") as f:
        oficial = json.load(f)
    oficial_resumo = oficial["resumo_mensal"]

    divergencias = []
    for mes, linha in resumo.iterrows():
        ref = oficial_resumo.get(mes)
        if ref is None:
            divergencias.append(f"Mes {mes} nao esta no relatorio oficial")
            continue
        for campo in ("quantidade", "total_credito", "total_debito", "saldo"):
            esperado = ref[campo]
            obtido = round(float(linha[campo]), 2)
            if abs(esperado - obtido) > 0.01:
                divergencias.append(f"{mes}.{campo}: pandas={obtido} vs nativo={esperado}")
    return divergencias


def main() -> None:
    df = pd.read_csv(ARQUIVO_CSV)
    df_valido = limpar(df)
    resumo = agregar(df_valido)
    print("=" * 50)
    print("RESUMO PANDAS (alternativa)")
    print("=" * 50)
    print(resumo.round(2).to_string())

    suspeitas = df_valido[df_valido["valor"] > LIMITE_SUSPEITO][["id", "cliente_id", "data", "valor"]]
    print()
    print("Transacoes suspeitas (pandas):")
    print(suspeitas.to_string(index=False))

    divergencias = comparar_com_json(resumo)
    print()
    if divergencias:
        print("DIVERGENCIAS encontradas:")
        for d in divergencias:
            print(f"  - {d}")
    else:
        print("OK: valores pandas batem com relatorio.json.")


if __name__ == "__main__":
    main()
