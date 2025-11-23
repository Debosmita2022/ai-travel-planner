import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
import requests
from geopy.geocoders import Nominatim
import os

# Load environment variables
load_dotenv()
client = OpenAI()


# --------------------- PDF CREATION ---------------------
def create_pdf(itinerary_text):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    text = pdf.beginText(40, height - 40)
    text.setFont("Helvetica", 12)

    for line in itinerary_text.split("\n"):
        text.textLine(line)

    pdf.drawText(text)
    pdf.save()
    buffer.seek(0)
    return buffer


# --------------------- WEATHER API ---------------------
def get_weather(destination):
    api_key = os.getenv("OPENWEATHER_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={destination}&appid={api_key}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        weather = response.json()
        temp = weather["main"]["temp"]
        desc = weather["weather"][0]["description"].title()
        humidity = weather["main"]["humidity"]
        wind = weather["wind"]["speed"]
        return f"**Weather in {destination}:** {desc}, {temp}°C, Humidity {humidity}%, Wind {wind} m/s"
    else:
        return "Weather unavailable for this location."


def get_city_from_location(location):
    geolocator = Nominatim(user_agent="travel_agent_project")
    result = geolocator.geocode(location, exactly_one=True)
    if result:
        return result.address.split(",")[0]
    return None


# --------------------- AMADEUS API ---------------------
def get_amadeus_token():
    url = "https://test.api.amadeus.com/v1/security/oauth2/token"
    data = {
        "grant_type": "client_credentials",
        "client_id": os.getenv("AMADEUS_CLIENT_ID"),
        "client_secret": os.getenv("AMADEUS_CLIENT_SECRET")
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    resp = requests.post(url, data=data, headers=headers)
    resp.raise_for_status()
    return resp.json()["access_token"]


def search_flights_amadeus(origin_code, dest_code, depart_date, adults=1, max_results=5):
    token = get_amadeus_token()
    url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
    params = {
        "originLocationCode": origin_code,
        "destinationLocationCode": dest_code,
        "departureDate": depart_date.isoformat(),
        "adults": adults,
        "max": max_results
    }
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    resp = requests.get(url, params=params, headers=headers)
    resp.raise_for_status()
    return resp.json()["data"]


# --------------------- STREAMLIT UI ---------------------
st.set_page_config(page_title="AI Travel Planner", page_icon="✈️", layout="wide")
st.title("✈️ AI Travel Planner")
st.write("Plan your perfect trip using AI. Just enter your travel details below!")

with st.container():
    col1, col2, col3, col4 = st.columns(4)
    destination = col1.text_input("Destination")
    days = col2.number_input("Trip duration (days)", min_value=1, max_value=30)
    budget = col3.selectbox("Budget range", ["Low", "Medium", "High"])
    style = col4.selectbox("Travel Style", ["Solo", "Family", "Adventure", "Luxury"])


# --------------------- TABS ---------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📝 Itinerary", "🌦 Weather", "✈ Flights", "📍 Details", "📄 Export PDF"])


# ---------- Itinerary Generation ----------
if st.button("Generate Itinerary"):
    if destination:
        with st.spinner("Crafting your travel plan..."):
            city = get_city_from_location(destination)
            weather_info = get_weather(city) if city else "Weather unavailable"

            prompt = f"""
            Plan a detailed {days}-day travel itinerary for {destination}.
            Budget: {budget}. Style: {style}.
            Use this real weather info in planning: {weather_info}.
            Include day-wise plan, costs, food, transport and safety tips.
            """

            response = client.chat.completions.create(
                model="gpt-4.1",
                messages=[{"role": "user", "content": prompt}]
            )

            itinerary = response.choices[0].message.content

            with tab1:
                st.subheader("📝 Generated Itinerary")
                st.markdown(itinerary)

            with tab2:
                st.subheader("🌦 Current Weather")
                st.markdown(weather_info)

            with tab4:
                st.subheader("📍 Travel Inputs")
                st.write(f"Destination: **{destination}**")
                st.write(f"Days: **{days}**")
                st.write(f"Budget: **{budget}**")
                st.write(f"Travel style: **{style}**")

            with tab5:
                pdf_buffer = create_pdf(itinerary)
                st.download_button(
                    label="📥 Download Itinerary PDF",
                    data=pdf_buffer,
                    file_name=f"{destination}_itinerary.pdf",
                    mime="application/pdf"
                )
    else:
        st.error("Enter a destination to continue.")


# ---------- FLIGHT SEARCH TAB (OUTSIDE BUTTON) ----------
with tab3:
    st.subheader("✈ Flight Search")
    colA, colB = st.columns(2)
    origin = colA.text_input("From (IATA Code)", "BOM", key="origin")
    dest = colB.text_input("To (IATA Code)", "PVG", key="destination_flight")
    depart_date = st.date_input("Departure Date", key="flight_date")

    search_flights = st.button("Search Flights", key="flight_btn")

    if search_flights:
        try:
            offers = search_flights_amadeus(origin, dest, depart_date)
            rows = []
            for o in offers:
                price = o["price"]["grandTotal"]
                airline = o["itineraries"][0]["segments"][0]["carrierCode"]
                depart_time = o["itineraries"][0]["segments"][0]["departure"]["at"]
                arrive_time = o["itineraries"][0]["segments"][-1]["arrival"]["at"]
                duration = o["itineraries"][0]["duration"]

                rows.append({
                    "Airline": airline,
                    "Depart": depart_time,
                    "Arrive": arrive_time,
                    "Duration": duration,
                    "Price": price
                })
            st.table(rows)

        except Exception as e:
            st.error(f"Flight search error: {e}")
