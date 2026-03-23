from config import WELLNESS_PFAD, SCHLAF_PFAD
import json
import pandas as pd
import glob

dateipfad = SCHLAF_PFAD

alle_dateien = glob.glob(dateipfad + "*sleepData.json")
print(f"{len(alle_dateien)} Dateien gefunden:")
for d in alle_dateien:
    print(d)

alle_daten = []
for datei in alle_dateien:
    with open(datei, "r") as f:
        daten = json.load(f)
        alle_daten.extend(daten)

df = pd.DataFrame(alle_daten)
df = df.drop_duplicates(subset="calendarDate")
df = df.sort_values("calendarDate").reset_index(drop=True)

print(f"\n{len(df)} Nächte insgesamt geladen")
df["tiefschlaf_h"] = df["deepSleepSeconds"] / 3600
df["leichtschlaf_h"] = df["lightSleepSeconds"] / 3600
df["rem_h"] = df["remSleepSeconds"] / 3600
df["wach_h"] = df["awakeSleepSeconds"] / 3600
df["calendarDate"] = pd.to_datetime(df["calendarDate"])
print(df[["calendarDate", "tiefschlaf_h", "leichtschlaf_h", "rem_h", "wach_h"]].head(10))
import matplotlib.pyplot as plt
# print("Diagramm gespeichert")
print(df[["tiefschlaf_h", "leichtschlaf_h", "rem_h"]].mean())
df["gesamt_h"] = df["tiefschlaf_h"] + df["leichtschlaf_h"] + df["rem_h"]

wellness_pfad = WELLNESS_PFAD

wellness_dateien = glob.glob(wellness_pfad + "UDSFile_*.json")
print(f"\n{len(wellness_dateien)} Wellness-Dateien gefunden")

wellness_daten = []
for datei in wellness_dateien:
    with open(datei, "r") as f:
        daten = json.load(f)
        if isinstance(daten, list):
            wellness_daten.extend(daten)
        else:
            wellness_daten.append(daten)

dfw = pd.DataFrame(wellness_daten)
dfw = dfw.drop_duplicates(subset="calendarDate")
dfw = dfw.sort_values("calendarDate").reset_index(drop=True)
dfw["calendarDate"] = pd.to_datetime(dfw["calendarDate"])

print(f"{len(dfw)} Tage Wellness-Daten geladen")
print(dfw[["calendarDate", "restingHeartRate", "totalSteps", "minHeartRate", "maxHeartRate"]].head(5))

fig, axes = plt.subplots(4, 1, figsize=(14, 20), sharex=True)

# 1. Schlafphasen
axes[0].bar(df["calendarDate"], df["tiefschlaf_h"], label="Tiefschlaf", color="darkblue")
axes[0].bar(df["calendarDate"], df["leichtschlaf_h"], bottom=df["tiefschlaf_h"], label="Leichtschlaf", color="lightblue")
axes[0].bar(df["calendarDate"], df["rem_h"], bottom=df["tiefschlaf_h"] + df["leichtschlaf_h"], label="REM", color="purple")
axes[0].bar(df["calendarDate"], df["wach_h"], bottom=df["tiefschlaf_h"] + df["leichtschlaf_h"] + df["rem_h"], label="Wach", color="red")
axes[0].set_title("Schlafphasen")
axes[0].set_ylabel("Stunden")
axes[0].legend(loc="upper right")

# 2. Herzfrequenz
axes[1].plot(dfw["calendarDate"], dfw["restingHeartRate"], label="Ruhepuls", color="blue")
axes[1].plot(dfw["calendarDate"], dfw["maxHeartRate"], label="Max Puls", color="red", alpha=0.5)
axes[1].set_title("Herzfrequenz")
axes[1].set_ylabel("bpm")
axes[1].legend(loc="upper right")

# 3. Schritte
axes[2].bar(dfw["calendarDate"], dfw["totalSteps"], label="Schritte", color="green", alpha=0.7)
axes[2].axhline(y=7500, color="red", linestyle="--", label="Tagesziel (7500)")
axes[2].set_title("Schritte pro Tag")
axes[2].set_ylabel("Schritte")
axes[2].legend(loc="upper right")

# 4. Stress
dfw["avgStress"] = dfw["allDayStress"].apply(
    lambda x: x["aggregatorList"][0]["averageStressLevel"] if isinstance(x, dict) else None
)
axes[3].plot(dfw["calendarDate"], dfw["avgStress"], label="Ø Stresslevel", color="orange")
axes[3].set_title("Stresslevel")
axes[3].set_ylabel("Stress (0-100)")
axes[3].legend(loc="upper right")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("gesundheitsanalyse.png")
print("Diagramm gespeichert!")