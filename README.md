# Projet brief_7

La demande :
Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?

## Mes données
Trois fichiers : annuaire-rhone.csv / ips-colleges-rhone.csv / ips-lycees-rhone.csv
Ce qu'elles représentent : l'indice social, les resultats des eleves et l'annuaire
La source : (DEPP, data.education.gouv.fr)
La licence :(Licence Ouverte 2.0)

## Installer
Dans VS Code > File > Open Folder > brief_7
Puis toujours dans VS Code, aller dans : View > Terminal 
copier coller dedans ce qui suit :
```pyhton
uv venv
uv pip install -r requirements.txt
```

## Lancer
```pyhton
uv run python main.py
```
## Hypothèses
Une ligne par UAI : on garde la première ligne de chaque établissement

## Les tables
La table etablissements_prioritaires a seulement 2 colonne, un uai unique et un label correspondant à REP ou REP+
On va l'alimenter avec l'IPS pour definir notre seuil.

## Notre KANDAN
[Suivre ce lien](https://docs.google.com/spreadsheets/d/1XIqhNcjpzJrmwFb4LAf0Bm19RyZ_gmm3/edit?gid=1718080266#gid=1718080266)

## Resultats
### Contrôles de qualité des données

### Lycée absent du fichier IPS

### Valeurs manquantes après la jointure

### Indicateurs par secteur

### Taux de mention selon l'IPS par secteur

### IPS moyen par tranche d'IPS et par secteur

### Restitution 
