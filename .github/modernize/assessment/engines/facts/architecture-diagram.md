# Architecture Diagram

KrishiSathi AI is a FastAPI application with a static browser frontend. It uses
deterministic JSON data for selected features and external APIs for AI, weather,
reverse geocoding, and directions.

## Application Architecture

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

### Technology Stack Summary

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Browser | HTML, CSS, JavaScript | Current browser APIs | User interface and browser features |
| Application | Python | 3.10 or later | Backend runtime |
| Web framework | FastAPI | Requirements version | REST endpoints and uploads |
| Server | Uvicorn | Requirements version | ASGI development server |
| Validation | Pydantic | Requirements version | Request validation |
| AI | Google Gemini SDK | Requirements version | Generated answers and leaf analysis |
| Weather | Open-Meteo | External API | Weather and evapotranspiration |
| Configuration | python-dotenv | Requirements version | Environment variables |

### Data Storage and External Services

The app has no database. Deterministic application data is stored in JSON files,
while trusted chat notes are plain text files in `knowledge/`. Gemini generates
chat, guide, and leaf answers. Open-Meteo supplies weather and forecast data.
BigDataCloud converts coordinates to readable locations. Google Maps opens
directions and fallback searches.

### Key Architectural Decisions

- Keeps the frontend in a single static HTML file with no Node.js build step.
- Uses JSON files for source-backed values that AI must not invent.
- Uses FastAPI route handlers with Pydantic request validation.
- Uses browser camera, geolocation, speech recognition, and speech synthesis.

## Component Relationships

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

### Component Inventory

| Component | Layer | Type | Responsibility |
|---|---|---|---|
| Browser UI | Presentation | HTML and JavaScript | Collects input and calls API endpoints |
| Tabs and Forms | Presentation | DOM controls | Handles feature-specific inputs |
| API Routes | API | FastAPI routes | Handles chat, disease, weather, schemes, fertilizer, irrigation, and nearby help |
| Pydantic Models | API | Request models | Validates required fields and allowed values |
| Haversine and Stage Helpers | Logic | Python functions | Calculates distance and crop stage |
| JSON Stores | Data | JSON files | Supplies source-backed application data |
| Gemini API | External | AI service | Generates language-specific answers |
| Open-Meteo | External | Weather API | Supplies forecast and evapotranspiration |
| BigDataCloud | External | Geocoding API | Converts coordinates to a location name |
| Google Maps | External | Maps service | Opens directions and search fallback links |
