SELECT ips, education_prioritaire
FROM ips_colleges AS c
JOIN etablissements AS etab ON c.uai = etab.uai
WHERE etab.education_prioritaire <> 'hors éducation prioritaire' AND ips NOT NULL