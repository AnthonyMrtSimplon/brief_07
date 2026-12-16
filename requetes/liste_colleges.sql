-- Responsable : Anthony
-- Objectif : A pour but de répondre à la question du commanditaire
-- Tables : 
-- Colonnes :

SELECT etab.nom_etablissement, etab.nom_commune, c.ips
FROM etablissements AS etab
JOIN ips_colleges AS c ON etab.uai = c.uai
WHERE appartenance_education_prioritaire IS NULL AND type_etablissement = 'Collège'
ORDER BY c.ips DESC