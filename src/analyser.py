"""Lance toutes les requêtes de sql/requetes.sql et affiche les résultats.

Lancer :  python -m src.analyser   (après src.preparer)
"""
import sqlite3

import pandas as pd

from src.preparer import PROPRE, RACINE


def lire_requetes() -> dict[str, str]:
    texte = (RACINE / "sql" / "requetes.sql").read_text(encoding="utf-8")
    blocs = texte.split("-- name: ")[1:]
    return {b.split("\n", 1)[0].strip(): b.split("\n", 1)[1] for b in blocs}


def main() -> dict[str, pd.DataFrame]:
    base = sqlite3.connect(PROPRE / "ventes.db")
    try:
        resultats = {nom: pd.read_sql(sql, base) for nom, sql in lire_requetes().items()}
    finally:
        base.close()
    for nom, table in resultats.items():
        print(f"\n== {nom}\n{table.to_string(index=False)}")
    return resultats


if __name__ == "__main__":
    main()
