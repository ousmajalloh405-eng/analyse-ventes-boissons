-- Requêtes SQLite sur la table "ventes". Elles servent à contrôler le dashboard.

-- name: indicateurs
SELECT ROUND(SUM(ventes), 2) AS ventes, ROUND(SUM(cout), 2) AS cout, SUM(unites) AS unites,
       ROUND(SUM(marge), 2) AS marge, ROUND(100.0 * SUM(marge) / SUM(ventes), 1) AS taux_marge_pct
FROM ventes;

-- name: par_produit
SELECT produit, ROUND(SUM(ventes), 2) AS ventes, SUM(unites) AS unites,
       ROUND(100.0 * SUM(marge) / SUM(ventes), 1) AS taux_marge_pct
FROM ventes
GROUP BY produit
ORDER BY ventes DESC;

-- name: par_trimestre
SELECT trimestre, ROUND(SUM(ventes), 2) AS ventes,
       ROUND(100.0 * SUM(marge) / SUM(ventes), 1) AS taux_marge_pct
FROM ventes
GROUP BY trimestre
ORDER BY trimestre;

-- name: par_pays
SELECT pays, ROUND(SUM(ventes), 2) AS ventes,
       ROUND(100.0 * SUM(marge) / SUM(ventes), 1) AS taux_marge_pct
FROM ventes
GROUP BY pays
ORDER BY taux_marge_pct DESC;

-- name: par_canal
SELECT canal, ROUND(SUM(ventes), 2) AS ventes,
       ROUND(100.0 * SUM(marge) / SUM(ventes), 1) AS taux_marge_pct
FROM ventes
GROUP BY canal
ORDER BY ventes DESC;

-- name: ventes_sans_benefice
SELECT COUNT(*) AS nombre, ROUND(SUM(marge), 2) AS perte
FROM ventes
WHERE marge <= 0;

-- name: variation_t3
-- T3 comparé au T2, par produit, comme les cartes du dashboard.
SELECT produit,
       ROUND(100.0 * SUM(CASE WHEN trimestre = 'T3' THEN cout END)
             / SUM(CASE WHEN trimestre = 'T2' THEN cout END) - 100, 2) AS variation_cout_pct,
       ROUND(100.0 * SUM(CASE WHEN trimestre = 'T3' THEN unites END)
             / SUM(CASE WHEN trimestre = 'T2' THEN unites END) - 100, 2) AS variation_unites_pct
FROM ventes
GROUP BY produit
ORDER BY produit;
