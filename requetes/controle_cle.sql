--BDS faire le controle des cles
SELECT COUNT(*) AS nb_ligne, COUNT(DISTINCT uai) as nb_uai_distinct
FROM etablissements_prioritaires