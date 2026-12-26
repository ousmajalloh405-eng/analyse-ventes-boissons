# Guide Power BI

## Ouvrir le dashboard corrigé

1. Extrais le zip directement dans `C:\`. Tu dois obtenir `C:\analyse-ventes-boissons\README.md`.
2. Ouvre `dashboards\analyse-ventes-boissons.pbip` avec Power BI Desktop.
3. Clique sur **Accueil > Actualiser** pour charger les données.

**Le projet est ailleurs ?** Va dans **Transformer les données > Modifier les paramètres** et corrige `DossierProjet`.

Pour obtenir un `.pbix` : **Fichier > Enregistrer sous**.

## Vérifier les chiffres

Le dashboard s'ouvre sur **Sprite, T 3** :

| Indicateur | Vidéo (avant) | Attendu (après) |
|---|---|---|
| Montant total des ventes | 719 570,94 | **813 145,75** |
| Coût de vente | 285,49K | **416,87K** |
| Quantité vendue | 361K | **471K** |
| Variation du coût | -52,17 % | **-26,53 %** |
| Variation de la quantité | -57,87 % | **-35,24 %** |

Clique sur **T 1** : la variation du coût doit être de **-37,84 %**.

## Les formules à savoir expliquer

**Taux de marge** : `DIVIDE ( SUM ( Ventes[Marge] ), SUM ( Ventes[Montant de vente] ) )`
Une canette achetée 1,09 et vendue 1,26 rapporte 0,17, soit 13,5 % du prix. L'ancienne formule affichait 86,5 %, la part du coût.

**Variation par rapport au trimestre précédent**
Chaque trimestre a un numéro continu : année x 4 + trimestre. Le précédent est toujours « numéro - 1 ». Le T1 2023 est donc comparé au T4 2022. Le tout premier trimestre n'a pas de précédent : il est exclu.

**Pourquoi garder les ventes à perte ?**
Un magasin qui cache ses pertes croit gagner plus qu'en réalité. Ces 174 ventes représentent 1,41 M$ de pertes.

## Refaire la vidéo

La vidéo montre l'ancienne version. Quand le dashboard corrigé est ouvert, passe en plein écran et enregistre 30 secondes : change de produit, de trimestre, puis de vue (Coût, Taux, Revenu). Remplace ensuite `docs/demo.mp4` et `images/demo.gif`.
