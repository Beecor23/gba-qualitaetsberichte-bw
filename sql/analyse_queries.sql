-- 1. Fallzahl gesamt je Klinik
SELECT k.klinikname, k.versorgungsstufe,
       SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
       SUM(f.fallzahl_teilstationaer) AS fallzahl_teil
FROM kliniken k
JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
GROUP BY k.klinik_id, k.klinikname, k.versorgungsstufe
ORDER BY fallzahl_voll DESC;

-- 2. Top-Fachabteilungen nach Fallvolumen (über alle Kliniken)
SELECT fachabteilung_uebergeordnet_normiert,
       SUM(fallzahl_vollstationaer) AS fallzahl_gesamt,
       COUNT(DISTINCT klinik_id) AS anzahl_kliniken
FROM fachabteilungen
GROUP BY fachabteilung_uebergeordnet_normiert
ORDER BY fallzahl_gesamt DESC;

-- 3. Betten-Auslastung: Fallzahl pro Planbett je Klinik
SELECT k.klinikname, k.anzahl_betten,
       SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
       ROUND(SUM(f.fallzahl_vollstationaer) / k.anzahl_betten, 1) AS faelle_pro_bett
FROM kliniken k
JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
WHERE k.anzahl_betten > 0
GROUP BY k.klinik_id, k.klinikname, k.anzahl_betten
ORDER BY faelle_pro_bett DESC;

-- 4. Uniklinika vs. Nicht-Uniklinika
SELECT k.universitaetsklinikum,
       COUNT(DISTINCT k.klinik_id) AS anzahl_kliniken,
       SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
       ROUND(AVG(k.anzahl_betten), 0) AS durchschnitt_betten
FROM kliniken k
JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
GROUP BY k.universitaetsklinikum;

-- 5. Verhältnis voll-/teilstationär je Versorgungsstufe
SELECT k.versorgungsstufe,
       SUM(f.fallzahl_vollstationaer) AS fallzahl_voll,
       SUM(f.fallzahl_teilstationaer) AS fallzahl_teil,
       ROUND(SUM(f.fallzahl_teilstationaer) / NULLIF(SUM(f.fallzahl_vollstationaer), 0) * 100, 1) AS teilstationaer_anteil_pct
FROM kliniken k
JOIN fachabteilungen f ON k.klinik_id = f.klinik_id
GROUP BY k.versorgungsstufe
ORDER BY fallzahl_voll DESC;