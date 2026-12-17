-- Règle métier : (la règle, en une phrase, avec son seuil)
-- Pourquoi une vue : (ce que la vue évite de réécrire)
DROP VIEW IF EXISTS etab_low_ips;
CREATE VIEW etab_low_ips AS
SELECT nom_etablissement, nom_commune,ips 
FROM etablissements AS e
JOIN ips_colleges AS i ON e.uai = i.uai
WHERE e.education_prioritaire  = "hors éducation prioritaire" AND i.ips < 93
ORDER BY ips 
