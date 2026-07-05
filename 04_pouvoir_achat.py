"""
Calcul du pouvoir d'achat réel du SMIC
On compare le SMIC "brut" (en euros courants) au SMIC "réel" (en euros constants),
c'est-à-dire déflaté par l'inflation, pour voir si le pouvoir d'achat a vraiment évolué.
"""
import pandas as pd
import matplotlib.pyplot as plt

# 1. Chargement des deux séries nettoyées
ipc = pd.read_csv("data/ipc_ensemble_clean.csv", parse_dates=["periode"])
smic = pd.read_csv("data/smic_net_clean.csv", parse_dates=["periode"])

# 2. Fusion sur la période commune (inner join = seulement les mois présents dans les deux fichiers)
df = pd.merge(smic, ipc, on="periode", how="inner")
print(f"Période commune : {df['periode'].min().date()} -> {df['periode'].max().date()}")
print(f"Nombre de mois  : {len(df)}\n")

# 3. Calcul du SMIC réel, exprimé en euros constants "base 2025"
#    Formule : SMIC réel = (SMIC nominal / Indice des prix) x 100
#    (rappel : l'indice IPC est en base 2025 = 100)
df["smic_reel"] = (df["smic_net"] / df["indice"]) * 100

# 4. Indexation à 100 au premier mois pour comparer les évolutions en %
#    (plus parlant que des euros bruts pour visualiser un "pouvoir d'achat relatif")
df["smic_net_indice"] = df["smic_net"] / df["smic_net"].iloc[0] * 100
df["smic_reel_indice"] = df["smic_reel"] / df["smic_reel"].iloc[0] * 100

# 5. Visualisation comparative
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(df["periode"], df["smic_net_indice"], label="SMIC net (euros courants)", color="#2ca02c", linewidth=1.8)
ax.plot(df["periode"], df["smic_reel_indice"], label="SMIC réel (pouvoir d'achat, déflaté de l'inflation)", color="#d62728", linewidth=1.8)
ax.axhline(100, color="grey", linestyle="--", linewidth=0.8)
ax.set_title(f"SMIC net vs SMIC réel (base 100 en {df['periode'].iloc[0].strftime('%m/%Y')})", fontsize=13, fontweight="bold")
ax.set_ylabel("Indice (base 100)")
ax.set_xlabel("Année")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("smic_pouvoir_achat.png", dpi=150)
print("Graphique sauvegardé : smic_pouvoir_achat.png")

# 6. Statistiques clés
hausse_nominale = (df["smic_net"].iloc[-1] / df["smic_net"].iloc[0] - 1) * 100
hausse_reelle = (df["smic_reel"].iloc[-1] / df["smic_reel"].iloc[0] - 1) * 100

print("\n--- Statistiques clés ---")
print(f"SMIC net en {df['periode'].iloc[0].strftime('%m/%Y')} : {df['smic_net'].iloc[0]:.2f} €")
print(f"SMIC net en {df['periode'].iloc[-1].strftime('%m/%Y')} : {df['smic_net'].iloc[-1]:.2f} €")
print(f"Hausse nominale (euros courants) : {hausse_nominale:.1f}%")
print(f"Hausse réelle (pouvoir d'achat)  : {hausse_reelle:.1f}%")

df.to_csv("data/smic_ipc_fusion.csv", index=False)
