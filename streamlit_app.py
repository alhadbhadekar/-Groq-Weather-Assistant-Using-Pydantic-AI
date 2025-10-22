import os
import requests
import streamlit as st
from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from pydantic_ai.settings import ModelSettings
import time

# ==============================
# 🔧 LOAD ENVIRONMENT VARIABLES
# ==============================
# This app requires .env with OPENWEATHER_API_KEY and GROQ_API_KEY
load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Set GROQ_API_KEY for pydantic-ai and check for keys
if GROQ_API_KEY:
    os.environ["GROQ_API_KEY"] = GROQ_API_KEY
else:
    st.error("GROQ_API_KEY not found. Please check your .env file.")
    st.stop()

if not OPENWEATHER_API_KEY:
    st.error("OPENWEATHER_API_KEY not found. Please check your .env file.")
    st.stop()


# ==============================
# 🌦️ WEATHER FETCH FUNCTION
# ==============================
def get_weather_data(city: str) -> dict:
    """Fetch weather data for a given city from OpenWeatherMap API with retry logic."""
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric"}

    for attempt in range(3):
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status() # Raise exception for 4xx or 5xx status codes
            data = response.json()
            
            # OpenWeatherMap returns code 404 in the JSON body if the city is not found
            if data.get("cod") == "404":
                 raise ValueError(f"City '{city}' not found. Please check the spelling.")
                 
            return data
        except requests.exceptions.HTTPError as e:
            # Handle 404 specifically if it comes as an HTTPError
            if response.status_code == 404:
                raise ValueError(f"City '{city}' not found. Please check the spelling.")
            st.warning(f"HTTP Error on attempt {attempt + 1}: {e}")
            time.sleep(2)
        except requests.exceptions.RequestException as e:
            st.warning(f"Request Error on attempt {attempt + 1}: {e}")
            time.sleep(2)
        
    raise ConnectionError(f"Failed to fetch weather data for {city} after 3 attempts.")


# ==============================
# 🤖 Pydantic AI Agent Definition
# ==============================
class WeatherOutput(BaseModel):
    """Structured output for the weather forecast."""
    location: str
    description: str
    temperature_celsius: float

weather_agent = Agent(
    model="groq:llama-3.1-8b-instant",
    model_settings=ModelSettings(temperature=0.2),
    output_type=str,
    system_prompt=(
        "You are a helpful, enthusiastic, and concise weather assistant. "
        "Your goal is to use the 'get_weather_forecast' tool to find the current weather conditions for any city the user asks about, and then synthesize that information into a clean, friendly, and easy-to-read response. "
        "Only respond with the summary of the weather. Do not output JSON or internal tool data."
    )
)

@weather_agent.tool
def get_weather_forecast(ctx: RunContext, city: str) -> WeatherOutput:
    """
    Tool to get the current weather conditions for a specific city.
    Call this tool only once per user query, using the detected city name.
    """
    # This function is called by the LLM
    return get_weather_data(city)


# ==============================
# 🎨 STREAMLIT UI
# ==============================
st.set_page_config(page_title="🌤️ Groq Weather Assistant Using Pydantic AI", page_icon="🌦️", layout="centered")

st.markdown(
    "<div style='text-align:center; padding: 20px 0;'>"
    "<h1 style='color:#1E90FF; font-weight:700;'>🌤️ Groq Weather Assistant</h1>"
    "<p style='color:#555; font-size: 1.1em;'>Ask about the weather in any city using the power of **Groq** and **Pydantic-AI**.</p>"
    "</div>",
    unsafe_allow_html=True
)

# Input area
user_input = st.text_input(
    "Ask about the weather:",
    placeholder="e.g. What's the current temperature in Tokyo?",
    key="user_query"
)

# Button with a slight style improvement
if st.button("Get Weather 🚀", use_container_width=True):
    if user_input:
        with st.spinner("🧠 Groq is thinking and checking the weather..."):
            try:
                # Run the agent synchronously
                response = weather_agent.run_sync(user_input)
                
                # Display response
                st.markdown("---")
                st.info("✅ **AI Weather Report**")
                st.markdown(f"**Query:** *{user_input}*")
                st.success(f"**Response:** {response.output}")

            except (ConnectionError, ValueError) as e:
                # Handle specific weather fetch errors
                st.error(f"Weather Fetch Error: {e}")
            except Exception as e:
                # Catch general errors (AI agent or Groq API issues)
                st.error(f"An unexpected error occurred with the AI agent. Error details: {e}")
    else:
        st.warning("Please enter a question or city name to get a forecast.")

# Sidebar for attribution
st.sidebar.markdown(
    """
    ---
    ## Author & Tech Stack
    This application uses:
    - **Groq:** For the fast LLM (llama-3.1-8b-instant).
    - **Pydantic-AI:** For Agent creation and robust tool-calling.
    - **OpenWeatherMap:** For weather data.
    
    Author: **Alhad Bhadekar**
    [LinkedIn](https://www.linkedin.com/in/alhadb/)
    """
)
