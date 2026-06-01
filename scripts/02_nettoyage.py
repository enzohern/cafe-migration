import pandas as pd
import numpy as np
import os

print("NETTOYAGE - DIRTY CAFE")

df = pd.read_csv('data/dirty_cafe_sales.csv')
print(f" Original: {len(df)} lignes")

df_propre = df.copy()

# 1. Produits
df_propre['Item'] = df_propre['Item'].replace(['ERROR', 'UNKNOWN'], 'PRODUIT_INCONNU')
df_propre['Item'] = df_propre['Item'].fillna('PRODUIT_INCONNU')

# 2. Quantite
df_propre['Quantity'] = pd.to_numeric(df_propre['Quantity'], errors='coerce')
mediane_q = df_propre['Quantity'].median()
df_propre['Quantity'] = df_propre['Quantity'].fillna(mediane_q).astype(int)

# 3. Prix
df_propre['Price Per Unit'] = pd.to_numeric(df_propre['Price Per Unit'], errors='coerce')
mediane_p = df_propre['Price Per Unit'].median()
df_propre['Price Per Unit'] = df_propre['Price Per Unit'].fillna(mediane_p)

# 4. Total (recalculer)
df_propre['Total Spent'] = df_propre['Quantity'] * df_propre['Price Per Unit']

# 5. Mode de paiement
df_propre['Payment Method'] = df_propre['Payment Method'].replace(['ERROR', 'UNKNOWN'], np.nan)
df_propre['Payment Method'] = df_propre['Payment Method'].fillna('NON_SPECIFIE')

# 6. Emplacement
df_propre['Location'] = df_propre['Location'].replace(['ERROR', 'UNKNOWN'], np.nan)
mode_loc = df_propre['Location'].mode()[0]
df_propre['Location'] = df_propre['Location'].fillna(mode_loc)

# 7. Date
df_propre['Transaction Date'] = pd.to_datetime(df_propre['Transaction Date'], errors='coerce')
df_propre['Transaction Date'] = df_propre['Transaction Date'].fillna(pd.Timestamp('2023-07-01'))

# Sauvegarder
os.makedirs('outputs', exist_ok=True)
df_propre.to_csv('outputs/donnees_propres.csv', index=False)

print(f" Propres: {len(df_propre)} lignes")
print(f" Sauvegarde: outputs/donnees_propres.csv")
print(" Pret pour PostgreSQL")