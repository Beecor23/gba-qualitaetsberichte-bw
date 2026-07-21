CREATE DATABASE gba_qualitaetsberichte CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE gba_qualitaetsberichte;

CREATE TABLE kliniken (
    klinik_id INT PRIMARY KEY,
    institutionskennzeichen_ik VARCHAR(20),
    klinikname VARCHAR(150) NOT NULL,
    ort VARCHAR(100),
    bundesland VARCHAR(50),
    traegerschaft VARCHAR(50),
    versorgungsstufe VARCHAR(50),
    universitaetsklinikum VARCHAR(5),
    schwerpunkt VARCHAR(150),
    berichtsjahr INT,
    anzahl_betten INT
) CHARACTER SET utf8mb4;

CREATE TABLE fachabteilungen (
    fachabteilung_id INT PRIMARY KEY,
    klinik_id INT NOT NULL,
    fachabteilung VARCHAR(150),
    fachabteilung_uebergeordnet VARCHAR(150),
    fachabteilung_uebergeordnet_normiert VARCHAR(100),
    fallzahl_vollstationaer INT DEFAULT 0,
    fallzahl_teilstationaer INT DEFAULT 0,
    FOREIGN KEY (klinik_id) REFERENCES kliniken(klinik_id)
) CHARACTER SET utf8mb4;