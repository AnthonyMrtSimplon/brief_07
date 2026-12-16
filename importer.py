# BDS
import pandas as pd

FICHIERS = {
    "ips_colleges": "data/ips-colleges-rhone.csv",
    "ips_lycees": "data/ips-lycees-rhone.csv",
}


def remplir(tableau, nom, con):
    # Garder les colonnes écrites dans schema.sql
    colonnes = [ligne[1] for ligne in con.execute(f"PRAGMA table_info({nom})")]
    nb = tableau[colonnes].to_sql(nom, con, index=False, if_exists="append")
    print(nom, nb)


def importer(con):
    # Les codes restent du texte
    annuaire = pd.read_csv(
        "data/annuaire-rhone.csv", dtype={"code_postal": str, "code_commune": str}
    )
    annuaire = annuaire.rename(columns={"identifiant_de_l_etablissement": "uai"})
    # Une ligne par UAI : on garde la première ligne de chaque établissement
    etablissements = annuaire.drop_duplicates("uai")
    etablissements_prioritaires = etablissements[
        (etablissements["appartenance_education_prioritaire"] == "REP")
        | (etablissements["appartenance_education_prioritaire"] == "REP+")
    ]
    etablissements_prioritaires = etablissements_prioritaires[
        ["uai", "appartenance_education_prioritaire"]
    ]

    etablissements_prioritaires = etablissements_prioritaires.rename(
        columns={"appartenance_education_prioritaire": "label"}
    )

    # une colonne education_prioritaire, sans valeur vide
    etablissements["education_prioritaire"] = etablissements[
        "appartenance_education_prioritaire"
    ].fillna("hors éducation prioritaire")

    # une colonne statut, à partir de statut_public_prive,
    # en minuscules et sans valeur vide
    etablissements["statut"] = (
        etablissements["statut_public_prive"].str.lower().fillna("non renseigné")
    )

    # la colonne type_etablissement,
    # avec "École" au lieu de "Ecole" et sans valeur vide
    etablissements["type_etablissement"] = (
        etablissements["type_etablissement"]
        .str.replace("Ecole", "École")
        .fillna("non renseigné")
    )

    # la colonne nom_commune, avec "Écully" au lieu de "Ecully"
    # et un seul espace entre les mots

    etablissements["nom_commune"] = (
        etablissements["nom_commune"]
        .str.replace("Ecully", "Écully")
        .replace(r"\s+", " ", regex=True)
    )

    remplir(etablissements, "etablissements", con)
    remplir(etablissements_prioritaires, "etablissements_prioritaires", con)

    for nom, fichier in FICHIERS.items():
        table = pd.read_csv(fichier, dtype={"code_insee_de_la_commune": str})
        remplir(table, nom, con)
