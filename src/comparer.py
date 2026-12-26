"""Montre l'effet des trois erreurs trouvées dans la première version.

Lancer :  python -m src.comparer
"""
from src.preparer import lire, preparer


def ancienne_version(df):
    """Recalcule les chiffres avec les erreurs d'origine."""
    a = df[df["marge"] > 0].copy()                        # erreur : pertes supprimées
    a["trimestre"] = a["mois"].map(                       # erreur : mars dans le T2
        lambda m: "T1" if m < 3 else "T2" if m <= 6 else "T3" if m <= 9 else "T4")
    return a


def variation(df, colonne, actuel="T3", precedent="T2"):
    t = df.groupby("trimestre")[colonne].sum()
    return t[actuel] / t[precedent] - 1


def main() -> None:
    df = preparer(lire())
    a = ancienne_version(df)
    print(f"Ventes analysées         {len(a):>8}  ->  {len(df)}")
    print(f"Ventes totales (USD)     {a['ventes'].sum():>12,.0f}  ->  {df['ventes'].sum():,.0f}")
    print(f"Marge / ventes           {a['marge'].sum() / a['ventes'].sum():>8.1%}  ->  "
          f"{df['marge'].sum() / df['ventes'].sum():.1%}")
    for produit in ("Coca-Cola", "Sprite"):
        v1 = variation(a[a["produit"] == produit], "cout")
        v2 = variation(df[df["produit"] == produit], "cout")
        print(f"Coût T3 / T2, {produit:<10} {v1:>8.2%}  ->  {v2:.2%}")


if __name__ == "__main__":
    main()
