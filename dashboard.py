import streamlit as st
import sqlite3
import pandas as pd
import plotly.graph_objects as go
from datetime import date

st.title("🏃 Meine Garmin Gesundheitsdaten")

# Datenbankverbindung
from config import DB_PFAD
conn = sqlite3.connect(DB_PFAD)

# Daten laden
df_schlaf = pd.read_sql("SELECT * FROM schlaf", conn)
df_wellness = pd.read_sql("SELECT * FROM wellness", conn)
conn.close()

# Datum umwandeln
df_schlaf["calendarDate"] = pd.to_datetime(df_schlaf["calendarDate"])
df_wellness["calendarDate"] = pd.to_datetime(df_wellness["calendarDate"])

# Sekunden in Stunden
df_schlaf["tiefschlaf_h"] = df_schlaf["deepSleepSeconds"] / 3600
df_schlaf["leichtschlaf_h"] = df_schlaf["lightSleepSeconds"] / 3600
df_schlaf["rem_h"] = df_schlaf["remSleepSeconds"] / 3600
df_schlaf["wach_h"] = df_schlaf["awakeSleepSeconds"] / 3600

# Zeitraum auswählen
st.sidebar.header("Zeitraum auswählen")
min_datum = df_schlaf["calendarDate"].min().date()
max_datum = df_schlaf["calendarDate"].max().date()

start = st.sidebar.date_input("Von", min_datum, min_value=min_datum, max_value=max_datum)
ende = st.sidebar.date_input("Bis", max_datum, min_value=min_datum, max_value=max_datum)

# Daten filtern
schlaf = df_schlaf[(df_schlaf["calendarDate"] >= pd.Timestamp(start)) & (df_schlaf["calendarDate"] <= pd.Timestamp(ende))]
wellness = df_wellness[(df_wellness["calendarDate"] >= pd.Timestamp(start)) & (df_wellness["calendarDate"] <= pd.Timestamp(ende))]

# --- Schlafdiagramm ---
st.subheader("😴 Schlafphasen")
fig_schlaf = go.Figure()
fig_schlaf.add_trace(go.Bar(x=schlaf["calendarDate"], y=schlaf["tiefschlaf_h"], name="Tiefschlaf", marker_color="darkblue"))
fig_schlaf.add_trace(go.Bar(x=schlaf["calendarDate"], y=schlaf["leichtschlaf_h"], name="Leichtschlaf", marker_color="lightblue"))
fig_schlaf.add_trace(go.Bar(x=schlaf["calendarDate"], y=schlaf["rem_h"], name="REM", marker_color="purple"))
fig_schlaf.add_trace(go.Bar(x=schlaf["calendarDate"], y=schlaf["wach_h"], name="Wach", marker_color="red"))
fig_schlaf.update_layout(barmode="stack", xaxis_title="Datum", yaxis_title="Stunden")
st.plotly_chart(fig_schlaf, use_container_width=True)

# --- Herzfrequenz ---
st.subheader("❤️ Herzfrequenz")
fig_hf = go.Figure()
fig_hf.add_trace(go.Scatter(x=wellness["calendarDate"], y=wellness["restingHeartRate"], name="Ruhepuls", line=dict(color="blue")))
fig_hf.add_trace(go.Scatter(x=wellness["calendarDate"], y=wellness["maxHeartRate"], name="Max Puls", line=dict(color="red")))
fig_hf.update_layout(xaxis_title="Datum", yaxis_title="bpm")
st.plotly_chart(fig_hf, use_container_width=True)

# --- Schritte ---
st.subheader("👟 Schritte")
fig_schritte = go.Figure()
fig_schritte.add_trace(go.Bar(x=wellness["calendarDate"], y=wellness["totalSteps"], name="Schritte", marker_color="green"))
fig_schritte.add_shape(type="line", x0=wellness["calendarDate"].min(), x1=wellness["calendarDate"].max(), y0=7500, y1=7500, line=dict(color="red", dash="dash"))
fig_schritte.update_layout(xaxis_title="Datum", yaxis_title="Schritte")
st.plotly_chart(fig_schritte, use_container_width=True)

# --- Stress ---
st.subheader("🧠 Stresslevel")
fig_stress = go.Figure()
fig_stress.add_trace(go.Scatter(x=wellness["calendarDate"], y=wellness["avgStress"], name="Ø Stress", line=dict(color="orange")))
fig_stress.update_layout(xaxis_title="Datum", yaxis_title="Stress (0-100)")
st.plotly_chart(fig_stress, use_container_width=True)