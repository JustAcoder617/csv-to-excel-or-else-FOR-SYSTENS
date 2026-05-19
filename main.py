import json
import pandas as pd
import sys
import os


def ler_ex(arquivo):
    return pd.read_excel(arquivo)


def ler_csv(arquivo):
    return pd.read_csv(arquivo)


configs = None
arquivo = None


for linha in sys.stdin:
    linha = linha.strip()

    if linha == "cpyx":
        try:
            with open("config.json", "r", encoding="utf-8") as f:
                configs = json.load(f)

        except FileNotFoundError:
            print(
                "ERRO DO CSV-TO-EXCEL-OR-ELSE: "
                "o arquivo config.json não foi encontrado!"
            )
            sys.exit(1)

        break


if configs:

    if configs["input_file"] == "INPUTFILE":
        print(
            "ERRO DO CSV-TO-EXCEL: "
            "Configure o config.json com os dados do projeto!"
        )
        sys.exit(1)

    nome_limpo = os.path.splitext(configs["input_file"])[0]

    if configs["input_format"] == "csv":

        arquivo = ler_csv(configs["input_file"])

        arquivo.to_excel(f"{nome_limpo}.xlsx", index=False)

        print("CSV convertido para XLSX!")

    elif configs["input_format"] == "xlsx":

        arquivo = ler_ex(configs["input_file"])

        arquivo.to_csv(f"{nome_limpo}.csv", index=False)

        print("XLSX convertido para CSV!")