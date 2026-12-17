-- Responsable : Anthony
-- Objectif : Calculer l'indicateur 2
-- Tables : 
-- Colonnes :

SELECT COUNT(*) AS nb_colleges_prioritaires, ROUND(AVG(c.ips), 1) AS ips_moyen
FROM ips_colleges AS c
JOIN etablissements AS etab ON c.uai = etab.uai
WHERE etab.education_prioritaire <> 'hors éducation prioritaire'
ORDER BY ips_moyen

