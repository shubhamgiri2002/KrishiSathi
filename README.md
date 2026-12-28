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

| Nearby Help | Irrigation Planner |
|---|---|
| ![Nearby Help](static/images/nearby-help.png) | ![Irrigation Planner](static/images/irrigation-planner.png) |

| Fertilizer Calculator | Government Schemes |
|---|---|
| ![Fertilizer Calculator](static/images/fertilizer-calculator.png) | ![Government Schemes](static/images/government-schemes.png) |

## Features

| Feature | What it does |
|---|---|
| Ask KrishiSathi | Farming-only chatbot with language selection, chat history, voice input, and text-to-speech |
| Leaf check | Upload a photo or use the live camera to capture three JPEG frames for disease analysis |
| Crop choice | Recommends crops from season, soil, water, and pH |
| Crop guide | Generates a cultivation guide for a selected crop |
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
    uBrowser -->|"directions"| eMaps
```

### Architecture notes

- `main.py` contains the FastAPI routes and application logic.
- `static/index.html` contains the complete frontend and API calls.
- JSON files provide deterministic schemes, fertilizer doses, irrigation stages,
  and nearby place records.
- Gemini is used only for generated chat, crop guide, and leaf analysis.
- Open-Meteo supplies weather, rain, and evapotranspiration data.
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
    end

    cTabs -->|"collect input"| cBrowser
    cBrowser -->|"HTTP requests"| cRoutes
    cRoutes -->|"validate"| cValidation
    cRoutes -->|"read"| cJson
    cRoutes -->|"AI prompts"| cGemini
    cRoutes -->|"forecast requests"| cWeather
    cRoutes -->|"reverse geocoding"| cReverse
    cRoutes -->|"directions"| cMaps
    cHelpers -.->|"distance and stage logic"| cRoutes
```

| Component | Responsibility |
|---|---|
| Browser UI | Displays tools and sends JSON or multipart requests |
| API routes | Handles chat, disease, weather, schemes, fertilizer, irrigation, and nearby help |
| Pydantic models | Validates request fields and allowed values |
| JSON stores | Supplies verified or source-backed application data |
| Gemini API | Generates language-specific answers |
| Open-Meteo | Supplies weather and evapotranspiration forecasts |
| BigDataCloud | Converts coordinates to a readable location |
| Google Maps | Opens directions and fallback searches |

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
|-- fertilizers.json        Fertilizer recommendations and source metadata
|-- irrigation.json         FAO crop stages and irrigation settings
|-- places.json             Verified Odisha places
|-- requirements.txt         Python dependencies
`-- README.md               Project documentation
```

## API reference

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/chat` | Farming-only chatbot |
| POST | `/api/disease` | One photo or three camera frames |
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

### Leaf disease check

Existing upload:

```text
photo=<image file>
lang=English
```

Camera mode:

```text
photos=<frame 1>
photos=<frame 2>
photos=<frame 3>
lang=English
```

One photo can be up to 8 MB. Three camera frames must total under 4 MB.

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

## Data and source policy

The app does not let AI invent deterministic records:

- `schemes.json` contains scheme benefits, conditions, documents, official links,
  and last verified dates.
- `fertilizers.json` contains source-backed crop doses and application splits.
- `irrigation.json` contains crop stages, crop coefficients, soil triggers,
  irrigation efficiency, and source metadata.
- `places.json` contains verified Odisha KVK and soil lab records.

Unknown fields remain empty. If no verified place is available, the frontend
shows a Google Maps search fallback instead.

## Local setup

### Requirements

- Python 3.10 or later
- Internet access
- A Google Gemini API key for AI features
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
4. Deploy from the repository root.
5. Open the HTTPS deployment URL.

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

### Browser tests

1. Open Leaf check and test Choose photo.
2. Open the camera, allow permission, and confirm the rear camera opens on a phone.
3. Click the live video or Scan leaf to capture three frames.
4. Confirm the camera stops when Stop camera is clicked or the section is left.
5. Test Nearby Help with a typed place and browser location.
6. Test denied location permission and an unknown place.
7. Change language and confirm UI labels update.
8. Test all tabs at mobile width.

## Security and safety

- Keep `GEMINI_API_KEY` in `.env` or Vercel environment variables.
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

## Demo video

The complete project demonstration is available on Google Drive:

https://drive.google.com/file/d/1bJujClZAAC3rv_mG6j6TXkt6By6u0i8p/view

## License

No license file is currently included. Add a license before distributing the
project publicly.
