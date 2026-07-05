"""
Nettoyage des données INSEE - Indice des prix à la consommation (IPC)
Source : série 011814131 - Ensemble des ménages - France - Ensemble CVS - Base 2025
"""
import pandas as pd

RAW_FILE = "data/serie_011814131_rev_04072026.xlsx"
OUTPUT_FILE = "data/ipc_ensemble_clean.csv"

# 1. Lecture brute sans en-tête (le fichier INSEE a des métadonnées sur les 4 premières lignes)
df_raw = pd.read_excel(RAW_FILE, header=None)

# 2. On ne garde que les colonnes utiles : Période (col 0) et valeur la plus à jour (col 1)
df = df_raw.iloc[4:, [0, 1]].copy()
df.columns = ["periode", "indice"]

# 3. Nettoyage des valeurs
#    - Les valeurs non encore publiées sont marquées "(O)" -> on les transforme en NaN
#    - Le reste est déjà numérique dans ce fichier (pas de virgule à gérer ici)
df["indice"] = pd.to_numeric(df["indice"], errors="coerce")

# 4. Conversion de la période en vraie date (premier jour du mois)
df["periode"] = pd.to_datetime(df["periode"], format="%Y-%m")

# 5. On supprime les lignes sans valeur (mois pas encore publiés)
df = df.dropna(subset=["indice"]).reset_index(drop=True)

# 6. Tri chronologique (sécurité)
df = df.sort_values("periode").reset_index(drop=True)

print(f"Période couverte : {df['periode'].min().date()} -> {df['periode'].max().date()}")
print(f"Nombre de mois   : {len(df)}")
print(df.head())
print(df.tail())

df.to_csv(OUTPUT_FILE, index=False)
print(f"\nFichier nettoyé sauvegardé : {OUTPUT_FILE}")
