### Context

### La Demande

> Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?

### Données


Ce projet s'appuie sur trois fichiers CSV qui regroupent des informations sur les établissements scolaires du Rhône.

| Fichier | Une ligne | Lignes | Colonnes utiles |
|---|---|---:|---|
| [annuaire-rhone.csv](..\data\annuaire-rhone.csv) | Un établissement ouvert du Rhône, ou un de ses sites | 1 553 | `identifiant_de_l_etablissement`, `nom_etablissement`, `type_etablissement`, `statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire` |
| [ips-colleges-rhone.csv](..\data\ips-colleges-rhone.csv) | Un collège du Rhône à la rentrée 2024-2025 | 173 | `uai`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national` |
| [ips-lycees-rhone.csv](..\data\ips-lycees-rhone.csv) | Un lycée du Rhône à la rentrée 2024-2025 | 115 | `uai`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp` |

### Les Indicateurs

> IPS (Indice de Position Sociale en éducation)

L'IPS national est de 106.1

> REP (Réseau d'éducation prioritaire renforcé)

Désigne le niveau le plus élevé de la politique d'éducation prioritaire, destiné aux écoles et collèges confrontés aux plus fortes concentrations de difficultés sociales

### Le Rendu

Une Liste d'établissement et visuel sous forme de graphique
