-- Responsable : Anthony
-- Objectif : Calculer l'indicateur 2
-- Tables : 
-- Colonnes :

-- IPS moyen des collèges publics selon l'éducation prioritaire

SELECT etab.education_prioritaire, COUNT(*) AS nb_colleges_public, ROUND(AVG(c.ips), 1) AS ips_moyen
FROM ips_colleges AS c
JOIN etablissements AS etab ON c.uai = etab.uai
WHERE c.secteur = 'public'
GROUP BY etab.education_prioritaire
ORDER BY ips_moyen