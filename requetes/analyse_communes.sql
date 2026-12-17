-- Responsable : Anthony
-- Objectif : Calculer l'indicateur 2
-- Tables : 
-- Colonnes :

-- communes d'au moins 3 collèges publics hors éducation prioritaire où la part sous l'IPS national est la plus forte

SELECT
    etab.code_commune,
    etab.nom_commune,
    SUM(c.ips < c.ips_national) AS sous_ips_national,
    COUNT(*) AS nb_colleges,
    ROUND(100.0 * SUM(c.ips < c.ips_national) / COUNT(*), 1) AS part
FROM ips_colleges AS c
JOIN etablissements AS etab ON c.uai = etab.uai
WHERE c.secteur = 'public' AND etab.education_prioritaire = 'hors éducation prioritaire'
GROUP BY etab.code_commune, etab.nom_commune
HAVING COUNT(*) >= 3
ORDER BY part DESC