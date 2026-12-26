"""Lit le fichier Excel, prépare les colonnes et crée une base SQLite.

Les règles sont les mêmes que dans Power Query (dashboards/power_query.m).
Lancer :  python -m src.preparer
"""
import sqlite3
from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "data" / "CocaCola_Ventas_Mundiales.xlsx"
PROPRE = RACINE / "data" / "propre"

PAYS = {
    "Alemania": "Allemagne", "Argentina": "Argentine", "Australia": "Australie", "Brasil": "Brésil",
    "Canadá": "Canada", "Chile": "Chili", "China": "Chine", "Colombia": "Colombie",
    "España": "Espagne", "Estados Unidos": "États-Unis", "Francia": "France", "India": "Inde",
    "Italia": "Italie", "Japón": "Japon", "México": "Mexique", "Nigeria": "Nigeria",
    "Perú": "Pérou", "Reino Unido": "Royaume-Uni", "Rusia": "Russie", "Sudáfrica": "Afrique du Sud",
}
CANAUX = {"Distribuidor": "Distributeur", "Retail": "Magasins",
          "Restaurantes": "Restaurants", "Online": "En ligne"}
NOMS = {"Pays": "pays", "Produit": "produit", "Année": "annee", "Mois": "mois",
        "Unités vendues": "unites", "Prix unitaire (USD)": "prix_unitaire",
        "Coût unitaire (USD)": "cout_unitaire", "Canal de vente": "canal"}


def lire() -> pd.DataFrame:
    return pd.read_excel(SOURCE, sheet_name="Sheet1")


def preparer(brut: pd.DataFrame) -> pd.DataFrame:
    df = brut[list(NOMS)].rename(columns=NOMS)
    df["pays"] = df["pays"].replace(PAYS)
    df["canal"] = df["canal"].replace(CANAUX)
    trimestre = (df["mois"] - 1) // 3 + 1          # mars est bien dans le T1
    df["trimestre"] = "T" + trimestre.astype(str)
    # Numéro continu : le trimestre précédent est toujours "index - 1"
    df["index_trimestre"] = df["annee"] * 4 + trimestre
    df["ventes"] = (df["unites"] * df["prix_unitaire"]).round(2)
    df["cout"] = (df["unites"] * df["cout_unitaire"]).round(2)
    df["marge"] = (df["ventes"] - df["cout"]).round(2)
    return df                                       # les ventes à perte sont gardées


def main() -> pd.DataFrame:
    df = preparer(lire())
    PROPRE.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROPRE / "ventes.csv", index=False, encoding="utf-8")
    base = sqlite3.connect(PROPRE / "ventes.db")
    try:
        df.to_sql("ventes", base, index=False, if_exists="replace")
    finally:
        base.close()
    print(f"{len(df)} ventes préparées dans data/propre")
    return df


if __name__ == "__main__":
    main()
