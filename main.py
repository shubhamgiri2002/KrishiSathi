import os, re, pathlib, httpx
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()
app = FastAPI(title="Krishi Sathi")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
RULES = ("You are Krishi Sathi, a farming assistant for Indian farmers. Reply only in {lang}, in simple words. "
         "Say when you are unsure. Never guess pesticide doses: tell the farmer to follow the product label "
         "and confirm with the local Krishi Vigyan Kendra or Kisan Call Centre (1800-180-1551).")

def ask(contents, lang):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(500, "Set GEMINI_API_KEY in the .env file")
    try:
        client = genai.Client(api_key=key)
        r = client.models.generate_content(model=MODEL, contents=contents,
            config=types.GenerateContentConfig(system_instruction=RULES.format(lang=lang)))
        return r.text or "No answer. Please try again."
    except Exception as e:
        raise HTTPException(502, f"AI service error: {e}")

def retrieve(q, k=3):
    words = set(re.findall(r"\w{3,}", q.lower()))
    chunks = [c for f in pathlib.Path("knowledge").glob("*.txt")
              for c in f.read_text(encoding="utf-8").split("\n\n")]
    scored = sorted(((len(words & set(re.findall(r"\w{3,}", c.lower()))), c) for c in chunks), reverse=True)
    return "\n\n".join(c for s, c in scored[:k] if s)

class Chat(BaseModel):
    message: str
    lang: str = "English"
    history: list[str] = []

@app.post("/api/chat")
def chat(c: Chat):
    prompt = (f"Trusted notes:\n{retrieve(c.message)}\n\nConversation:\n" + "\n".join(c.history[-6:])
              + f"\nFarmer: {c.message}")
    return {"answer": ask(prompt, c.lang)}

@app.post("/api/disease")
def disease(photo: UploadFile = File(...), lang: str = Form("English")):
    data = photo.file.read()
    if not (photo.content_type or "").startswith("image/") or len(data) > 8_000_000:
        raise HTTPException(400, "Upload an image under 8 MB")
    prompt = ("Examine this crop leaf. Give: likely disease, confidence (low/medium/high), symptoms seen, "
              "treatment, prevention, how to protect nearby plants. If unclear or not a leaf, say so.")
    return {"answer": ask([types.Part.from_bytes(data=data, mime_type=photo.content_type), prompt], lang)}

@app.get("/api/guide")
def guide(crop: str, lang: str = "English"):
    return {"answer": ask(f"Cultivation guide for {crop} in India: soil preparation, seed selection, sowing and "
        "spacing, NPK schedule, irrigation, pests and diseases, weeding, harvesting, storage.", lang)}

# name: (seasons, soils, min pH, max pH, water need 1-3, days)
CROPS = {
 "Rice": ("kharif", "clay loam", 5.0, 7.5, 3, "100-150"),
 "Maize": ("kharif rabi", "loam sandy", 5.5, 7.5, 2, "90-120"),
 "Cotton": ("kharif", "black loam", 6.0, 8.0, 2, "150-180"),
 "Groundnut": ("kharif", "sandy loam red", 6.0, 7.5, 1, "100-130"),
 "Wheat": ("rabi", "loam clay", 6.0, 7.5, 2, "110-140"),
 "Mustard": ("rabi", "loam sandy", 6.0, 7.5, 1, "110-140"),
 "Chickpea": ("rabi", "loam black", 6.0, 8.0, 1, "95-120"),
 "Potato": ("rabi", "loam sandy", 5.0, 6.5, 2, "80-120"),
 "Green gram": ("zaid kharif", "loam sandy red", 6.2, 7.5, 1, "60-75"),
 "Watermelon": ("zaid", "sandy loam", 6.0, 7.0, 2, "80-100"),
}

@app.get("/api/recommend")
def recommend(season: str, soil: str, water: int, ph: float = 6.5):
    out = []
    for name, (s, so, lo, hi, need, days) in CROPS.items():
        if season in s.split() and need <= water:
            score = 40 + 30 * (soil in so.split()) + 30 * (lo <= ph <= hi)
            out.append({"crop": name, "match": score, "days": days})
    return sorted(out, key=lambda x: -x["match"])[:4]

@app.get("/api/weather")
async def weather(place: str = "", lat: float | None = None, lon: float | None = None):
    try:
        async with httpx.AsyncClient(timeout=15) as h:
            if lat is None or lon is None:
                g = (await h.get("https://geocoding-api.open-meteo.com/v1/search",
                     params={"name": place, "count": 1, "countryCode": "IN"})).json().get("results")
                if not g:
                    raise HTTPException(404, "Place not found. Try the district name.")
                lat, lon = g[0]["latitude"], g[0]["longitude"]
                location_name = ", ".join(filter(None, (
                    g[0].get("name"), g[0].get("admin1"), g[0].get("country")
                )))
            else:
                reverse = await h.get(
                    "https://api.bigdatacloud.net/data/reverse-geocode-client",
                    params={"latitude": lat, "longitude": lon, "localityLanguage": "en"})
                reverse.raise_for_status()
                local = reverse.json()
                location_name = ", ".join(filter(None, (
                    local.get("city") or local.get("locality"),
                    local.get("principalSubdivision"),
                    local.get("countryName")
                )))
                if not location_name:
                    location_name = f"Your location ({lat:.2f}, {lon:.2f})"
            r = await h.get("https://api.open-meteo.com/v1/forecast", params={
                "latitude": lat, "longitude": lon, "forecast_days": 8, "timezone": "auto",
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,"
                         "precipitation_probability_max,wind_speed_10m_max,weather_code"})
            r.raise_for_status()
    except httpx.HTTPError:
        raise HTTPException(502, "Weather service is unavailable. Try again.")
    w = r.json()
    d = w["daily"]
    days = []
    for i, date in enumerate(d["time"]):
        hi, rain, chance, wind = (d[k][i] or 0 for k in ("temperature_2m_max",
            "precipitation_sum", "precipitation_probability_max", "wind_speed_10m_max"))
        tip = ("Heavy rain: check drainage, do not spray" if rain >= 50 else
               "Rain likely: delay irrigation and spraying" if chance >= 60 else
               "Very hot: irrigate early or late" if hi >= 40 else
               "Windy: avoid spraying" if wind >= 20 else "Suitable for field work")
        days.append({"date": date, "max": hi, "min": d["temperature_2m_min"][i],
                     "rain": chance, "weather_code": d["weather_code"][i], "tip": tip})
    return {"location_name": location_name, "current": w["current"], "days": days}

app.mount("/", StaticFiles(directory="static", html=True))
