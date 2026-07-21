import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("mysql+mysqlconnector://root:FCAFCBRCm1899!@localhost/gba_qualitaetsberichte")

# ---------------------------------------------------------
# 1. Fallzahl gesamt je Klinik (Basis-Check)
# ---------------------------------------------------------
q1 = pd.read_sql("""
    SELECT k.klinikname, k.versorgungsstufe,
           SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
           SUM(f.fallzahl_teilstationaer) AS fallzahl_teil
    FROM kliniken k
    JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
    GROUP BY k.klinik_id, k.klinikname, k.versorgungsstufe
    ORDER BY fallzahl_voll DESC
""", engine)
print("=== 1. Fallzahl je Klinik ===")
print(q1)

# ---------------------------------------------------------
# 2. Top-Fachabteilungen nach Fallvolumen (über alle Kliniken)
# ---------------------------------------------------------
q2 = pd.read_sql("""
    SELECT fachabteilung_uebergeordnet_normiert,
           SUM(fallzahl_vollstationaer) AS fallzahl_gesamt,
           COUNT(DISTINCT klinik_id) AS anzahl_kliniken
    FROM fachabteilungen
    GROUP BY fachabteilung_uebergeordnet_normiert
    ORDER BY fallzahl_gesamt DESC
""", engine)
print("\n=== 2. Top-Fachabteilungen (normiert) ===")
print(q2)

# ---------------------------------------------------------
# 3. Betten-Auslastung: Fallzahl pro Planbett je Klinik
# ---------------------------------------------------------
q3 = pd.read_sql("""
    SELECT k.klinikname, k.anzahl_betten,
           SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
           ROUND(SUM(f.fallzahl_vollstationaer) / k.anzahl_betten, 1) AS faelle_pro_bett
    FROM kliniken k
    JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
    WHERE k.anzahl_betten > 0
    GROUP BY k.klinik_id, k.klinikname, k.anzahl_betten
    ORDER BY faelle_pro_bett DESC
""", engine)
print("\n=== 3. Fälle pro Bett je Klinik ===")
print(q3)

# ---------------------------------------------------------
# 4. Uniklinika vs. Nicht-Uniklinika
# ---------------------------------------------------------
q4 = pd.read_sql("""
    SELECT k.universitaetsklinikum,
           COUNT(DISTINCT k.klinik_id) AS anzahl_kliniken,
           SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
           ROUND(AVG(k.anzahl_betten), 0) AS durchschnitt_betten
    FROM kliniken k
    JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
    GROUP BY k.universitaetsklinikum
""", engine)
print("\n=== 4. Uniklinika vs. Nicht-Uniklinika ===")
print(q4)

# ---------------------------------------------------------
# 5. Verhältnis voll-/teilstationär je Versorgungsstufe
# ---------------------------------------------------------
q5 = pd.read_sql("""
    SELECT k.versorgungsstufe,
           SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
           SUM(f.fallzahl_teilstationaer) AS fallzahl_teil,
           ROUND(SUM(f.fallzahl_teilstationaer) / NULLIF(SUM(f.fallzahl_vollstationaer), 0) * 100, 1) AS teilstationaer_anteil_pct
    FROM kliniken k
    JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
    GROUP BY k.versorgungsstufe
    ORDER BY fallzahl_voll DESC
""", engine)
print("\n=== 5. Voll-/teilstationär je Versorgungsstufe ===")
print(q5)
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# Chart 1: Top-Fachabteilungen nach Fallvolumen (Query 2)
# ---------------------------------------------------------
q2_top10 = q2[q2["fallzahl_gesamt"] > 0].head(10)

plt.figure(figsize=(10, 6))
plt.barh(q2_top10["fachabteilung_uebergeordnet_normiert"], q2_top10["fallzahl_gesamt"], color="#2b6cb0")
plt.xlabel("Fallzahl vollstationär")
plt.title("Top 10 Fachabteilungen nach Fallvolumen (20 Kliniken, Baden-Württemberg)")
plt.gca().invert_yaxis()  # größter Wert oben
for i, v in enumerate(q2_top10["fallzahl_gesamt"]):
    plt.text(v + 500, i, f"{int(v):,}", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("top10_fachabteilungen.png", dpi=150)
plt.show()

# ---------------------------------------------------------
# Chart 2: Uniklinika vs. Nicht-Uniklinika (Query 4)
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(10, 5))

axes[0].bar(q4["universitaetsklinikum"], q4["fallzahl_voll"], color=["#2b6cb0", "#a0aec0"])
axes[0].set_title("Fallzahl gesamt")
axes[0].set_ylabel("Fallzahl vollstationär")

axes[1].bar(q4["universitaetsklinikum"], q4["durchschnitt_betten"], color=["#2b6cb0", "#a0aec0"])
axes[1].set_title("Durchschnittliche Bettenzahl")
axes[1].set_ylabel("Betten")

fig.suptitle("Uniklinika vs. Nicht-Uniklinika")
plt.tight_layout()
plt.savefig("uni_vs_nichtuni.png", dpi=150)
plt.show()

# ---------------------------------------------------------
# Chart 3: Teilstationärer Anteil je Versorgungsstufe (Query 5)
# ---------------------------------------------------------
q5_sorted = q5.sort_values("teilstationaer_anteil_pct", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(q5_sorted["versorgungsstufe"], q5_sorted["teilstationaer_anteil_pct"], color="#2b6cb0")
plt.ylabel("Teilstationärer Anteil (%)")
plt.title("Teilstationärer Anteil je Versorgungsstufe")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("teilstationaer_anteil.png", dpi=150)
plt.show()