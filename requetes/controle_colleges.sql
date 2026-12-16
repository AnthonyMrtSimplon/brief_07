-- Responsable : Benjamin
-- Objectif : A pour but de controler la jointure INNER
-- Tables : ips_colleges (une ligne par collège), etablissements (une ligne par UAI)
-- Colonnes : colleges, ips_moyen, ips_national

SELECT COUNT(*) AS colleges,
       ROUND(AVG(i.ips), 1) AS ips_moyen,
       ips_national
FROM etablissements AS e
JOIN ips_colleges AS i ON e.uai = i.uai