# Architecture Diagram

Krishi Sathi is a small FastAPI application with a static browser interface. It uses Gemini for generated answers and Open-Meteo for weather data.

## Application Architecture

<!-- mermaid-checked: no \n, no em-dash/en-dash, no {} in labels, subgraphs are id["label"], arrows are -->|"label"|, all subgraphs closed by end, ids unique -->
```mermaid
flowchart TD
    subgraph Client["Client Layer"]
        Browser["Web Browser"]
        UI["Static HTML and JavaScript"]
    end
    subgraph App["FastAPI Application"]
        Routes["API Routes"]
        Chat["Chat and Retrieval"]
        Crop["Crop Recommendation"]
        Weather["Weather Adapter"]
    end
    subgraph Local["Local Resources"]
        Notes[("Knowledge Text Files")]
        Env[("Environment Configuration")]
    end
    subgraph External["External Services"]
        Gemini["Google Gemini API"]
        Meteo["Open-Meteo APIs"]
    end

    Browser -->|"opens app"| UI
    UI -->|"HTTP requests"| Routes
    Routes -->|"chat and guide"| Chat
    Routes -->|"crop lookup"| Crop
    Routes -->|"forecast request"| Weather
    Chat -->|"retrieves context"| Notes
    Chat -->|"generates answer"| Gemini
    Weather -->|"geocoding and forecast"| Meteo
    Routes -->|"reads settings"| Env
```

### Technology Stack Summary

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Browser | HTML, CSS, JavaScript | Current browser APIs | User interface and speech features |
| Application | Python | 3.10 or later | Backend runtime |
| Web framework | FastAPI | Requirements version | REST endpoints and file uploads |
| Server | Uvicorn | Requirements version | ASGI development server |
| AI | Google Gemini SDK | Requirements version | Generated farming guidance |
| Weather | Open-Meteo | External API | Geocoding and forecasts |
| Configuration | python-dotenv | Requirements version | Local environment variables |

### Data Storage & External Services

The app has no database. Trusted farming notes are plain `.txt` files in `knowledge/`, and secrets are read from `.env`. Gemini handles generated text and image analysis. Open-Meteo supplies place coordinates and weather forecasts.

### Key Architectural Decisions

- Uses FastAPI route handlers with a thin static frontend.
- Retrieves trusted local notes before AI chat requests.
- Keeps API keys and model configuration outside source code.

## Component Relationships

<!-- mermaid-checked: no \n, no em-dash/en-dash, no {} in labels, subgraphs are id["label"], arrows are -->|"label"|, all subgraphs closed by end, ids unique -->
```mermaid
flowchart LR
    subgraph PresentationLayer["Presentation"]
        cBrowser["Browser"]
        cStatic["Static Interface"]
    end
    subgraph ApiLayer["API Layer"]
        cChat["Chat Endpoint"]
        cDisease["Disease Endpoint"]
        cGuide["Guide Endpoint"]
        cRecommend["Recommendation Endpoint"]
        cWeather["Weather Endpoint"]
    end
    subgraph LogicLayer["Application Logic"]
        cAsk["AI Request Helper"]
        cRetrieve["Knowledge Retrieval"]
        cCrops["Crop Matching"]
        cForecast["Forecast Processing"]
    end
    subgraph InfraLayer["External Services"]
        cGemini["Gemini"]
        cMeteo["Open-Meteo"]
    end

    cBrowser -->|"user action"| cStatic
    cStatic -->|"REST request"| cChat
    cStatic -->|"multipart upload"| cDisease
    cStatic -->|"GET request"| cGuide
    cStatic -->|"GET request"| cRecommend
    cStatic -->|"GET request"| cWeather
    cChat -->|"build prompt"| cRetrieve
    cChat -->|"generate response"| cAsk
    cDisease -->|"image and prompt"| cAsk
    cGuide -->|"crop prompt"| cAsk
    cRecommend -->|"field inputs"| cCrops
    cWeather -->|"coordinates"| cForecast
    cAsk -->|"AI generation"| cGemini
    cForecast -->|"weather APIs"| cMeteo
```

### Component Inventory

| Component | Layer | Type | Responsibility |
|---|---|---|---|
| Static Interface | Presentation | HTML and JavaScript | Collects user input and calls API endpoints |
| Chat Endpoint | API | FastAPI route | Builds a conversational prompt |
| Disease Endpoint | API | FastAPI route | Validates and sends a leaf image |
| Guide Endpoint | API | FastAPI route | Creates a crop guide prompt |
| Recommendation Endpoint | API | FastAPI route | Returns crop matches |
| Weather Endpoint | API | FastAPI route | Gets location and forecast data |
| AI Request Helper | Logic | Python function | Calls Gemini with safety instructions |
| Knowledge Retrieval | Logic | Python function | Scores trusted local note chunks |
| Crop Matching | Logic | Python function | Filters and scores crops |
| Forecast Processing | Logic | Python function | Formats weather and field-work tips |
