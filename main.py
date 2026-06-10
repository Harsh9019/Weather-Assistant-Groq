import streamlit as st
from model import weather_agent

# --- Streamlit Page Config ---
st.set_page_config(
    page_title="🌤️ AI Weather Assistant",
    page_icon="🌍",
    layout="centered"
)

# --- Header ---
st.title("🌤️ AI Weather Assistant")
st.markdown("### Get real-time weather updates powered by **OpenWeatherMap + Groq AI** 🚀")

# --- Input ---
city = st.text_input("🏙️ Enter a city name", placeholder="e.g. London, Tokyo, New York")

# --- Button ---
if st.button("Get Forecast"):
    if city.strip():
        with st.spinner("Fetching weather... 🌍"):
            try:
                result = weather_agent.run_sync(city)
                st.success("✅ Weather data retrieved successfully!")
                st.markdown(f"### 📍 Forecast for **{city.capitalize()}**")
                st.info(result.output)
            except Exception as e:
                st.error(f"⚠️ Error: {e}")
    else:
        st.warning("⚠️ Please enter a city name.")

# --- Footer ---
st.markdown("---")
st.caption("Built with ❤️ using Streamlit, Groq, and OpenWeatherMap API.")
