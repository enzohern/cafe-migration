"""
EXPLORATION DES DONNÉES 
"""

import pandas as pd


print("EXPLORATION DES DONNÉES - DIRTY CAFE")


# 1. Charger les données
df = pd.read_csv('data/dirty_cafe_sales.csv')
print(f"\n DIMENSIONS : {df.shape[0]} lignes × {df.shape[1]} colonnes")

# 2. Quelles colonnes ai-je ?
print("\n COLONNES :")
print(df.columns.tolist())

# 3. Quels sont les types de données de chaque colonne ?
print("\n TYPES DE DONNÉES :")
print(df.dtypes)

# 4. Voir un échantillon (pour voir des exemples réels)
print("\n ÉCHANTILLON DE 5 LIGNES :")
print(df.head())

# 5. Voir un échantillon de la fin (au cas où il y aurait des surprises)
print("\n DERNIÈRES 5 LIGNES :")
print(df.tail())

# 6. Statistiques des colonnes numériques (seulement celles que pandas détecte comme nombres)
print("\n STATISTIQUES DE BASE (colonnes numériques) :")
print(df.describe())

# 7. Pour CHAQUE colonne, voir quelles valeurs uniques elle contient
print("\n VALEURS UNIQUES PAR COLONNE :")

for colonne in df.columns:
    print(f"\n {colonne}:")
    
    # Nombre de valeurs uniques
    n_unique = df[colonne].nunique()
    print(f"   • {n_unique} valeurs différentes")
    
    # Afficher quelques exemples
    valeurs = df[colonne].dropna().unique()
    
    if len(valeurs) > 10:
        print(f"   • Exemples : {valeurs[:5]} ... (et {len(valeurs)-5} de plus)")
    else:
        print(f"   • Valeurs : {valeurs}")
    
    # Détecter si une colonne semble numérique mais contient du texte
    if df[colonne].dtype == 'object':
        # Essayer de convertir en nombre
        numeriques = pd.to_numeric(df[colonne], errors='coerce')
        non_numeriques = numeriques.isna().sum() - df[colonne].isna().sum()
        if non_numeriques > 0:
            non_numeriques_exemples = df[colonne][numeriques.isna() & df[colonne].notna()].unique()[:3]
            print(f"    {non_numeriques} valeurs NON numériques (ex : {non_numeriques_exemples})")

# 8. Valeurs vides (NaN)
print(" VALEURS VIDES (NaN) :")

for colonne in df.columns:
    vides = df[colonne].isna().sum()
    if vides > 0:
        print(f"    {colonne} : {vides} vides ({vides/len(df)*100:.1f}%)")

# 9. Résumé général
print(" RÉSUMÉ DE CE QUE JE VOIS :")

print(f"• Total lignes : {len(df)}")
print(f"• Total colonnes : {len(df.columns)}")
print(f"• Colonnes numériques : {df.select_dtypes(include=['number']).shape[1]}")
print(f"• Colonnes de texte : {df.select_dtypes(include=['object']).shape[1]}")
print(f"• Cellules vides totales : {df.isnull().sum().sum()}")

print("\n EXPLORATION TERMINÉE")