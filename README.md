# ✈️ AI Travel Planner

An intelligent travel assistant that generates personalized itineraries, fetches live weather data, searches real-time flights using Amadeus API, and exports trip plans as downloadable PDFs — all through a modern Streamlit interface.

---

## 🚀 Project Status (Feb 2025)
The app is now functional end-to-end using real APIs and AI automation.

### ✔ Completed Features
- 🧠 **AI itinerary generation** using GPT-4.1
- 🌦 **Live weather integration** (OpenWeather API)
- ✈ **Real-time flight search** (Amadeus Flight Offers API, Sandbox)
- 📄 **PDF Export** of generated travel plan
- 📍 **City auto-detection** using geopy geocoding
- 💼 Customizable travel preferences (budget, style, days)
- 🖥 Clean UI with multi-tab navigation

---

## 💡 Tech Stack
| Layer | Technology |
|--------|-------------|
| Frontend | Streamlit |
| AI Model | OpenAI GPT-4.1 |
| Flights API | Amadeus (sandbox) |
| Weather API | OpenWeather |
| PDF Generator | ReportLab |
| Geo-coding | Nominatim / geopy |
| Deployment | Planned: Render / HuggingFace / Streamlit Cloud |

---

## ✨ Feature Breakdown
| Feature | Description |
|---------|------------|
| 🧠 AI Itinerary Builder | Creates multi-day travel plan with tips, cost and navigation support |
| 🌦 Real-time Weather | Uses actual weather forecasts in itinerary context |
| ✈ Flight Search | Finds cheapest flights with airlines, timing & duration |
| 📄 PDF Export | Download ready-to-share travel plan |
| 🎒 Trip Preferences | Duration, budget, and travel style options |
| 📍 Location Awareness | Auto city recognition via geolocation engine |
| 🖥 Streamlined UI | Tab-based layout for seamless user experience |

---

## 🖼 Screenshots & UI


| Overview | Itinerary | Flights |
|---------|-----------|----------|
| ![]([assets/screenshots](https://github.com/Decadent-tech/ai-travel-planner/blob/main/assests/screenshots/home.png) | ![]([assets/screenshots](https://github.com/Decadent-tech/ai-travel-planner/blob/main/assests/screenshots/itinerary.png) | ![]([assets/screenshots](https://github.com/Decadent-tech/ai-travel-planner/blob/main/assests/screenshots/flights.png) |

| Weather | PDF Export 
|----------|------------
| ![]([assets/screenshots](https://github.com/Decadent-tech/ai-travel-planner/blob/main/assests/screenshots/weather.png) | ![]([assets/screenshots](https://github.com/Decadent-tech/ai-travel-planner/blob/main/assests/screenshots/pdf.png) 

---

## 🎥 Demo Example
```
Destination: Miami
Days: 3
Budget: Medium
Style: Solo
Flights tried: BOM → DXB, JFK → LHR
```

---

## 🎯 Upcoming Features
- 🧾 Autocomplete airport selector
- 🎨 Modern UI flight cards
- 🗺 Route map view (Folium / Google Maps)
- 🏨 Hotel & activity booking integrations
- 🔊 Voice travel assistant
- 💾 Persistent user history & favorites

---

## 📐 Architecture (Planned diagram example)
```
User → Streamlit UI → OpenAI GPT-4.1
                        ↓
                Weather API → Display
                Amadeus API → Flight results
                PDF Engine   → Download
```

---

## 🏁 How to Run Locally
```bash
git clone <repo>
cd ai-travel-planner
pip install -r requirements.txt
streamlit run app.py
```

Create `.env` file:
```
OPENWEATHER_KEY=your_key
AMADEUS_CLIENT_ID=your_id
AMADEUS_CLIENT_SECRET=your_secret
OPENAI_API_KEY=your_key
```

---

## 📢 **AI Travel Planner** 🚀
This was a challenging yet exciting build combining **AI + real APIs + modern UI**.
Huge thanks to mentors, docs & experimentation 💪
Repo link below — feedback welcome!
https://github.com/Decadent-tech/ai-travel-planner
---

## 📄 License
MIT

---

👉 More upgrades coming soon. Stay tuned! ✨
