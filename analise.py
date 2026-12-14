
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. IMPORTAÇÃO E TRATAMENTO DOS DADOS

pasta = Path(__file__).resolve().parent
import sys
arquivo = Path(sys.argv[1]) if len(sys.argv) > 1 else pasta / "eletropaulo.csv"
df = pd.read_csv(arquivo, sep=";", encoding="latin1")
# A coluna SigAgente contém espaços à direita.
df = df.loc[df["SigAgente"].str.strip().str.upper().eq("ELETROPAULO")].copy()
df["SigAgente"] = df["SigAgente"].str.strip()
saida = pasta / "resultados_eletropaulo"
saida.mkdir(exist_ok=True)

# Conversão dos valores com vírgula decimal
df["VlrIndiceEnviado"] = pd.to_numeric(
    df["VlrIndiceEnviado"]
    .astype(str)
    .str.replace(",", ".", regex=False),
    errors="coerce"
)

# Manter apenas DEC e FEC
df = df[df["SigIndicador"].isin(["DEC", "FEC"])].copy()

# Manter apenas os anos analisados
df = df[df["AnoIndice"].between(2001, 2009)]

if df.empty:
    raise ValueError("Sem dados da Eletropaulo para o período selecionado.")
print("Distribuidora:", df["SigAgente"].unique(), "Registros:", len(df))

chave = ["IdeConjUndConsumidoras", "AnoIndice", "SigIndicador", "NumPeriodoIndice"]
if (df.duplicated(chave).any() or df[chave + ["VlrIndiceEnviado"]].isna().any()
        or not df["NumPeriodoIndice"].between(1, 12).all()
        or len(df) != 58 * 9 * 12 * 2 or df[chave[0]].nunique() != 58):
    raise ValueError("Confira cobertura, duplicatas e valores do recorte histórico.")

# 2. CÁLCULO DOS INDICADORES ANUAIS

# Somar os valores mensais de cada conjunto
# para obter o total anual por conjunto.

anual = (
    df.groupby([
        "AnoIndice",
        "SigIndicador",
        "IdeConjUndConsumidoras"
    ])["VlrIndiceEnviado"]
    .sum()
    .reset_index()
)

# Calcular a média entre os conjuntos disponíveis
resumo = (
    anual.groupby(["AnoIndice", "SigIndicador"])
    ["VlrIndiceEnviado"]
    .agg(["mean", "count"])
    .reset_index()
)

print("\nRESULTADOS ANUAIS")
print(resumo.to_string(index=False))

# 3. GRÁFICO DO DEC

dec = resumo[resumo["SigIndicador"] == "DEC"]

plt.figure(figsize=(10, 6))

plt.plot(
    dec["AnoIndice"],
    dec["mean"],
    marker="o",
    linewidth=2
)

plt.title(
    "Evolução do DEC médio dos conjuntos (2001–2009)",
    fontsize=14
)

plt.xlabel("Ano", fontsize=11)
plt.ylabel("DEC (horas)", fontsize=11)

plt.xticks(dec["AnoIndice"])
plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    saida / "grafico_DEC.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# 4. GRÁFICO DO FEC

fec = resumo[resumo["SigIndicador"] == "FEC"]

plt.figure(figsize=(10, 6))

plt.plot(
    fec["AnoIndice"],
    fec["mean"],
    marker="o",
    linewidth=2
)

plt.title(
    "Evolução do FEC médio dos conjuntos (2001–2009)",
    fontsize=14
)

plt.xlabel("Ano", fontsize=11)
plt.ylabel("FEC (interrupções)", fontsize=11)

plt.xticks(fec["AnoIndice"])
plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    saida / "grafico_FEC.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# 5. COMPARAÇÃO MENSAL: 2008 E 2009

mensal = (
    df[df["AnoIndice"].isin([2008, 2009])]
    .groupby([
        "AnoIndice",
        "NumPeriodoIndice",
        "SigIndicador"
    ])["VlrIndiceEnviado"]
    .mean()
    .reset_index()
)

meses = [
    "Jan", "Fev", "Mar", "Abr",
    "Mai", "Jun", "Jul", "Ago",
    "Set", "Out", "Nov", "Dez"
]

# 6. GRÁFICO MENSAL DO DEC

mensal_dec = mensal[
    mensal["SigIndicador"] == "DEC"
]

plt.figure(figsize=(11, 6))

for ano in [2008, 2009]:

    dados = mensal_dec[
        mensal_dec["AnoIndice"] == ano
    ]

    plt.plot(
        dados["NumPeriodoIndice"],
        dados["VlrIndiceEnviado"],
        marker="o",
        linewidth=2,
        label=str(ano)
    )

plt.title(
    "DEC médio mensal: comparação entre 2008 e 2009",
    fontsize=14
)

plt.xlabel("Mês")
plt.ylabel("DEC (horas)")

plt.xticks(range(1, 13), meses)
plt.legend(title="Ano")
plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    saida / "grafico_DEC_mensal.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 7. EXPORTAR TABELA PARA O TRABALHO

tabela = resumo.pivot(
    index="AnoIndice",
    columns="SigIndicador",
    values="mean"
)

tabela = tabela.rename_axis("Ano")

tabela.to_csv(
    saida / "tabela_indicadores.csv",
    sep=";",
    decimal=","
)

print("\nGráficos e tabela exportados para resultados_eletropaulo.")
