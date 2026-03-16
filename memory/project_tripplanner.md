---
name: Trip Planner Project
description: Stateless Python trip planner agent using Anthropic Claude API, located in tripplanner/ folder
type: project
---

Initial stateless boilerplate built in tripplanner/ folder.

**Why:** User wants to build a multi-agent, multi-turn autonomous trip planner for a team visit to SFO (March 23-29, 2026) for an Anthropic Forward Deployed Engineers Workshop. Starting simple, building up.

**How to apply:** When extending this project, preserve the config/tools/agent/main.py split. Next steps: add real API integrations (Amadeus flights, Booking.com hotels), multi-turn memory, multi-agent orchestration.

Trip context:
- Destination: San Francisco, CA (SFO)
- Dates: March 23–29, 2026
- Purpose: Anthropic Workshop — Forward Deployed Engineers
- Workshop focus: Building end-to-end solutions with Anthropic tools and platform

Project structure:
- tripplanner/config.py — MODEL, system prompt, trip constants
- tripplanner/tools.py — 5 mock tools + dispatcher (search_flights, search_hotels, get_weather_forecast, search_restaurants, build_itinerary)
- tripplanner/agent.py — stateless run_trip_planner() with manual agentic loop
- tripplanner/main.py — CLI with interactive + demo modes
