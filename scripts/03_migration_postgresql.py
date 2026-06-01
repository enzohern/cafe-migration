import pandas as pd
from sqlalchemy import create_engine, text

print("MIGRATION POSTGRESQL - DIRTY CAFE")

# Configuration (CHANGEZ UNIQUEMENT LE MOT DE PASSE)
UTILISATEUR = "postgres"
MOT_DE_PASSE = "1234"  #  CHANGEZ ICI
BASE = "migration_dirtycafe"

# Charger les données
df = pd.read_csv('outputs/donnees_propres.csv')
print(f" {len(df)} lignes chargées")

# Renommer les colonnes (PostgreSQL n'accepte pas les espaces)
df.columns = df.columns.str.replace(' ', '_')

# Connexion à PostgreSQL
chaine = f"postgresql://{UTILISATEUR}:{MOT_DE_PASSE}@localhost:5432/{BASE}"
engine = create_engine(chaine)

# Importer les données (si la table existe, elle est remplacée)
df.to_sql('ventes_cafe', engine, if_exists='replace', index=False)
print(f" Données importées dans la table 'ventes_cafe'")

# Vérifier
with engine.connect() as conn:
    count = conn.execute(text("SELECT COUNT(*) FROM ventes_cafe")).fetchone()[0]
    print(f" Vérifié : {count} lignes dans PostgreSQL")

print(" MIGRATION TERMINÉE")