import streamlit as st
import random
import time

st.set_page_config(page_title="Health Monitoring Portal")

st.title("🩺 Patient Health Monitoring Portal")
st.write("Live patient vitals (simulation)")

placeholder = st.empty()

while True:
    with placeholder.container():
        hr = random.randint(60, 100)
        temp = round(random.uniform(36.5, 39.0), 1)
        bp_sys = random.randint(110, 130)
        bp_dia = random.randint(70, 90)
        stress = random.choice(["Low", "Medium", "High"])

        col1, col2 = st.columns(2)

        col1.metric("❤️ Heart Rate (BPM)", hr)
        col2.metric("🌡️ Temperature (°C)", temp)

        col1.metric("🩸 Blood Pressure", f"{bp_sys}/{bp_dia}")
        col2.metric("🧠 Stress Level", stress)

    time.sleep(2)
