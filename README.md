# G-BA Qualitätsberichte – Analyse Baden-Württemberg (2024)

Analyse von 20 Krankenhäusern in Baden-Württemberg auf Basis der strukturierten Qualitätsberichte des G-BA (Gemeinsamer Bundesausschuss). Das Projekt umfasst die vollständige Pipeline von der Datenbereinigung über die relationale Modellierung in MySQL bis zur Auswertung und Visualisierung mit Python.

## Ziel des Projekts

Auswertung von Fallzahlen nach Fachabteilung, Versorgungsstufe und Trägerschaft, um strukturelle Unterschiede zwischen Krankenhäusern unterschiedlicher Größe und Versorgungsstufe sichtbar zu machen – als praktisches SQL/Python-Portfolio-Projekt im Bereich Gesundheitsmanagement.

## Datengrundlage

- **`kliniken`** – Stammdaten der 20 Häuser (Institutionskennzeichen, Ort, Trägerschaft, Versorgungsstufe, Bettenzahl, Universitätsklinikum ja/nein)
- **`fachabteilungen`** – 236 Fachabteilungs-Datensätze mit vollstationären und teilstationären Fallzahlen je Klinik

Beide Tabellen basieren auf den öffentlich zugänglichen strukturierten Qualitätsberichten der Krankenhäuser (Berichtsjahr 2024).

## Datenaufbereitung

Die Rohdaten aus den Qualitätsberichten enthielten mehrere typische Datenqualitätsprobleme, die vor der Analyse behoben wurden:

- **Encoding-Fehler**: Dateien lagen ursprünglich in ISO-8859-1 statt UTF-8 vor, wodurch Umlaute (`ß`) fehlerhaft dargestellt wurden
- **Doppelte Primärschlüssel**: eine fehlerhafte `fachabteilung_id` kollidierte mit einer bestehenden ID
- **Uneinheitliche Kategorien**: Tippfehler und unterschiedliche Schreibweisen derselben Fachrichtung (z. B. `anaesthesiologie` vs. `anaestheiologie`)
- **Normierung der Fachabteilungen**: Da einzelne Kliniken ihre Fachabteilungen unterschiedlich organisatorisch zusammenfassen (z. B. `herz_thorax_gefaesschirurgie`), wurde eine zusätzliche Spalte `fachabteilung_uebergeordnet_normiert` eingeführt, die auf eine kontrollierte Standardkategorie mappt – ohne die ursprüngliche, klinikeigene Bezeichnung zu verlieren

## Kernaussagen der Analyse

- **Innere Medizin dominiert** das Fallvolumen mit deutlichem Abstand (~97.000 Fälle über 15 von 20 Häusern), vor Gynäkologie und Orthopädie/Unfallchirurgie
- **Uniklinika unterscheiden sich strukturell**: ca. 4,6x mehr Betten im Schnitt, aber nur ca. 1,15x mehr Fälle als Nicht-Uniklinika – ein Hinweis auf komplexere Einzelfälle statt höheren Patientendurchsatz
- **Maximalversorger bieten deutlich mehr teilstationäre Versorgung** an (11,9 % Anteil) als alle anderen Versorgungsstufen (durchweg unter 1,1 %)

## Tech Stack

- **Python**: pandas, SQLAlchemy, matplotlib
- **Datenbank**: MySQL
- **Analyse/Dokumentation**: Jupyter Notebook

## Repo-Struktur

```
gba-qualitaetsberichte-bw/
├── data/
│   ├── kliniken.csv              # Stammdaten der 20 Kliniken
│   └── fachabteilungen.csv       # Fachabteilungen mit Fallzahlen
├── sql/
│   ├── create_tables.sql         # Tabellendefinitionen (DDL)
│   └── analyse_queries.sql       # Alle Analyse-Queries
├── notebooks/
│   └── analyse.ipynb             # Vollständige Analyse mit Charts
├── charts/
│   ├── top10_fachabteilungen.png
│   ├── uni_vs_nichtuni.png
│   └── teilstationaer_anteil.png
├── requirements.txt
└── README.md
```

## Setup / Reproduktion

1. Repository klonen:
   ```
   git clone https://github.com/DEIN_USERNAME/gba-qualitaetsberichte-bw.git
   cd gba-qualitaetsberichte-bw
   ```

2. Python-Abhängigkeiten installieren:
   ```
   pip install -r requirements.txt
   ```

3. MySQL-Datenbank anlegen und Tabellen erstellen:
   ```
   mysql -u root -p < sql/create_tables.sql
   ```

4. Daten importieren (CSV → MySQL) und Notebook `notebooks/analyse.ipynb` ausführen. Verbindungsdaten (Passwort, Host) in der Setup-Zelle des Notebooks entsprechend anpassen.

## Beispiel-Visualisierung

![Top 10 Fachabteilungen nach Fallvolumen](charts/top10_fachabteilungen.png)

## Datenquelle

Strukturierte Qualitätsberichte der Krankenhäuser, veröffentlicht über den G-BA (Gemeinsamer Bundesausschuss): https://www.g-ba.de
