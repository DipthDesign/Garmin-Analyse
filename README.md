# Garmin Gesundheits-Dashboard

Ein interaktives Dashboard zur Analyse von Garmin Smartwatch Gesundheitsdaten.

## Features

- Schlafphasen (Tiefschlaf, Leichtschlaf, REM, Wach)
- Herzfrequenz (Ruhe & Maximum)
- Schritte pro Tag mit Tagesziel
- Stresslevel
- Zeitraumfilter, Zoom & PNG-Export

## Technologien

- Python 3
- pandas – Datenverarbeitung
- SQLite – Datenbank
- Streamlit – Web-App
- Plotly – interaktive Diagramme

## Installation

1. Repository klonen:
```bash
   git clone https://github.com/DipthDesign/Garmin-Analyse.git
   cd Garmin-Analyse
```

2. Virtuelle Umgebung erstellen:
```bash
   python3 -m venv venv
   source venv/bin/activate
```

3. Abhängigkeiten installieren:
```bash
   pip install -r requirements.txt
```

4. Konfiguration anpassen:
```bash
   cp config.example.py config.py
   # config.py öffnen und Pfad zum Garmin-Export anpassen
```

5. Datenbank befüllen:
```bash
   python3 datenbank.py
```

6. Dashboard starten:
```bash
   python3 -m streamlit run dashboard.py
```

## Projektstruktur
```
Garmin-Analyse/
├── dashboard.py        # Streamlit Web-App
├── datenbank.py        # Daten einlesen & Datenbank befüllen
├── garminanalyse.py    # Statische Diagramme (matplotlib)
├── config.example.py   # Konfigurationsvorlage
├── requirements.txt    # Abhängigkeiten
└── README.md
```

## Voraussetzungen

- Garmin Connect Account
- Datenexport von connect.garmin.com
- Python 3.10+