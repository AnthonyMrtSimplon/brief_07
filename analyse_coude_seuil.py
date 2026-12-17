import sqlite3

import pandas as pd

con = sqlite3.connect("etablissements.db")

requete = """
SELECT COUNT(*) AS nb_colleges
FROM ips_colleges AS c
JOIN etablissements AS etab ON c.uai = etab.uai
WHERE c.ips <= :seuil
"""

seuils = []
nb_colleges = []
for seuil in range(90, 100):
    resultat = pd.read_sql(requete, con, params={"seuil": seuil})
    seuils.append(seuil)
    nb_colleges.append(resultat["nb_colleges"].iloc[0])

print(resultat["nb_colleges"][0])
con.close()

# coude = pd.DataFrame({"seuil": seuils, "nb_colleges": nb_colleges})
# coude["ajout"] = coude["nb_colleges"].diff()  # ≈ f'(a)
# print(coude)

# plt.plot(coude["seuil"], coude["nb_colleges"], marker="o")
# plt.axvline(92.6, color="red", linestyle="--", label="IPS max EP (92,6)")
# plt.xlabel("Seuil d'IPS")
# plt.ylabel("Nombre de collèges hors EP sous le seuil")
# plt.title("Analyse du coude : nombre de collèges selon le seuil")
# plt.legend()
# plt.savefig("figures/coude_seuil.png", bbox_inches="tight")
# plt.show()
