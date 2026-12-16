SELECT COUNT(*) AS nb
FROM etablissements_prioritaires  AS etab_prio
LEFT JOIN etablissements AS etab ON etab_prio.uai = etab.uai
WHERE etab.uai IS NULL