# Krishi Sathi

> A multilingual farming companion for Indian farmers, powered by FastAPI and Google Gemini.

Krishi Sathi helps farmers ask questions, check crop leaves, view weather forecasts, compare crop choices, and read simple cultivation guides. The application combines a browser interface, a Python API, trusted local farming notes, Google Gemini AI, and Open-Meteo weather services.

[![Watch the Krishi Sathi demo](static/images/krishisathi-language-preview.png)](https://drive.google.com/file/d/1bJujClZAAC3rv_mG6j6TXkt6By6u0i8p/view?usp=sharing)

**[Watch the complete demo video](https://drive.google.com/file/d/1bJujClZAAC3rv_mG6j6TXkt6By6u0i8p/view?usp=sharing)**  
The video shows the interface, language selector, and core farming tools.

---

## Table of contents

- [Project overview](#project-overview)
- [Application preview](#application-preview)
- [Core features](#core-features)
- [Supported languages](#supported-languages)
- [System architecture](#system-architecture)
- [Request and data flow](#request-and-data-flow)
- [Technology stack](#technology-stack)
- [Project structure](#project-structure)
- [API reference](#api-reference)
- [Local setup](#local-setup)
- [Configuration](#configuration)
- [Trusted knowledge](#trusted-knowledge)
- [Testing and verification](#testing-and-verification)
- [Security and safety](#security-and-safety)
- [Troubleshooting](#troubleshooting)

---

## Project overview

Krishi Sathi is a full-stack web application with a lightweight frontend and a FastAPI backend.

| Area | Responsibility |
|---|---|
| Frontend | Displays the farming tools, collects user input, handles voice features, and calls the API |
| Backend | Validates requests, retrieves local knowledge, calls Gemini, and processes weather/crop data |
| AI service | Generates simple answers in the selected language |
| Weather service | Converts a place to coordinates and returns current and forecast weather |
| Local knowledge | Provides trusted farming notes for retrieval-augmented responses |

The frontend is served directly by FastAPI. There is no separate frontend build or Node.js step.

---

## Application preview

### Language selector and home page

![Krishi Sathi language selector](static/images/krishisathi-language-preview.png)

The home page presents a clear language selector, a farm-focused hero section, and quick access to the main tools.

### Ask Krishi Sathi

![Krishi Sathi ask interface](static/images/krishisathi-ask.png)

The Ask panel supports typed questions, suggested farming questions, browser speech recognition, and text-to-speech playback. Answers are generated in the selected language.

### Crop leaf check

![Krishi Sathi crop leaf check](static/images/krishisathi-leaf-check.png)

The Leaf check panel accepts a crop photo or opens a live camera. Camera mode uses
the rear camera by default on phones, captures three JPEG frames over about three
seconds, and presents a likely disease, confidence level, visible symptoms,
treatment, and prevention in the selected language.

### Crop choice

![Krishi Sathi crop choice](static/images/krishisathi-crop-choice.png)

The Crop choice panel compares season, soil, water availability, and soil pH, then displays suitable crops with a field match score and expected duration.

### Weather forecast

![Krishi Sathi weather forecast](static/images/krishisathi-weather.png)

The Weather panel supports place search or device location, current conditions, and an 8-day forecast with practical farming tips.

### Crop cultivation guide

![Krishi Sathi crop cultivation guide](static/images/krishisathi-crop-guide.png)

The Crop guide panel generates simple, step-by-step cultivation advice in the selected language for a chosen crop.

### Project hero artwork

![Krishi Sathi hero artwork](static/images/hero.jpg)

The interface uses a simple, agricultural visual theme designed to remain easy to understand on desktop and mobile screens.

---

## Core features

### 1. Ask a farming question

Farmers can enter a question in text or use browser speech recognition. The backend:

1. Searches trusted local notes.
2. Adds recent conversation history.
3. Sends the prompt to Gemini.
4. Returns a simple answer in the selected language.

### 2. Check a crop leaf

Users upload a crop leaf image. The backend validates the file type and size, then asks Gemini to identify:

- Likely disease
- Confidence level
- Visible symptoms
- Suggested treatment
- Prevention steps
- Nearby plant protection guidance

### 3. View weather

The weather tool supports:

- A place name such as a district or town
- Browser device coordinates
- Current weather
- An 8-day forecast
- Rain, wind, temperature, and practical field-work tips

### 4. Recommend crops

The crop recommender compares field inputs against a local crop table:

- Farming season
- Soil type
- Water availability
- Soil pH

It returns up to four suitable crops with a match score and approximate growing duration.

### 5. Generate a crop guide

A crop guide explains:

- Soil preparation
- Seed selection
- Sowing and spacing
- NPK schedule
- Irrigation
- Pests and diseases
- Weeding
- Harvesting
- Storage

### 6. Use voice and language

The browser uses the selected language for:

- Speech recognition
- Text-to-speech playback
- Gemini answer generation

### 7. Check government schemes

The Government schemes panel asks for state, land holding, farmer category and crop.
It compares those inputs against the static entries in `schemes.json` and returns
schemes that may be eligible, their benefits, main conditions, documents and official
links. Scheme rules and links are not generated by AI.

### 8. Calculate fertilizer quantities

The Fertilizer calculator takes crop, land area, area unit and soil-test N, P₂O₅
and K₂O values. It reads recommendation doses and split schedules from
`fertilizers.json`, adjusts for soil-test values, converts acres to hectares, and
accounts for nitrogen supplied by DAP. It displays source metadata and advises
confirming the prescription with the local Krishi Vigyan Kendra.

### 9. Plan irrigation

The Irrigation planner uses crop, sowing date, soil type, irrigation method and
location. It reads crop coefficients and stage durations from `irrigation.json`,
uses Open-Meteo for rain and FAO reference evapotranspiration, and returns a
seven-day water-or-wait plan with a reason for every day. It advises checking soil
moisture before watering and confirms the plan with the local Krishi Vigyan Kendra.

---

## Supported languages

| Language | Native name | Locale |
|---|---|---|
| English | English | `en-IN` |
| Hindi | हिन्दी | `hi-IN` |
| Odia | ଓଡ଼ିଆ | `or-IN` |
| Bengali | বাংলা | `bn-IN` |
| Kannada | ಕನ್ನಡ | `kn-IN` |
| Gujarati | ગુજરાતી | `gu-IN` |
| Punjabi | ਪੰਜਾਬੀ | `pa-IN` |
| Tamil | தமிழ் | `ta-IN` |
| Telugu | తెలుగు | `te-IN` |
| Malayalam | മലയാളം | `ml-IN` |
| Urdu | اردو | `ur-IN` |
| Marathi | मराठी | `mr-IN` |

The language selector stores both the language name and browser locale. The language name is sent to Gemini; the locale is used by speech recognition and speech synthesis.

---

## System architecture

### High-level architecture

```mermaid
flowchart LR
    User["Farmer or User"]

    subgraph Browser["Browser"]
        UI["HTML, CSS and JavaScript"]
        Voice["Speech Recognition and Speech Synthesis"]
    end

    subgraph Backend["FastAPI Backend"]
        Routes["API Routes"]
        ChatLogic["Chat and Prompt Builder"]
        Retrieval["Knowledge Retrieval"]
        CropLogic["Crop Recommendation"]
        WeatherLogic["Weather Processing"]
        Validation["Upload and Request Validation"]
    end

    subgraph Local["Local Application Resources"]
        Knowledge[("knowledge/*.txt")]
        CropTable[("Crop Rule Table")]
        Config[(".env configuration")]
        Static[("static/index.html")]
    end

    subgraph External["External Services"]
        Gemini["Google Gemini API"]
        Geocoding["Open-Meteo Geocoding"]
        Forecast["Open-Meteo Forecast"]
        Reverse["Reverse Geocoding"]
    end

    User -->|"Text, voice, image, location"| UI
    UI -->|"HTTP JSON or multipart"| Routes
    UI --> Voice
    Voice -->|"Selected language locale"| UI

    Routes --> ChatLogic
    Routes --> Validation
    Routes --> CropLogic
    Routes --> WeatherLogic

    ChatLogic --> Retrieval
    Retrieval --> Knowledge
    ChatLogic -->|"Prompt and selected language"| Gemini
    CropLogic --> CropTable
    WeatherLogic --> Geocoding
    WeatherLogic --> Forecast
    WeatherLogic --> Reverse

    Routes --> Config
    Static --> UI
```

### Backend component diagram

```mermaid
flowchart TD
    Main["main.py"]

    subgraph Endpoints["FastAPI Endpoints"]
        ChatAPI["POST /api/chat"]
        DiseaseAPI["POST /api/disease"]
        GuideAPI["GET /api/guide"]
        RecommendAPI["GET /api/recommend"]
        WeatherAPI["GET /api/weather"]
    end

    subgraph Helpers["Application Helpers"]
        Ask["ask()"]
        Retrieve["retrieve()"]
        CropMatch["Crop matching loop"]
        WeatherProcess["Forecast processing"]
    end

    subgraph Data["Data and Configuration"]
        Rules["System instruction rules"]
        Notes[("Knowledge files")]
        Crops[("CROPS dictionary")]
        Env[(".env")]
    end

    Main --> ChatAPI
    Main --> DiseaseAPI
    Main --> GuideAPI
    Main --> RecommendAPI
    Main --> WeatherAPI

    ChatAPI --> Retrieve
    ChatAPI --> Ask
    DiseaseAPI --> Ask
    GuideAPI --> Ask
    RecommendAPI --> CropMatch
    WeatherAPI --> WeatherProcess

    Retrieve --> Notes
    CropMatch --> Crops
    Ask --> Rules
    Ask --> Env
```

### Deployment view

```mermaid
flowchart TB
    Browser["Farmer's Browser"]
    Server["Python Process<br/>Uvicorn + FastAPI"]
    Files["Local files<br/>static, knowledge, .env"]
    Gemini["Google Gemini"]
    Meteo["Open-Meteo"]

    Browser -->|"HTTP on port 8000"| Server
    Server -->|"Serves UI"| Files
    Server -->|"Reads notes and config"| Files
    Server -->|"AI request"| Gemini
    Server -->|"Weather request"| Meteo
    Gemini -->|"Generated answer"| Server
    Meteo -->|"Weather data"| Server
    Server -->|"JSON or HTML response"| Browser
```

---

## Request and data flow

### Chat request sequence

```mermaid
sequenceDiagram
    actor Farmer
    participant UI as Browser UI
    participant API as FastAPI
    participant Knowledge as Local Knowledge
    participant Gemini as Google Gemini

    Farmer->>UI: Enter question and select language
    UI->>API: POST /api/chat
    API->>Knowledge: Search relevant notes
    Knowledge-->>API: Matching text
    API->>API: Add history and build prompt
    API->>Gemini: Generate answer in selected language
    Gemini-->>API: Generated answer
    API-->>UI: JSON answer
    UI-->>Farmer: Display answer and optional speech
```

### Leaf image request sequence

```mermaid
sequenceDiagram
    actor Farmer
    participant UI as Browser UI
    participant API as FastAPI
    participant Gemini as Google Gemini

    Farmer->>UI: Select crop leaf photo
    UI->>API: POST /api/disease with multipart image
    API->>API: Check image MIME type and size
    alt Invalid image
        API-->>UI: HTTP 400
    else Valid image
        API->>Gemini: Send image and disease-analysis prompt
        Gemini-->>API: Diagnosis and advice
        API-->>UI: JSON answer
    end
```

### Weather request sequence

```mermaid
sequenceDiagram
    actor Farmer
    participant UI as Browser UI
    participant API as FastAPI
    participant Geo as Open-Meteo Geocoding
    participant Forecast as Open-Meteo Forecast

    Farmer->>UI: Enter place or use location
    UI->>API: GET /api/weather
    alt Place name
        API->>Geo: Search place in India
        Geo-->>API: Latitude and longitude
    else Coordinates
        API->>API: Use browser coordinates
    end
    API->>Forecast: Request current and 8-day weather
    Forecast-->>API: Weather values
    API->>API: Add farming tips
    API-->>UI: Location, current weather, forecast
```

### Data flow summary

```mermaid
flowchart LR
    Input["User Input"] --> Validate["Validate"]
    Validate --> Route["Select API Route"]
    Route --> Local["Read Local Data"]
    Route --> External["Call External Service"]
    Local --> Combine["Combine Context"]
    External --> Combine
    Combine --> Response["Create Response"]
    Response --> Browser["Render in Browser"]
```

---

## Technology stack

| Layer | Technology | Purpose |
|---|---|---|
| Backend | Python 3 | Application programming language |
| Web framework | FastAPI | API routes and request validation |
| Server | Uvicorn | Runs the ASGI application |
| Frontend | HTML, CSS, JavaScript | Browser interface and interactions |
| AI | Google Gemini via `google-genai` | Multilingual farming answers |
| Weather | Open-Meteo APIs | Geocoding and forecast data |
| HTTP client | `httpx` | Async external API calls |
| Environment | `python-dotenv` | Loads `.env` values |
| Upload support | `python-multipart` | Handles image uploads |
| Static serving | FastAPI `StaticFiles` | Serves `static/index.html` and assets |

---

## Project structure

```text
Krishi Sathi/
├── main.py                    # FastAPI application and endpoints
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── .env                       # Local secrets, not committed
├── knowledge/
│   └── README.md              # Trusted-note instructions
├── static/
│   ├── index.html             # Browser application
│   └── images/
│       ├── hero.svg
│       ├── hero.jpg
│       ├── krishisathi-language-preview.png
│       ├── krishisathi-ask.png
│       ├── krishisathi-leaf-check.png
│       ├── krishisathi-crop-choice.png
│       ├── krishisathi-weather.png
│       └── krishisathi-crop-guide.png
└── docs/
    └── images/
        └── krishisathi-preview.svg
```

### Main files

| File | Purpose |
|---|---|
| `main.py` | Defines API endpoints, AI prompt rules, crop data, weather processing, and static-file serving |
| `static/index.html` | Contains the interface, styles, language selector, voice logic, and API calls |
| `requirements.txt` | Lists Python packages required by the application |
| `knowledge/` | Stores trusted local farming text used by chat retrieval |
| `irrigation.json` | Stores FAO crop stages, Kc values, soil triggers, method efficiencies, and source metadata |
| `.env` | Stores the Gemini API key and optional model name |

---

## API reference

The API is defined in `main.py`.

| Method | Endpoint | Input | Output |
|---|---|---|---|
| `POST` | `/api/chat` | JSON message, language, history | AI answer |
| `POST` | `/api/disease` | Multipart photo or three camera frames and language | Leaf-analysis answer |
| `GET` | `/api/guide` | Crop and language | Cultivation guide |
| `GET` | `/api/recommend` | Season, soil, water, pH | Ranked crop recommendations |
| `GET` | `/api/weather` | Place name or coordinates | Current weather and 8-day forecast |
| `POST` | `/api/irrigation` | Crop, sowing date, soil, method, location | Seven-day irrigation plan |

### Chat

```http
POST /api/chat
Content-Type: application/json
```

```json
{
  "message": "When should I water wheat?",
  "lang": "English",
  "history": []
}
```

### Disease check

```http
POST /api/disease
Content-Type: multipart/form-data
```

Fields:

- `photo`: one image file for the existing upload flow
- `photos`: three JPEG files for camera mode
- `lang`: language name

One uploaded photo may be up to 8 MB. Three camera frames must total under 4 MB.
Every upload must have an image MIME type.

### Crop guide

```http
GET /api/guide?crop=Rice&lang=English
```

### Crop recommendation

```http
GET /api/recommend?season=kharif&soil=loam&water=2&ph=6.5
```

### Government scheme check

```http
POST /api/schemes
Content-Type: application/json

{
  "state": "Odisha",
  "land_holding": 1.5,
  "farmer_category": "small_marginal",
  "crop": "Rice"
}
```

The response contains only schemes from `schemes.json`, with each scheme's
`last_verified` date and official link. It is a preliminary check; the official
scheme page or state agriculture department must confirm current eligibility.

### Fertilizer calculation

```http
POST /api/fertilizer
Content-Type: application/json

{
  "crop": "Rice",
  "area": 1,
  "unit": "acre",
  "soil_test_n": 20,
  "soil_test_p": 10,
  "soil_test_k": 15
}
```

The response uses only doses stored in `fertilizers.json`. It reports total urea,
DAP and MOP quantities, the split application schedule, and the recommendation
source. Soil-test values are interpreted as available kg/ha.

The crop table uses:

- `season`: `kharif`, `rabi`, or `zaid`
- `soil`: a soil keyword such as `loam`, `black`, `red`, or `sandy`
- `water`: an availability level from 1 to 3
- `ph`: a soil pH value

### Irrigation plan

```http
POST /api/irrigation
Content-Type: application/json

{
  "crop": "Rice",
  "sowing_date": "2026-12-01",
  "soil_type": "loam",
  "irrigation_method": "drip",
  "location": "Pune"
}
```

For browser geolocation, send both coordinates instead of a location name:

```json
{
  "crop": "Rice",
  "sowing_date": "2026-12-01",
  "soil_type": "loam",
  "irrigation_method": "drip",
  "location": "",
  "lat": 18.5204,
  "lon": 73.8567
}
```

The response uses only crop stage and Kc values stored in `irrigation.json`.
It reports the current crop stage, each forecast day's rain, reference
evapotranspiration, crop water need, action (`water` or `wait`) and reason.
The source link is included in the response.

### Weather

By place:

```http
GET /api/weather?place=Pune
```

By coordinates:

```http
GET /api/weather?lat=18.5204&lon=73.8567
```

---

## Local setup

### Requirements

- Python 3.10 or later
- Internet access
- A Google Gemini API key
- A modern browser such as Chrome or Edge

### Windows setup

Open PowerShell in the project folder.

```powershell
py -3 -m venv venv
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create `.env`:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-flash-latest
```

Start the server:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Open:

```text
http://127.0.0.1:8000
```

### macOS or Linux setup

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Create `.env` in the project root before starting the server.

---

## Configuration

| Variable | Required | Default | Description |
|---|---:|---|---|
| `GEMINI_API_KEY` | Yes | None | Google Gemini API key |
| `GEMINI_MODEL` | No | `gemini-flash-latest` | Gemini model used by the application |

Never commit `.env`, API keys, or credentials.

---

## Trusted knowledge

The chat endpoint searches text files in `knowledge/` and adds the best matching content to the Gemini prompt.

To add a knowledge file:

1. Create a `.txt` file in `knowledge/`.
2. Write short, factual farming sections.
3. Separate sections with a blank line.
4. Use trustworthy sources such as ICAR, state agriculture departments, or local Krishi Vigyan Kendra material.

Example:

```text
Wheat irrigation

Wheat generally needs irrigation at critical stages such as crown root initiation,
tillering, flowering, and grain filling. Local soil and rainfall conditions may change the schedule.
```

The retrieval logic:

1. Splits the farmer's question into words.
2. Splits each knowledge file into paragraphs.
3. Counts matching words.
4. Selects the highest-scoring paragraphs.
5. Adds them to the prompt.

---

## Testing and verification

Start the application, then run these checks.

### Check the web page

```powershell
curl.exe -sS -o NUL -w '%{http_code}' http://127.0.0.1:8000/
```

Expected status: `200`.

### Check crop recommendation

```powershell
curl.exe -sS "http://127.0.0.1:8000/api/recommend?season=kharif&soil=loam&water=2&ph=6.5"
```

### Check weather

```powershell
curl.exe -sS "http://127.0.0.1:8000/api/weather?place=Pune"
```

### Check irrigation planner

```powershell
curl.exe -sS -H "Content-Type: application/json" `
  -d '{\"crop\":\"Rice\",\"sowing_date\":\"2026-12-01\",\"soil_type\":\"loam\",\"irrigation_method\":\"drip\",\"location\":\"Pune\"}' `
  http://127.0.0.1:8000/api/irrigation
```

Expected output:

- `current_stage` based on the sowing date
- Seven forecast days
- `action` set to `water` or `wait`
- A reason for every day
- `soil_moisture_advice`
- The FAO source link

### Check chat

```powershell
curl.exe -sS -H "Content-Type: application/json" -d '{\"message\":\"When should I irrigate wheat?\",\"lang\":\"English\",\"history\":[]}' http://127.0.0.1:8000/api/chat
```

This chat check requires a valid `GEMINI_API_KEY`.

### Check camera-frame upload

Use three JPEG files and send all three in one multipart request:

```powershell
curl.exe -F "photos=@frame1.jpg;type=image/jpeg" `
  -F "photos=@frame2.jpg;type=image/jpeg" `
  -F "photos=@frame3.jpg;type=image/jpeg" `
  -F "lang=English" `
  http://127.0.0.1:8000/api/disease
```

This check requires a valid `GEMINI_API_KEY`.

### Test live camera in the browser

1. Open `http://127.0.0.1:8000` locally or the HTTPS Vercel URL.
2. Open the **Leaf check** section.
3. Click **Open camera** and allow camera access.
4. Confirm the live preview opens with the rear camera on a phone.
5. Click **Switch camera**, then **Stop camera**.
6. Reopen the camera, hold one leaf steady in good light, and click **Scan leaf**.
7. Confirm three frames are captured over about three seconds and the result shows
   likely disease, confidence, symptoms, treatment, and prevention.
8. Test a blurry, dark, unclear, or non-leaf image and confirm the app asks for a
   new scan instead of guessing.
9. Leave the Leaf check section and confirm the camera stops.
10. Test the existing **Choose photo** flow with a normal image.

Camera access requires a secure context (`https://` on Vercel or
`http://localhost` locally). It does not work on a plain HTTP network address.

---

## Security and safety

### API key protection

- Keep `GEMINI_API_KEY` in `.env`.
- Never place a key in `static/index.html` or `main.py`.
- Never commit `.env`.
- Rotate an exposed key immediately.

### File upload protection

The disease endpoint:

- Requires an image MIME type.
- Accepts one photo up to 8 MB or exactly three camera frames totaling under 4 MB.
- Sends the validated frames to Gemini only after validation.

### Agricultural safety

Krishi Sathi is an assistance tool, not a replacement for a qualified agricultural expert. The system instruction tells Gemini:

- Not to guess pesticide doses
- To follow the product label
- To confirm uncertain advice with a local Krishi Vigyan Kendra or Kisan Call Centre

The Kisan Call Centre number shown by the app is `1800-180-1551`.

---

## Troubleshooting

### `GEMINI_API_KEY` error

Confirm that `.env` exists in the project root and contains:

```dotenv
GEMINI_API_KEY=your_key
```

Restart Uvicorn after editing `.env`.

### Model not found

Confirm `GEMINI_MODEL` is available to your API key. Try:

```dotenv
GEMINI_MODEL=gemini-flash-latest
```

Restart the server.

### Port already in use

Run on another port:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8001
```

Open `http://127.0.0.1:8001`.

### Weather is unavailable

- Check internet access.
- Try a district or town name.
- Confirm the Open-Meteo APIs are reachable.
- If using coordinates, allow browser location access.

### Voice input does not work

Browser speech recognition support varies. Chrome and Edge generally provide the best support. If it is unavailable, type the question instead.

### Browser cannot load the app

Confirm Uvicorn is running and open:

```text
http://127.0.0.1:8000
```

If the server started on a different port, use that port in the browser URL.

---

## Demo video

Watch the complete Krishi Sathi demonstration:

**[Open the Google Drive demo video](https://drive.google.com/file/d/1bJujClZAAC3rv_mG6j6TXkt6By6u0i8p/view?usp=sharing)**

---

