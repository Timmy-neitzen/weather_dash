from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
import httpx

app = FastAPI()

# Tell FastAPI where to find our HTML files
templates = Jinja2Templates(directory="templates")

# OpenWeatherMap settings
API_KEY = "eb535b6ceefd1e4e2e2f30573d664f00"
CITY = "Chennai"

@app.get("/")
async def get_weather_dashboard(request: Request):
    # The URL to fetch weather data in Celsius (units=metric)
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    # Asynchronously fetch the data
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        weather_data = response.json()
        
    # Send the data to our HTML template
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "city": CITY,
            "weather": weather_data
        }
    )