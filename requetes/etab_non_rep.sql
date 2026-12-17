SELECT e.nom_etablissement,e.latitude,e.longitude,i.ips,e.education_prioritaire
FROM etablissements AS e
JOIN ips_colleges AS i ON e.uai = i.uai
WHERE education_prioritaire = "hors éducation prioritaire"
    AND i.ips > (SELECT bmax FROM indicateur_rep LIMIT 1)

