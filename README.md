# ✈️ AI Travel Planner

A full-stack travel planning agent built with **React + Vite** (frontend) and **Python FastAPI + Anthropic SDK** (backend). The agent uses Claude with tool use to answer travel questions, suggest itineraries, and estimate budgets.

---

## Project Structure

```
travel-planner/
├── backend/
│   ├── main.py              # FastAPI server + /chat endpoint
│   ├── agent.py             # Agentic loop (Anthropic SDK)
│   ├── tools/
│   │   ├── definitions.py   # Tool schemas (what Claude can call)
│   │   └── handlers.py      # Tool implementations (mock → real APIs)
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── hooks/useChat.js          # API state management
    │   └── components/
    │       ├── Header.jsx
    │       ├── MessageList.jsx
    │       ├── Message.jsx
    │       └── ChatInput.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
```

---

## Quick Start

### 1. Backend

```bash
cd backend
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env

pip install -r requirements.txt
uvicorn main:app --reload
# API running at http://localhost:8000
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
# UI running at http://localhost:5173
```

Open http://localhost:5173 and start chatting!

---

## How It Works

```
User types message
      │
      ▼
React UI (useChat hook)
      │  POST /api/chat  { messages: [...] }
      ▼
FastAPI /chat endpoint
      │
      ▼
agent.py — agentic loop
      │
      ├─► Claude API (claude-sonnet-4-6)
      │         │ stop_reason == "tool_use"
      │         ▼
      │   tools/handlers.py  (mock data → real APIs in Phase 2)
      │         │ tool_result
      │         ▼
      └─► Claude API (with tool results)
                │ stop_reason == "end_turn"
                ▼
      FastAPI returns { reply, messages }
      │
      ▼
React UI renders Markdown reply
```

---

## Roadmap

### ✅ Phase 1 — Foundation (current)
- [x] FastAPI backend with stateless `/chat` endpoint
- [x] Anthropic agentic loop with tool-use pattern
- [x] Mock tools: `get_destination_info`, `estimate_budget`
- [x] React + Vite chat UI with Markdown rendering
- [x] Typing indicator, quick-start suggestions, error handling

### 🔜 Phase 2 — Real Data
- [ ] **Weather tool** — OpenWeatherMap API for current conditions & forecasts
- [ ] **Flight search** — Amadeus or Skyscanner API
- [ ] **Hotel search** — Booking.com or Hotels API
- [ ] **Points of interest** — Google Places API
- [ ] Replace mock tool handlers with live API calls

### 🔜 Phase 3 — Richer UX
- [ ] **Itinerary card view** — structured day-by-day plan alongside chat
- [ ] **Interactive map** — Leaflet.js / Mapbox with pinned attractions
- [ ] **Conversation persistence** — localStorage or IndexedDB
- [ ] **Export to PDF** — download the generated itinerary

### 🔜 Phase 4 — Advanced Agent
- [ ] **Multi-agent** — specialist sub-agents (flights, hotels, activities)
- [ ] **Memory** — remember user preferences across sessions
- [ ] **Streaming** — stream token-by-token responses for faster perceived latency
- [ ] **User accounts** — save and share itineraries

---

## Adding a New Tool

1. **Define the schema** in `backend/tools/definitions.py`:
```python
{
    "name": "get_weather",
    "description": "Get current weather for a city",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": { "type": "string" }
        },
        "required": ["city"]
    }
}
```

2. **Implement the handler** in `backend/tools/handlers.py`:
```python
def _get_weather(city: str) -> dict:
    # Call your weather API here
    return { "city": city, "temp": 22, "condition": "Sunny" }
```

3. **Register it** in the `handle_tool_call` dispatcher (same file).

4. That's it — Claude will automatically start using the new tool.

---

## Tech Stack

| Layer     | Technology                        |
|-----------|-----------------------------------|
| LLM       | Claude (claude-sonnet-4-6)        |
| Agent SDK | Anthropic Python SDK (`anthropic`) |
| Backend   | FastAPI + Uvicorn                 |
| Frontend  | React 18 + Vite                   |
| Styling   | Inline styles (CSS variables)     |
| Markdown  | react-markdown                    |
