# KrishiSathi AI

KrishiSathi AI is a multilingual farming assistant for Indian farmers. It combines
a FastAPI backend, a browser-first HTML/CSS/JavaScript frontend, Google Gemini,
Open-Meteo weather data, verified JSON datasets, and browser APIs for camera,
voice, and geolocation.

The app is deployed on Vercel and can also run locally with Uvicorn.

- Live app: https://krishi-sathi-shubhamgiri.vercel.app
- Backend: FastAPI
- Frontend: static HTML, CSS, and JavaScript
- AI: Google Gemini
- Deployment: Vercel

## Table of contents

- [Application screenshots](#application-screenshots)
- [Features](#features)
- [Architecture](#architecture)
- [Component relationships](#component-relationships)
- [Technology stack](#technology-stack)
- [Project structure](#project-structure)
- [API reference](#api-reference)
- [Data and source policy](#data-and-source-policy)
- [Local setup](#local-setup)
- [Vercel deployment](#vercel-deployment)
- [Testing](#testing)
- [Security and safety](#security-and-safety)
- [Troubleshooting](#troubleshooting)

## Application screenshots

### 1. Home and language selection

![KrishiSathi home page](static/images/screenshot-01-home.png)

The landing page introduces KrishiSathi, its language selector and all major
farming tools.

### 2. Ask KrishiSathi

![Ask KrishiSathi interface](static/images/screenshot-02-ask.png)

Farmers can ask simple farming questions and receive language-specific answers
using chat history and voice controls.

### 3. Eight-day weather forecast

![Weather forecast](static/images/screenshot-03-weather.png)

The weather tool shows the current temperature, humidity, wind and an eight-day
forecast for a selected district or town.

### 4. Disease Detector

![Disease Detector](static/images/screenshot-04-disease-detector.png)

Users can ask the crop-health chatbot about symptoms, causes, treatment and
prevention. The chatbot supports photo capture/upload and video recording/upload
from a small attachment menu beside the rounded message bar.

![Disease Detector chatbot](static/images/screenshot-14-disease-chat.png)

The uploaded photo or extracted video frames can be sent alone or with a
follow-up question. The 3 to 5 extracted frames are compressed locally and kept
under 4 MB before analysis.

### 5. Crop choice

![Crop choice recommendations](static/images/screenshot-05-crop-choice.png)

Crop choice compares season, soil, water availability and pH to recommend
crop options that match the farmer's field.

### 6. Crop cultivation guide

![Crop cultivation guide](static/images/screenshot-06-crop-guide.png)

The crop guide provides practical soil, seed, sowing, spacing, NPK, pest and
harvesting guidance.

### 7. Government schemes

![Government schemes](static/images/screenshot-07-government-schemes.png)

The schemes tool checks entered land, crop and farmer details against stored
government scheme information.

### 8. Fertilizer calculator

![Fertilizer calculator](static/images/screenshot-08-fertilizer.png)

The calculator estimates urea, DAP and MOP quantities from crop area and soil
test values.

### 9. Irrigation planner

![Irrigation planner](static/images/screenshot-09-irrigation.png)

The irrigation planner combines crop stage, location weather and soil moisture
to produce a seven-day water plan.

### 10. Mandi Prices

![Mandi Prices](static/images/screenshot-10-mandi-prices.png)

The Mandi Prices tab loads dependent state, district and commodity options and
shows official minimum, maximum and modal market prices.

### 11. Nearby Help

![Nearby Help](static/images/screenshot-11-nearby-help.png)

Nearby Help finds the user's location and presents available local farm support
options and map fallback links.

### 12. Google Maps fallback

![Google Maps nearby search](static/images/screenshot-12-google-maps.png)

When a nearby place is not available in the verified local data, the app opens
a Google Maps search for soil labs and other farm support.

### 13. Farm Map

![Farm Map](static/images/screenshot-13-farm-map.png)

The Farm Map provides an interactive view of Indian states and union territories.
Hovering or keyboard-focusing a region shows its name and enhances that state.
Selecting a region opens its farming details, including seasonal crops, soil,
climate, rainfall, irrigation sources, department links, KVK information and the
Kisan Call Centre number.

## Features

| Feature | What it does |
|---|---|
| Ask KrishiSathi | Farming-only chatbot with language selection, chat history, voice input, Gemini WAV speech, browser fallback and per-reply Listen controls |
| Disease Detector | Upload photos/videos or use the camera to detect crop diseases from 3 to 5 clear frames |
| Farm Map | Interactive state and union-territory map with hover names, state details and direct weather, mandi and scheme links |
| Crop choice | Recommends crops from season, soil, water, and pH |
| Crop guide | Generates a cultivation guide for a selected crop |
| Mandi Prices | Shows official daily mandi prices from data.gov.in |
| Government schemes | Returns possible schemes from verified JSON data |
| Fertilizer calculator | Calculates urea, DAP, and MOP and accounts for DAP nitrogen |
| Irrigation planner | Uses crop stage, rain, and evapotranspiration for a seven-day plan |
| Nearby Help | Finds verified KVK, soil lab, and mandi information near the user |
| Weather | Shows current and eight-day forecast data |

## Architecture

The browser sends requests to FastAPI. FastAPI validates input, reads local JSON
datasets, calls external APIs when needed, and serves the static frontend.

<!-- mermaid-checked: no \n, no em-dash/en-dash, no {} in labels, subgraphs are id["label"], arrows are -->|"label"|, all subgraphs closed by end, ids unique -->
```mermaid
flowchart TD
    subgraph Client["Browser and UI"]
        uBrowser["Web Browser"]
        uStatic["Static HTML CSS JavaScript"]
    end

    subgraph App["FastAPI Application"]
        aRoutes["API Routes"]
        aValidation["Pydantic Validation"]
        aLogic["Planning and Distance Logic"]
        aStatic["StaticFiles Server"]
    end

    subgraph Data["Local JSON Data"]
        dSchemes[("schemes.json")]
        dFertilizer[("fertilizers.json")]
        dIrrigation[("irrigation.json")]
        dPlaces[("places.json")]
    end

    subgraph External["External Services"]
        eGemini["Google Gemini"]
        eWeather["Open-Meteo"]
        eReverse["BigDataCloud"]
        eMaps["Google Maps"]
        eMandi["data.gov.in"]
    end

    uBrowser -->|"opens"| uStatic
    uStatic -->|"HTTP requests"| aRoutes
    aStatic -->|"serves UI"| uStatic
    aRoutes -->|"validates"| aValidation
    aRoutes -->|"runs calculations"| aLogic
    aRoutes -->|"reads"| dSchemes
    aRoutes -->|"reads"| dFertilizer
    aRoutes -->|"reads"| dIrrigation
    aRoutes -->|"reads"| dPlaces
    aRoutes -->|"AI prompts"| eGemini
    aRoutes -->|"forecast requests"| eWeather
    aRoutes -->|"reverse geocoding"| eReverse
    aRoutes -->|"daily market prices"| eMandi
    uBrowser -->|"directions"| eMaps
```

### Architecture notes

- `main.py` contains the FastAPI routes and application logic.
- `static/index.html` contains the complete frontend and API calls.
- JSON files provide deterministic schemes, fertilizer doses, irrigation stages,
  and nearby place records.
- Gemini is used only for generated chat, crop guide, and crop disease analysis.
- Open-Meteo supplies weather, rain, and evapotranspiration data.
- data.gov.in supplies official daily mandi prices through backend proxy routes.
- The frontend uses browser geolocation, camera, speech recognition, and
  speech synthesis where supported.

## Component relationships

<!-- mermaid-checked: no \n, no em-dash/en-dash, no {} in labels, subgraphs are id["label"], arrows are -->|"label"|, all subgraphs closed by end, ids unique -->
```mermaid
flowchart LR
    subgraph Presentation["Presentation"]
        cBrowser["Browser UI"]
        cTabs["Tabs and Forms"]
    end

    subgraph Api["FastAPI API"]
        cRoutes["API Routes"]
        cValidation["Pydantic Models"]
        cHelpers["Haversine and Stage Helpers"]
    end

    subgraph Storage["Local Data"]
        cJson[("JSON Stores")]
    end

    subgraph Services["External Services"]
        cGemini["Gemini API"]
        cWeather["Open-Meteo"]
        cReverse["BigDataCloud"]
        cMaps["Google Maps"]
        cMandi["data.gov.in"]
    end

    cTabs -->|"collect input"| cBrowser
    cBrowser -->|"HTTP requests"| cRoutes
    cRoutes -->|"validate"| cValidation
    cRoutes -->|"read"| cJson
    cRoutes -->|"AI prompts"| cGemini
    cRoutes -->|"forecast requests"| cWeather
    cRoutes -->|"reverse geocoding"| cReverse
    cRoutes -->|"market prices"| cMandi
    cRoutes -->|"directions"| cMaps
    cHelpers -.->|"distance and stage logic"| cRoutes
```

| Component | Responsibility |
|---|---|
| Browser UI | Displays tools and sends JSON or multipart requests |
| API routes | Handles chat, disease, Farm Map, weather, mandi prices, schemes, fertilizer, irrigation, and nearby help |
| Pydantic models | Validates request fields and allowed values |
| JSON stores | Supplies verified or source-backed application data |
| Gemini API | Generates language-specific answers |
| Open-Meteo | Supplies weather and evapotranspiration forecasts |
| BigDataCloud | Converts coordinates to a readable location |
| Google Maps | Opens directions and fallback searches |
| data.gov.in | Supplies official daily mandi price records |

## Technology stack

| Area | Technology |
|---|---|
| Backend | Python 3.10+, FastAPI, Uvicorn |
| Frontend | HTML5, CSS, JavaScript |
| Validation | Pydantic |
| AI | Google Gemini via `google-genai` |
| HTTP | `httpx` |
| Environment | `python-dotenv` |
| Data | JSON files |
| Mandi data | data.gov.in resource API |
| Deployment | Vercel |

## Project structure

```text
.
|-- main.py                 FastAPI routes and application logic
|-- static/
|   |-- index.html          Frontend UI, styles, and JavaScript
|   `-- images/             Screenshots and visual assets
|-- knowledge/              Trusted local text used by chat retrieval
|-- schemes.json            Government scheme records
|-- states.json             State and union-territory farming details and sources
|-- fertilizers.json        Fertilizer recommendations and source metadata
|-- irrigation.json         FAO crop stages and irrigation settings
|-- places.json             Verified Odisha places
|-- .env                    Local API keys (never commit this file)
|-- requirements.txt         Python dependencies
`-- README.md               Project documentation
```

## API reference

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/chat` | Farming-only chatbot |
| POST | `/api/disease` | One photo or 3 to 5 crop-leaf frames |
| POST | `/api/chat/speech` | Gemini text-to-speech WAV audio for a chatbot reply |
| GET | `/api/states` | Farm Map state and union-territory details |
| GET | `/api/states/{state_name}` | Details for one state or union territory |
| GET | `/api/mandi/states` | Available mandi states |
| GET | `/api/mandi/districts` | Districts for a state |
| GET | `/api/mandi/commodities` | Commodities for a state and district |
| GET | `/api/mandi/prices` | Paginated official mandi prices |
| GET | `/api/guide` | Crop cultivation guide |
| GET | `/api/recommend` | Crop recommendation |
| POST | `/api/schemes` | Possible government schemes |
| POST | `/api/fertilizer` | Fertilizer quantities and schedule |
| POST | `/api/irrigation` | Seven-day irrigation plan |
| POST | `/api/nearby` | Nearest verified local help |
| GET | `/api/weather` | Weather and forecast |

### Chat

```http
POST /api/chat
Content-Type: application/json
```

```json
{
  "message": "When should I irrigate wheat?",
  "lang": "English",
  "history": []
}
```

The chatbot only answers farming and KrishiSathi feature questions. It accepts
greetings and history-aware follow-up questions.

### Ask chatbot speech

The Ask chatbot generates speech through Gemini on the backend. It uses
`gemini-3.8-flash-tts` by default for broader multilingual support and the
`Kore` prebuilt female voice, with warm, natural, Indian-accented delivery,
calm and clear speech, and a slightly slow pace. Set
`GEMINI_TTS_MODEL` or `GEMINI_TTS_VOICE` in `.env` to override the defaults.

Speech is returned as base64-encoded `audio/wav`, cached in the backend and
browser, and played by only one `Audio` element at a time. If Gemini TTS fails,
is unavailable or exceeds the account limit, the browser uses a matching
female browser voice when available. Otherwise, the app shows a clear fallback
message.

### Disease Detector

Photo upload:

```text
photo=<image file>
lang=English
```

Live camera mode:

```text
photos=<frame 1>
photos=<frame 2>
photos=<frame 3>
lang=English
```

Video upload or recording:

```text
Common uploaded video formats up to 30 seconds
Recorded video up to 10 seconds without audio
3 to 5 extracted JPEG frames
lang=English
```

One photo can be up to 8 MB. Extracted frames and live camera frames are
compressed locally and sent together with a total request limit of 4 MB.
The browser removes dark or blurry candidates and keeps a preview of the frames
used. The camera is stopped after capture or recording and when leaving the
section.

### Government schemes

```json
{
  "state": "Odisha",
  "land_holding": 1.5,
  "farmer_category": "small_marginal",
  "crop": "Rice"
}
```

### Fertilizer calculator

```json
{
  "crop": "Rice",
  "area": 1,
  "unit": "acre",
  "soil_test_n": 20,
  "soil_test_p": 10,
  "soil_test_k": 15
}
```

### Irrigation planner

```json
{
  "crop": "Rice",
  "sowing_date": "2026-12-01",
  "soil_type": "loam",
  "irrigation_method": "drip",
  "location": "Puri"
}
```

Coordinates can be sent instead of a location name:

```json
{
  "crop": "Rice",
  "sowing_date": "2026-12-01",
  "soil_type": "loam",
  "irrigation_method": "drip",
  "location": "",
  "lat": 19.79825,
  "lon": 85.82494
}
```

### Nearby Help

```json
{
  "location": "Puri",
  "lat": null,
  "lon": null,
  "lang": "English"
}
```

For browser coordinates, send `lat` and `lon` and leave `location` empty.

### Mandi Prices

The frontend calls backend proxy endpoints rather than contacting data.gov.in
directly. State, district and commodity options are loaded separately:

```http
GET /api/mandi/states
GET /api/mandi/districts?state=Gujarat
GET /api/mandi/commodities?state=Gujarat&district=Ahmedabad
GET /api/mandi/prices?state=Gujarat&district=Ahmedabad&commodity=Ajwan
```

The price response contains the market name, minimum price, maximum price,
modal price and price date. Values are returned only by data.gov.in and are
displayed as rupees per quintal.

## Data and source policy

The app does not let AI invent deterministic records:

- `schemes.json` contains scheme benefits, conditions, documents, official links,
  and last verified dates.
- `fertilizers.json` contains source-backed crop doses and application splits.
- `irrigation.json` contains crop stages, crop coefficients, soil triggers,
  irrigation efficiency, and source metadata.
- `states.json` contains state and union-territory crop seasons, soil, climate,
  rainfall, irrigation, department and KVK links, source links and verification
  dates. Missing facts use `Not available` instead of guesses.
- `places.json` contains verified Odisha KVK and soil lab records.
- data.gov.in supplies daily mandi prices. The backend uses the
  `35985678-0d79-46b4-9ed6-6f13308a1d24` resource and paginates its records.

Unknown fields remain empty. If no verified place is available, the frontend
shows a Google Maps search fallback instead.

## Local setup

### Requirements

- Python 3.10 or later
- Internet access
- A Google Gemini API key for AI features
- A data.gov.in API key for Mandi Prices
- A modern browser

### Windows

```powershell
py -3 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create `.env`:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
GEMINI_TTS_MODEL=gemini-3.8-flash-tts
GEMINI_TTS_VOICE=Kore
DATA_GOV_API_KEY=your_data_gov_api_key_here
```

Start:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`.

### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## Vercel deployment

The deployed app is available at:

https://krishi-sathi-shubhamgiri.vercel.app

For a Vercel deployment:

1. Import the GitHub repository into Vercel.
2. Set `GEMINI_API_KEY` in the Vercel environment variables.
3. Set `GEMINI_MODEL` if a model other than the default is needed.
4. Set `DATA_GOV_API_KEY` in the Vercel environment variables.
5. Deploy from the repository root.
6. Open the HTTPS deployment URL.

Camera and geolocation features require HTTPS on Vercel or localhost.

## Testing

### Basic app check

```powershell
curl.exe -sS -o NUL -w '%{http_code}' http://127.0.0.1:8000/
```

Expected result: `200`.

### Nearby Help

```powershell
curl.exe -sS -H "Content-Type: application/json" `
  -d '{\"location\":\"Puri\",\"lat\":null,\"lon\":null,\"lang\":\"English\"}' `
  http://127.0.0.1:8000/api/nearby
```

Confirm:

- A Puri KVK and soil lab are returned.
- Distances are approximate.
- Mandi uses a Google Maps fallback when no verified record exists.
- Official source and last verified date are present.

### Irrigation planner

```powershell
curl.exe -sS -H "Content-Type: application/json" `
  -d '{\"crop\":\"Rice\",\"sowing_date\":\"2026-12-01\",\"soil_type\":\"loam\",\"irrigation_method\":\"drip\",\"location\":\"Pune\"}' `
  http://127.0.0.1:8000/api/irrigation
```

Confirm:

- Current crop stage is returned.
- Seven days are returned.
- Every day has a `water` or `wait` action and reason.
- Soil moisture advice is present.

### Camera upload

```powershell
curl.exe -F "photos=@frame1.jpg;type=image/jpeg" `
  -F "photos=@frame2.jpg;type=image/jpeg" `
  -F "photos=@frame3.jpg;type=image/jpeg" `
  -F "lang=English" `
  http://127.0.0.1:8000/api/disease
```

This requires a valid Gemini API key.

### Ask chatbot speech

Test the backend speech endpoint:

```powershell
curl.exe -sS -X POST "http://127.0.0.1:8000/api/chat/speech" `
  -H "Content-Type: application/json" `
  -d '{\"text\":\"Wheat needs irrigation at crown root initiation.\",\"lang\":\"English\"}'
```

Confirm:

- The response contains `audio_base64`, `mime_type: audio/wav`, and `source: gemini`.
- Repeating the same text and language is served from cache.
- If the key or TTS model is unavailable, the browser falls back to speech synthesis.
- The fallback prefers a matching female browser voice and shows a message if none exists.
- Gemini TTS free-tier availability and quotas can change; check the current Google
  Gemini pricing and speech-generation documentation.

### Mandi prices

Set `DATA_GOV_API_KEY` in `.env`, restart Uvicorn, then test:

```powershell
curl.exe "http://127.0.0.1:8000/api/mandi/states"
curl.exe "http://127.0.0.1:8000/api/mandi/districts?state=Gujarat"
curl.exe "http://127.0.0.1:8000/api/mandi/commodities?state=Gujarat&district=Ahmedabad"
curl.exe "http://127.0.0.1:8000/api/mandi/prices?state=Gujarat&district=Ahmedabad&commodity=Ajwan"
```

Confirm:

- State, district and commodity options load in sequence.
- Every row shows market, minimum, maximum and modal price in rupees per quintal.
- The price date is shown and repeated records are removed.
- Missing keys, API failures and empty selections show clear messages without invented prices.

### Browser tests

1. Open Disease Detector and test photo upload, camera capture and video upload.
2. Open the camera, allow permission, and confirm the rear camera opens on a phone.
3. Capture three frames or record a video for up to 10 seconds.
4. Confirm the camera stops after capture/recording, on Close camera/Cancel, and when leaving the section.
5. Ask a farming question and confirm the response includes bold words and lists.
6. Confirm no `**`, list markers or unsafe HTML are displayed or spoken.
7. Unmute Ask and send a reply; confirm Gemini WAV audio prepares and plays.
8. Click Listen again; confirm the browser reuses the generated or cached audio.
9. Click mute while audio is playing; confirm playback stops immediately.
10. Start listening from the mic; confirm speech stops, the listening panel opens and voice bars react.
11. Stop or cancel listening; confirm the microphone is released and cancel restores the earlier text.
12. Open Farm Map and hover over each state; confirm the state name appears and the state brightens.
13. Select a state and confirm all farming details appear in the side panel.
14. Move the pointer from the map to the details panel and confirm the panel remains open.
15. Press Enter or Space on a keyboard-focused state and confirm it locks details.
16. Test the state dropdown and close button.
17. On mobile, tap states and confirm details appear below the map.
18. Test Nearby Help with a typed place and browser location.
19. Test denied location permission and an unknown place.
20. Change language and confirm UI labels and voice recognition update.
21. Open Mandi Prices and select a state, district and commodity.
22. Confirm the official price table appears and test missing/invalid API key behavior.
23. Test all tabs at mobile width.

## Security and safety

- Keep `GEMINI_API_KEY` in `.env` or Vercel environment variables.
- Keep `DATA_GOV_API_KEY` in `.env` or Vercel environment variables.
- Never send `DATA_GOV_API_KEY` to the frontend or include it in frontend/error/log output.
- Never commit secrets.
- The disease endpoint validates image MIME types and upload limits.
- Camera frames are compressed and sent only after the user scans.
- AI responses are not used to invent scheme rules, fertilizer doses, irrigation
  values, or nearby place records.
- The app advises confirming agricultural decisions with a local Krishi Vigyan
  Kendra or qualified expert.

## Troubleshooting

### Gemini API error

Confirm `GEMINI_API_KEY` exists and is valid. Restart Uvicorn after changing
`.env`.

### Camera is blocked

Use HTTPS on Vercel or localhost. Allow camera permission in browser settings.

### Location is blocked

Allow location permission or enter a village, town, or district manually.

### Port is already in use

Run Uvicorn on another port:

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8001
```

### Weather or location service is unavailable

Check internet access and confirm Open-Meteo or BigDataCloud is reachable.

### Mandi Prices unavailable

Confirm `DATA_GOV_API_KEY` is set and the app has been restarted after changing
`.env`. Check the data.gov.in resource and internet connection. If no records
exist for a selection, use a different state, district or commodity.

## Demo video

The complete project demonstration is available on Google Drive:

https://drive.google.com/file/d/1EMxmJK27zFinxi74xtke4OYLMFvYCJ4j/view?usp=sharing
