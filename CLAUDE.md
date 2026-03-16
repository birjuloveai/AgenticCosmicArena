# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup & Running

```bash
cd tripplanner
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add ANTHROPIC_API_KEY

# Run interactive mode
python main.py

# Run demo mode (3 predefined queries, good for testing)
python main.py demo
```

There is no test suite — use demo mode for manual validation.

## Architecture

The project is a stateless Python AI agent for trip planning (SF, March 23-27, 2026, Anthropic workshop). Four core modules with strict separation of concerns:

- **[config.py](tripplanner/config.py)** — Model ID, max tokens, hardcoded trip metadata (`TRIP_CONTEXT`), and the `SYSTEM_PROMPT` that instructs Claude to focus on SF/Mission/SoMa.
- **[tools.py](tripplanner/tools.py)** — Tool JSON schemas (passed to Claude) + mock implementations + `execute_tool()` dispatcher. Five tools: `search_flights`, `search_hotels`, `get_weather_forecast`, `search_restaurants`, `build_itinerary`. All return mock data.
- **[agent.py](tripplanner/agent.py)** — Manual agentic loop in `run_trip_planner(query)`. Sends query to Claude, handles `tool_use` stop reason by calling `execute_tool()` and appending results to messages, loops until `end_turn`.
- **[main.py](tripplanner/main.py)** — CLI entry point. Interactive REPL or demo mode. Uses Rich for terminal formatting.

**Data flow:** `main.py` → `agent.py:run_trip_planner()` → Claude API ↔ `tools.py:execute_tool()` → final text response.

**Key constraint:** The loop is stateless — no memory between queries. Each call to `run_trip_planner()` starts fresh.

## Extending the Project

The roadmap (see [memory/project_tripplanner.md](memory/project_tripplanner.md)) calls for:
- Replacing mock tools with real APIs (Amadeus for flights, Booking.com for hotels, OpenWeather, Yelp/Google Places)
- Adding multi-turn memory (conversation context across queries)
- Multi-agent orchestration (specialized sub-agents per domain)

When adding tools, follow the existing pattern: add the JSON schema to the `TOOLS` list in `tools.py`, implement the function, and add a case to `execute_tool()`.
