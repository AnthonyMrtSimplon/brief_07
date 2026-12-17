
# Fiche indicateur


# Seuil d'IPS de l'éducation prioritaire

| Rubrique | Contenu |
|---|---|
| **Objectif** | Fixer le seuil d'IPS sous lequel un collège hors éducation prioritaire est signalé comme ayant un public aussi défavorisé que celui d'un collège REP ou REP+. |
| **Définition** | IPS le plus élevé parmi les collèges du Rhône classés en éducation prioritaire (REP et REP+), à la rentrée 2024-2025 : 33 collèges. |
| **Formule** | Maximum de l'IPS des collèges REP et REP+, arrondi à l'unité. Unité : points d'IPS. Résultat : 93 (valeur exacte : 92,6). |
| **Données** | `ips_colleges` (`uai`, `ips`) jointe à `etablissements` (`uai`, `education_prioritaire`). |
| **Source** | Type : fichiers CSV exportés de data.education.gouv.fr (IPS des collèges, annuaire de l'éducation) ; accès : libre ; licence : Licence Ouverte 2.0. |
| **Données manquantes** | L’analyse des 58 établissements ne disposant pas d’IPS montre que plusieurs raisons peuvent expliquer cette absence : certains UAI correspondent à des sections d’enseignement général et professionnel adapté (SEGPA), qui ne sont pas des établissements indépendants, d’autres établissements ont été ouverts après la période couverte par les données d’IPS, tandis que certains établissements privés ne transmettent peut-être pas leurs données, ce qui explique qu’aucun IPS ne soit disponible pour eux. |
| **Données personnelles ?** | Non : l'IPS est une moyenne calculée par établissement, aucun élève n'est identifiable. |

# IPS moyen des collèges en éducation prioritaire

| Rubrique | Contenu |
|---|---|
| **Objectif** | Donner le niveau social de référence des collèges REP et REP+, pour situer les collèges hors éducation prioritaire par rapport à eux. |
| **Définition** | Moyenne de l'IPS des collèges du Rhône classés en éducation prioritaire (REP et REP+), à la rentrée 2024-2025 : 33 collèges. |
| **Formule** | Somme des IPS des collèges REP et REP+ / nombre de collèges REP et REP+. Unité : points d'IPS. Résultat : 80,3 (33 collèges). |
| **Données** | `ips_colleges` (`uai`, `ips`) jointe à `etablissements` (`uai`, `education_prioritaire`). |
| **Source** | Type : fichiers CSV exportés de data.education.gouv.fr (IPS des collèges, annuaire de l'éducation) ; accès : libre ; licence : Licence Ouverte 2.0. |
| **Données manquantes** | Un établissement n'a pas d'IPS car il a ouvert après la période couverte par les données d'IPS. |
| **Données personnelles ?** | Non : l'IPS est une moyenne calculée par établissement, aucun élève n'est identifiable. |