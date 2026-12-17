import sqlite3

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

con = sqlite3.connect("etablissements.db")

with open("requetes/etab_non_rep.sql", encoding="utf-8") as f:
    requete = f.read()
    etb_non_rep = pd.read_sql(requete, con)

with open("requetes/etab_rep.sql", encoding="utf-8") as f:
    requete = f.read()
    etb_rep = pd.read_sql(requete, con)

    # requetes\etab_non_rep_lips.sql
with open("requetes/etab_non_rep_lips.sql", encoding="utf-8") as f:
    requete = f.read()
    etab_non_rep_lips = pd.read_sql(requete, con)
con.close()

# Conversion en GeoDataFrame (directement en GPS EPSG:4326)
getb_non_rep = gpd.GeoDataFrame(
    etb_non_rep,
    geometry=gpd.points_from_xy(etb_non_rep.longitude, etb_non_rep.latitude),
    crs="EPSG:4326",
)

# Conversion en GeoDataFrame (directement en GPS EPSG:4326)
getb_rep = gpd.GeoDataFrame(
    etb_rep,
    geometry=gpd.points_from_xy(etb_rep.longitude, etb_rep.latitude),
    crs="EPSG:4326",
)
getab_non_rep_lips = gpd.GeoDataFrame(
    etab_non_rep_lips,
    geometry=gpd.points_from_xy(
        etab_non_rep_lips.longitude, etab_non_rep_lips.latitude
    ),
    crs="EPSG:4326",
)

# Chargement du fond de carte (communes du Rhône 69)
# Chargement du fond de carte depuis ton fichier local
communes = gpd.read_file("data/communes-69-rhone.geojson.txt")

# Création du graphique
fig, ax = plt.subplots(figsize=(12, 10))

# Affichage du fond de carte en arrière-plan (zorder=1)
communes.plot(
    ax=ax,
    color="#f1f3f5",
    edgecolor="#adb5bd",
    linewidth=0.5,
    zorder=1,
)

# Affichage des établissements par-dessus (zorder=3)
getb_non_rep.plot(
    ax=ax,
    color="green",
    markersize=20,
    alpha=0.8,
    edgecolor="black",
    label="Hors éducation prioritaire",
    zorder=3,
)
getb_rep.plot(
    ax=ax,
    color="orange",
    markersize=20,
    alpha=0.8,
    edgecolor="black",
    label="Éducation prioritaire (REP / REP+)",
    zorder=3,
)
getab_non_rep_lips.plot(
    ax=ax,
    color="red",
    markersize=20,
    alpha=0.8,
    edgecolor="black",
    label="Hors éducation prioritaire IPS < REP",
    zorder=3,
)

# Mise en forme
ax.set_axis_off()
ax.legend()
plt.title("Localisation des établissements")

plt.savefig("figures/carte.png", bbox_inches="tight", dpi=300)
