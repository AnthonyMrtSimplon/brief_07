# Démarche d'analyse – Identification des collèges socialement défavorisés du Rhône

## 1. CONTEXTE ET OBJECTIF

**Question métier :**

Quels collèges du Rhône présentent un indice de position sociale (IPS) comparable à celui des établissements en REP ou REP+, sans bénéficier de ce classement ?

**Objectif :** identifier les établissements potentiellement défavorisés au regard de leur contexte social.

## 2. SOURCES ET PÉRIMÈTRE

**Sources de données :**
- `annuaire-rhone.csv` : informations sur les établissements.
- `ips-colleges-rhone.csv` : IPS des collèges.
- `ips-lycees-rhone.csv` : IPS des lycées.

**Source :** DEPP – data.education.gouv.fr  
**Licence :** Licence Ouverte 2.0  
**Périmètre :** collèges situés dans le département du Rhône.

## 3. MÉTHODE ET INDICATEUR

- Rapprochement des fichiers à partir du code UAI.
- Définition d'un seuil de référence à partir de l'IPS des établissements REP et REP+.
- Identification des collèges hors éducation prioritaire dont l'IPS est inférieur ou égal au seuil retenu.

**Seuil retenu : IPS ≤ 95.5**

Un collège est identifié si son IPS est inférieur ou égal à 95.5 et qu'il ne relève ni du REP ni du REP+.

## 4. QUALITÉ DES DONNÉES

Contrôles effectués avant l'analyse :

- **11 codes UAI en doublon** dans l'annuaire.
- **59 collèges sans IPS**.
- Vérification des correspondances entre les fichiers et des valeurs manquantes.

Les établissements sans IPS sont exclus de l'identification par seuil.

## 5. CONSTATS ET RÉSULTATS

Présenter 2 à 3 constats chiffrés, avec pour chacun :
- La population étudiée.
- La valeur observée.
- L'unité ou le pourcentage correspondant.

### Distribution des IPS

![Répartition des IPS](../figures/repartition_ips.png)

*Graphique de répartition des IPS.*

### Collèges identifiés (IPS ≤ 95.5)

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

## 6. CONCLUSION ET RECOMMANDATIONS

**Réponse au besoin**

Six collèges hors éducation prioritaire présentent un IPS inférieur ou égal au seuil de 95.5 et constituent des établissements à examiner en priorité.
