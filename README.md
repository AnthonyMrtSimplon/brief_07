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
```python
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

## Notre KANBAN
[Suivre ce lien](https://docs.google.com/spreadsheets/d/1XIqhNcjpzJrmwFb4LAf0Bm19RyZ_gmm3/edit?gid=1718080266#gid=1718080266)

## Resultats
### Contrôles de qualité des données
- Clé : 238 lignes et 238 UAI distincts dans `etablissements_prioritaires`, donc pas de doublon.
- Orphelines : 0 UAI de `etablissements_prioritaires` absent de `etablissements`.
- **11 codes UAI en doublon** dans l'annuaire.
- **59 collèges sans IPS**.
- Vérification des correspondances entre les fichiers et des valeurs manquantes.

### Indicateur 1 : seuil d'IPS de l'éducation prioritaire
|   ips_max_ep |
|-------------:|
|           93 |

### Indicateur 2 : IPS moyen des collèges en éducation prioritaire
|   sous_ips_national |   nb_colleges_public_hors_EP |   part |
|--------------------:|-----------------------------:|-------:|
|                  36 |                           83 |   43.4 |

### Réponse à la question : collèges hors éducation prioritaire sous le seuil
| nom_etablissement        | nom_commune      |   ips |
|:-------------------------|:-----------------|------:|
| Collège Paul Vallon      | Givors           |  79.6 |
| Collège Frédéric Mistral | Feyzin           |  89   |
| Collège Boris Vian       | Saint-Priest     |  89.2 |
| Collège Gérard Philipe   | Saint-Priest     |  90.3 |
| Collège La Platière      | Thizy-les-Bourgs |  90.5 |
| Collège Simone Veil      | Saint-Priest     |  92.1 |
| Collège les Battières    | Lyon             |  93.3 |
| Collège Jean Macé        | Villeurbanne     |  93.3 |
| Collège Laurent Mourguet | Écully           |  93.3 |
| Collège Sainte-Marie     | Cours            |  94.3 |
| Collège Louis Jouvet     | Villeurbanne     |  94.5 |
| Collège Maurice Utrillo  | Limas            |  94.7 |


### Analyses complémentaires

#### IPS moyen des collèges publics selon l'éducation prioritaire
| education_prioritaire      |   nb_colleges_public |   ips_moyen |
|:---------------------------|---------------------:|------------:|
| REP+                       |                   16 |        76.3 |
| REP                        |                   17 |        83.9 |
| hors éducation prioritaire |                   83 |       109.8 |

#### Collèges publics hors éducation prioritaire sous l'IPS national
|   sous_ips_national |   nb_colleges_public_hors_EP |   part |
|--------------------:|-----------------------------:|-------:|
|                  36 |                           83 |   43.4 |

#### Communes d'au moins 3 collèges publics hors EP : part sous l'IPS national
|   code_commune | nom_commune      |   sous_ips_national |   nb_colleges |   part |
|---------------:|:-----------------|--------------------:|--------------:|-------:|
|          69266 | Villeurbanne     |                   4 |             4 |  100   |
|          69290 | Saint-Priest     |                   3 |             3 |  100   |
|          69282 | Meyzieu          |                   2 |             3 |   66.7 |
|          69385 | Lyon             |                   2 |             3 |   66.7 |
|          69383 | Lyon             |                   3 |             5 |   60   |
|          69034 | Caluire-et-Cuire |                   1 |             3 |   33.3 |
|          69387 | Lyon             |                   1 |             3 |   33.3 |

### Restitution
Dans le Rhône, à la rentrée 2024-2025, les 33 collèges en éducation prioritaire ont un IPS moyen de 80,3, et le plus favorisé d'entre eux atteint 92,6. En retenant ce seuil, 6 collèges publics hors éducation prioritaire ont un IPS comparable à celui d'un collège REP, dont 3 à Saint-Priest. Le collège Paul Vallon à Givors (79,6) se situe même au niveau des collèges REP+. Ces collèges sont des pistes à examiner.