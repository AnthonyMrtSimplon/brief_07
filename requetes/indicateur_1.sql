-- Responsable : Anthony
-- Objectif : Calculer l'indicateur 1
-- Tables : 
-- Colonnes :

SELECT ROUND(MAX(c.ips),0) AS ips_max_ep
FROM ips_colleges AS c
JOIN etablissements AS etab ON c.uai = etab.uai
WHERE etab.education_prioritaire <> 'hors éducation prioritaire'
