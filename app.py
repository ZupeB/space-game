import streamlit as st
import random
import time

# --- DATA ---
DESTINATIONS = {
    "The Moon": 384400,
    "Mars": 225000000,
    "Venus": 41000000,
    "Jupiter": 778000000,
    "Saturn": 1434000000,
    "Pluto": 5000000000
}

SPACECRAFT = {
    "Chemical Rocket (Current Tech)": 39000,
    "Nuclear Thermal Rocket (Near Future)": 100000,
    "Fusion Drive (Sci-Fi)": 5000000,
    "Warp Drive (Faster than Light)": 1079252848 # km/h
}

EVENTS = [
    {"msg": "Clear space weather ahead. Smooth sailing!", "mod": 1.0},
    {"msg": "⚠️ Solar flare detected! Rerouting, adding time to journey...", "mod": 1.15},
    {"msg": "✨ Caught a gravitational slingshot! Gaining speed.", "mod": 0.85},
    {"msg": "⚠️ Micro-meteoroid impact. Diverting power to shields, slowing down.", "mod": 1.2}
]

# --- UI SETUP ---
st.set_page_config(page_title="Interplanetary Express", page_icon="🚀", layout="centered")
st.title("🚀 Interplanetary Express")
st.write("Plan your voyage across the solar system, Commander!")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Destination")
    target = st.selectbox("Select a celestial body:", list(DESTINATIONS.keys()))
    distance = DESTINATIONS[target]
    st.info(f"Distance from Earth: {distance:,} km")

with col2:
    st.subheader("2. Vessel")
    ship = st.selectbox("Select your spacecraft:", list(SPACECRAFT.keys()))
    speed = SPACECRAFT[ship]
    st.info(f"Cruising Speed: {speed:,} km/h")

st.divider()

# --- GAME LOGIC ---
if st.button("🚀 LAUNCH MISSION", use_container_width=True):
    
    base_hours = distance / speed
    base_days = base_hours / 24
    
    with st.spinner("Calculating trajectory and initiating launch sequence..."):
        time.sleep(1.5) # Simulating dramatic computer calculations
        
        # Trigger random event
        event = random.choice(EVENTS)
        actual_days = base_days * event["mod"]
        
        st.success("Mission Calculations Complete!")
        st.warning(f"**SPACE WEATHER UPDATE:** {event['msg']}")
        
        st.subheader("Mission Report")
        
        # Display the final time dynamically
        if actual_days < 1:
            st.metric("Estimated Time of Arrival (ETA)", f"{actual_days * 24:.2f} Hours")
        elif actual_days > 365:
            st.metric("Estimated Time of Arrival (ETA)", f"{actual_days / 365:.2f} Years")
        else:
            st.metric("Estimated Time of Arrival (ETA)", f"{actual_days:.2f} Days")
        
        # Visual flair
        st.progress(100, text="Trajectory Locked.")
        st.balloons()