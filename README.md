# Analyse des ventes de boissons : dashboard Power BI

Tableau de bord interactif des ventes de 10 marques de boissons du groupe Coca-Cola, dans 20 pays et 4 canaux, de 2022 à 2024.

![Démonstration du dashboard](images/demo.gif)

*Démonstration de la première version, avant les corrections décrites plus bas. [Voir la vidéo](docs/demo.mp4)*

## Mon travail

**Projet de contrôle et d'amélioration mené par Ousmane Diallo**, à partir d'un dashboard existant :

- contrôle des calculs et correction de cinq erreurs
- mesures DAX et préparation Power Query réécrites
- rapport converti en code, pour suivre chaque modification sur GitHub
- analyse complémentaire en Python et SQL, avec des tests automatiques

## Fonctionnalités

- Choix du produit et du trimestre, avec l'image de la canette qui change
- Ventes, coût, quantité et variation par rapport au trimestre précédent
- Graphique mensuel avec trois vues : coût, taux de marge, revenu
- Tableau détaillé par année, pays, produit, canal et mois

## Erreurs trouvées et corrigées

| Problème | Effet | Correction |
|---|---|---|
| Mars était classé au T2 | Variations trimestrielles fausses | Trimestre calculé avec `RoundUp(Mois / 3)` |
| Les 174 ventes sans bénéfice étaient supprimées | 3,9 M$ de ventes manquantes et marge surestimée | Toutes les ventes sont gardées |
| Le taux de marge était calculé comme coût / ventes | Les ventes les moins rentables semblaient les meilleures | Marge / ventes, sur les totaux |
| Le T1 était comparé au T4 des mêmes années | Comparaison avec un trimestre futur | Index de trimestre continu |
| Les prix unitaires étaient additionnés | Total sans signification | Prix moyen pondéré par les quantités |

| Indicateur | Avant | Après |
|---|---|---|
| Ventes totales | 48,87 M$ | **52,78 M$** |
| Marge / ventes | 58,5 % | **51,5 %** |
| Coût du Sprite, T3 par rapport au T2 | -52,17 % | **-26,53 %** |

La commande `python -m src.comparer` recalcule ce tableau.

## Résultats

- **Coca-Cola Zero** est la première marque en ventes (5,95 M$)
- **Powerade** a le meilleur taux de marge (54,2 %) et **Fuze Tea** le plus bas (43,7 %)
- **T3 est le trimestre le plus faible** : 11,74 M$, soit 14 % de moins que le T2
- **Pérou** est le pays le plus rentable (61,0 %) et **Colombie** le moins rentable (41,9 %)
- Le canal de vente change peu la rentabilité : de 50,9 % à 52,3 %

## Utilisation

Pour ouvrir le dashboard, suis le [guide Power BI](docs/GUIDE_POWER_BI.md).

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m src.preparer      # prépare les données et crée la base SQLite
python -m src.analyser      # lance les requêtes SQL
python -m src.comparer      # compare avant et après les corrections
python -m pytest            # lance les tests
```

## Structure

```
dashboards/   rapport Power BI (.pbip), mesures DAX et code Power Query
data/         fichier Excel d'origine
src/          préparation, analyse et comparaison en Python
sql/          requêtes de contrôle
tests/        tests automatiques
docs/         guide et vidéo
```

## Limite

La structure du rapport corrigé est validée avec les outils de Microsoft. Son affichage et ses mesures DAX restent à contrôler dans Power BI Desktop.

## Technologies

Power BI, DAX, Power Query (M), Python (pandas), SQL (SQLite), pytest

## Auteur

Ousmane Diallo : [LinkedIn](https://www.linkedin.com/in/ousmane-diallo-b8a2b83b9/) | [GitHub](https://github.com/ousmajalloh405-eng)

## Crédits

Mise en page d'origine et jeu de données : **[À COMPLÉTER : nom de l'auteur et lien]**. Données : **[À COMPLÉTER : source, réelles ou fictives]**. Projet d'apprentissage, sans lien avec The Coca-Cola Company.
