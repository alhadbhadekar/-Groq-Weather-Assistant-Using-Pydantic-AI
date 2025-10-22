# 🌤️ Groq Weather Assistant Using Pydantic AI

An interactive weather assistant built with **Streamlit**, **Groq LLM**, and **Pydantic-AI**. This app lets users ask natural language questions about the weather in any city, fetches real-time data from **OpenWeatherMap**, and returns a concise AI-generated weather summary.

---

## 🚀 Features

* 🌎 **Ask Any City** — Get real-time weather data for any city worldwide.
* ⚡ **Groq + Pydantic-AI** — Uses `llama-3.1-8b-instant` via **Groq API** for lightning-fast inference.
* 🌡️ **OpenWeatherMap Integration** — Fetches accurate temperature and condition data using OpenWeather’s public API.
* 🔁 **Retry Logic** — Built-in retry mechanism to handle temporary network or API errors gracefully.
* 🎨 **Streamlit UI** — Clean, modern, and responsive web interface.

---

## 🧩 Tech Stack

| Component                       | Purpose                                             |
| ------------------------------- | --------------------------------------------------- |
| **Streamlit**                   | UI and app framework                                |
| **Groq (Llama-3.1-8b-instant)** | LLM inference for natural language responses        |
| **Pydantic-AI**                 | Simplifies tool usage and structured AI interaction |
| **OpenWeatherMap API**          | Provides weather data                               |
| **dotenv**                      | Loads API keys from environment variables           |
| **Requests**                    | Handles REST API calls with retry logic             |

---

## 🗂️ Project Structure

```
📦 groq_weather_assistant
 ┣ 📜 app.py                # Main Streamlit app
 ┣ 📄 .env                  # API keys for Groq and OpenWeather
 ┣ 📜 requirements.txt      # Python dependencies
 ┗ 📄 README.md             # Documentation (this file)
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/groq-weather-assistant.git
   cd groq-weather-assistant
   ```

2. **Create and activate a virtual environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate     # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your environment variables**
   Create a `.env` file in the project root:

   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   OPENWEATHER_API_KEY=your_openweather_api_key_here
   ```

5. **Run the Streamlit app**

   ```bash
   streamlit run app.py
   ```

6. Open the app in your browser at:

   ```
   http://localhost:8501
   ```

---

## 🧠 How It Works

1. **User Input** → The user asks a weather-related question like:

   > “What’s the temperature in Paris?”

2. **Groq Agent** → The question is sent to the **Pydantic-AI Agent**, powered by **Groq’s Llama-3.1-8b-instant**.

3. **Weather Tool** → The agent automatically calls the `get_weather_forecast()` tool, which fetches weather data from the **OpenWeatherMap API**.

4. **Data Processing** → Data is cleaned and structured using the `WeatherOutput` Pydantic model.

5. **AI Response** → The agent synthesizes a natural, user-friendly summary:

   > “Currently in Paris, it’s 18°C with clear skies and light winds.”

---

## 📦 Example Output

**Query:**

> “What’s the weather like in Tokyo?”

**Response:**

> “It’s currently 25°C in Tokyo with scattered clouds and mild humidity.”

---

## 🧰 Error Handling

* ✅ **Missing API Keys** → The app stops gracefully and displays a warning.
* 🔁 **Retry Logic** → Automatic retries for transient API or connection errors.
* ⚠️ **City Not Found** → Clear user-friendly message if an invalid city name is entered.

---

## 👨‍💻 Author

**Alhad Bhadekar**
💼 [LinkedIn](https://www.linkedin.com/in/alhadb/)
🧠 Developed Just For Fun ❤️

---

## 🪶 License

This project is released under the **MIT License** — feel free to modify and use it for your own learning or experiments.
