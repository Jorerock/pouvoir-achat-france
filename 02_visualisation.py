"""
Visualisation de l'évolution de l'IPC (Indice des Prix à la Consommation)
France - Ensemble des ménages - Base 2025 - 1996 à 2026
"""
import pandas as pd
import matplotlib.pyplot as plt

# 1. Chargement des données nettoyées
df = pd.read_csv("data/ipc_ensemble_clean.csv", parse_dates=["periode"])

# 2. Calcul de l'inflation annuelle glissante (%) pour une lecture complémentaire
df["inflation_annuelle"] = df["indice"].pct_change(periods=12) * 100

# 3. Figure avec deux graphiques : indice brut + inflation annuelle
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Graphique 1 : évolution de l'indice
ax1.plot(df["periode"], df["indice"], color="#1f77b4", linewidth=1.5)
ax1.set_title("Évolution de l'Indice des Prix à la Consommation (Base 2025 = 100)", fontsize=13, fontweight="bold")
ax1.set_ylabel("Indice IPC")
ax1.axhline(100, color="grey", linestyle="--", linewidth=0.8, label="Base 2025 = 100")
ax1.legend()
ax1.grid(alpha=0.3)

# Graphique 2 : inflation annuelle en %
ax2.plot(df["periode"], df["inflation_annuelle"], color="#d62728", linewidth=1.2)
ax2.axhline(0, color="black", linewidth=0.8)
ax2.set_title("Taux d'inflation annuel glissant (%)", fontsize=13, fontweight="bold")
ax2.set_ylabel("Inflation (%)")
ax2.set_xlabel("Année")
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("ipc_evolution.png", dpi=150)
print("Graphique sauvegardé : ipc_evolution.png")

# 4. Quelques statistiques clés pour le rapport
print("\n--- Statistiques clés ---")
print(f"Indice en {df['periode'].iloc[0].year} : {df['indice'].iloc[0]:.2f}")
print(f"Indice en {df['periode'].iloc[-1].year} : {df['indice'].iloc[-1]:.2f}")
hausse_totale = (df["indice"].iloc[-1] / df["indice"].iloc[0] - 1) * 100
print(f"Hausse cumulée des prix depuis {df['periode'].iloc[0].year} : {hausse_totale:.1f}%")
print(f"Inflation annuelle max : {df['inflation_annuelle'].max():.2f}% (en {df.loc[df['inflation_annuelle'].idxmax(), 'periode'].strftime('%Y-%m')})")
