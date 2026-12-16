-- Responsable : Benjamin
-- Objectif : A pour but de trouver les colleges sans IPS
<<<<<<< HEAD
-- Tables : 
-- Colonnes :
=======
-- Tables : ips_colleges (une ligne par collège), etablissements (une ligne par UAI)
-- Colonnes : nom_etablissement, statut, date_ouverture, i.ips, COUNT(*)

SELECT  nom_etablissement,
        statut,
        date_ouverture,
        i.ips,
        COUNT(*)
        
FROM etablissements AS e
LEFT JOIN ips_colleges AS i ON i.uai = e.uai
WHERE e.type_etablissement = "Collège" AND i.ips IS NULL
GROUP BY education_prioritaire
>>>>>>> b14542e2355930ef47f874af753fefd68eb55306
