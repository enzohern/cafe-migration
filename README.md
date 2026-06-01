# Migration de Données - Projet ETL

## À propos du projet

Ce projet a été développé pour démontrer mes compétences en migration et transformation de données.
**Objectif :** Nettoyer des données brutes (CSV) et les migrer vers PostgreSQL.

Il démontre ma capacité à :
- Analyser des données brutes
- Nettoyer des données sales (erreurs, valeurs manquantes)
- Migrer des données vers PostgreSQL

## Stack technique

| Technologie   | Rôle                        |
|---------------|-----------------------------|
| Python 3.11   | Langage principal           |
| Pandas        | Nettoyage et transformation |
| NumPy         | Calculs numériques          |
| SQLAlchemy    | Connexion à PostgreSQL      |
| psycopg2      | Driver PostgreSQL           |
| PostgreSQL 14 | Base de données cible       |

## Pipeline ETL
CSV (10k lignes) → Exploration → Nettoyage → Migration → PostgreSQL (10k lignes)


## Résultats

- 10 000 lignes traitées.
- 6 826 valeurs manquantes corrigées.
- Migration complète en moins de 5 secondes.
- 0 erreur résiduelle.

## Structure du projet

CAFE-MIGRATION/
├── data/
│ └── dirty_cafe_sales.csv
├── outputs/
│ └── donnees_propres.csv
├── scripts/
│ ├── 01_exploration.py
│ ├── 02_nettoyage.py
│ └── 03_migration_postgresql.py
├── sql/
│ └── queries.sql
├── requirements.txt
└── README.md

## Installation et exécution

```bash
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. Créer la base PostgreSQL
CREATE DATABASE migration_dirtycafe;

# 3. Lancer les scripts
python scripts/01_exploration.py
python scripts/02_nettoyage.py
python scripts/03_migration_postgresql.py

#Vérification
sql
SELECT COUNT(*) FROM ventes_cafe; -- Résultat: 10000

Compétences validées
✅ Extraction de données (CSV)

✅ Transformation et nettoyage (Pandas)

✅ Migration (PostgreSQL)

✅ Documentation technique

# Sources des données

Les données utilisées dans ce projet proviennent de Kaggle :

🔗 **Lien du dataset :** [Dirty Cafe Sales Dataset](https://www.kaggle.com/datasets/ahmedmohamed2003/cafe-sales-dirty-data-for-cleaning-training?resource=download)

# Auteur
Enzo HERNANDEZ
