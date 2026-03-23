from config import WELLNESS_PFAD, SCHLAF_PFAD, DB_PFAD
import sqlite3
import json
import glob
import pandas as pd

print("Datenbank wird vorbereitet...")


conn = sqlite3.connect(DB_PFAD)
print("Datenbank garmin.db erstellt!")


schlaf_pfad = SCHLAF_PFAD
alle_schlaf = []
for datei in glob.glob(schlaf_pfad + "*sleepData.json"):
    with open(datei, "r") as f:
        alle_schlaf.extend(json.load(f))

df_schlaf = pd.DataFrame(alle_schlaf)
df_schlaf = df_schlaf.drop_duplicates(subset="calendarDate")
df_schlaf = df_schlaf.sort_values("calendarDate").reset_index(drop=True)


df_schlaf = df_schlaf[["calendarDate", "deepSleepSeconds", "lightSleepSeconds", "remSleepSeconds", "awakeSleepSeconds"]]
df_schlaf.to_sql("schlaf", conn, if_exists="replace", index=False)
print(f"{len(df_schlaf)} Nächte in Tabelle 'schlaf' gespeichert")


wellness_pfad = WELLNESS_PFAD
alle_wellness = []
for datei in glob.glob(wellness_pfad + "UDSFile_*.json"):
    with open(datei, "r") as f:
        daten = json.load(f)
        if isinstance(daten, list):
            alle_wellness.extend(daten)
        else:
            alle_wellness.append(daten)

df_wellness = pd.DataFrame(alle_wellness)
df_wellness = df_wellness.drop_duplicates(subset="calendarDate")
df_wellness = df_wellness.sort_values("calendarDate").reset_index(drop=True)

df_wellness["avgStress"] = df_wellness["allDayStress"].apply(
    lambda x: x["aggregatorList"][0]["averageStressLevel"] if isinstance(x, dict) else None
)

df_wellness = df_wellness[["calendarDate", "restingHeartRate", "maxHeartRate", "minHeartRate", "totalSteps", "avgStress"]]
df_wellness.to_sql("wellness", conn, if_exists="replace", index=False)
print(f"{len(df_wellness)} Tage in Tabelle 'wellness' gespeichert")

conn.close()
print("\nDatenbank gespeichert als garmin.db")