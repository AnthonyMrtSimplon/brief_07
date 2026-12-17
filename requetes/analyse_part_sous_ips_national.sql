-- Responsable : Anthony
-- Objectif : Calculer l'indicateur 2
-- Tables : 
-- Colonnes :

-- part des collèges publics hors éducation prioritaire sous l'IPS national

SELECT 
sum(ips < ips_national) AS sous_ips_national,
COUNT(*) as nb_colleges_public_hors_EP,
ROUND(100.0 * SUM(c.ips < c.ips_national) / COUNT(*), 1) AS part
FROM ips_colleges AS c
JOIN etablissements as etab ON c.uai = etab.uai
WHERE etab.education_prioritaire = 'hors éducation prioritaire' AND c.secteur = 'public'
