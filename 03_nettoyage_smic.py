"""
Nettoyage des données INSEE - Montant mensuel net du SMIC
Source : série 000879878 - SMIC net 35h/semaine, après CSG/CRDS
"""
import pandas as pd

RAW_FILE = "data/serie_000879878_05072026.xlsx"
OUTPUT_FILE = "data/smic_net_clean.csv"

# 1. Lecture brute sans en-tête (4 lignes de métadonnées comme pour l'IPC)
df_raw = pd.read_excel(RAW_FILE, header=None)

# 2. On garde les lignes de données (à partir de la ligne 4) et les 2 colonnes utiles
df = df_raw.iloc[4:, [0, 1]].copy()
df.columns = ["periode", "smic_net"]

# 3. Conversion des types
df["smic_net"] = pd.to_numeric(df["smic_net"], errors="coerce")
df["periode"] = pd.to_datetime(df["periode"], format="%Y-%m")

# 4. Suppression des lignes vides éventuelles
df = df.dropna(subset=["smic_net"]).reset_index(drop=True)

# 5. Tri chronologique (le fichier source est en ordre inversé, récent -> ancien)
df = df.sort_values("periode").reset_index(drop=True)

print(f"Période couverte : {df['periode'].min().date()} -> {df['periode'].max().date()}")
print(f"Nombre de mois   : {len(df)}")
print(df.head())
print(df.tail())

df.to_csv(OUTPUT_FILE, index=False)
print(f"\nFichier nettoyé sauvegardé : {OUTPUT_FILE}")
