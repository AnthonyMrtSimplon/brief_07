import matplotlib.pyplot as plt
import pandas as pd

ips_colleges = pd.read_csv("data/ips-colleges-rhone.csv")
annuaire = pd.read_csv("data/annuaire-rhone.csv")
annuaire = annuaire.rename(columns={"identifiant_de_l_etablissement": "uai"})
# Une ligne par UAI : on garde la première ligne de chaque établissement
etablissements = annuaire.drop_duplicates("uai")
# une colonne education_prioritaire, sans valeur vide
etablissements["education_prioritaire"] = etablissements[
    "appartenance_education_prioritaire"
].fillna("hors éducation prioritaire")
print(etablissements.columns.tolist())

merge_college_ips = pd.merge(etablissements, ips_colleges, on="uai")
merge_simplifie = merge_college_ips[["uai", "education_prioritaire", "ips"]]
college_ips_prio = merge_simplifie[
    (merge_simplifie["education_prioritaire"] != "hors éducation prioritaire")
]
college_ips_NP = merge_simplifie[
    (merge_simplifie["education_prioritaire"] == "hors éducation prioritaire")
]

bornes = range(60, 165, 2)
# color="#7613b8ff",

plt.hist(
    college_ips_NP["ips"],
    bins=bornes,
    color="#001bb1ff",
    alpha=0.6,
    label="Collèges non prioritaires",
)
plt.hist(
    college_ips_prio["ips"],
    bins=bornes,
    color="#d60808ff",
    alpha=0.6,
    label="Collèges en éducation prioritaire",
)

plt.xlabel("IPS")
plt.ylabel("Nombre de collèges")
plt.title("Répartition de l'IPS des collèges")
plt.axvline(93, color="black", label="seuil")
plt.legend()
plt.savefig("figures/repartition_ips.png", bbox_inches="tight")
plt.close()

plt.boxplot(college_ips_prio["ips"])
plt.ylabel("IPS")
plt.xticks([1], ["Collèges EP"])  # Remplace le 1 de l'axe X par "Collèges EP"
plt.title("IPS des collèges en éducation prioritaire")
plt.savefig("figures/boxplot_ips_ep.png", bbox_inches="tight")
plt.close()
