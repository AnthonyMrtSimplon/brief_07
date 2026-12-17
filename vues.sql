-- Règle métier : (la règle, en une phrase, avec son seuil)
-- Pourquoi une vue : (ce que la vue évite de réécrire)
DROP VIEW IF EXISTS etab_low_ips;
DROP VIEW IF EXISTS etab_hors_ep;

CREATE VIEW etab_low_ips AS
SELECT e.nom_etablissement, e.nom_commune, i.ips
FROM etablissements AS e
JOIN ips_colleges AS i ON e.uai = i.uai
WHERE e.education_prioritaire = 'hors éducation prioritaire'
  AND i.ips < (SELECT bmax FROM indicateur_rep LIMIT 1)
ORDER BY i.ips;

CREATE VIEW etab_hors_ep AS
SELECT e.nom_etablissement, i.ips
FROM ips_colleges AS i
JOIN etablissements AS e ON i.uai = e.uai

