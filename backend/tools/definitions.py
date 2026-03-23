"""
Tool definitions for the travel planning agent.
Phase 1: Mock tools to demonstrate tool-use pattern without external APIs.
Phase 2+: Replace mock implementations with real API calls.
"""

TRAVEL_TOOLS = [
    {
        "name": "get_destination_info",
        "description": (
            "Get general information about a travel destination including best time to visit, "
            "local currency, language, and top attractions."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "destination": {
                    "type": "string",
                    "description": "City or country name, e.g. 'Paris' or 'Japan'",
                }
            },
            "required": ["destination"],
        },
    },
    {
        "name": "estimate_budget",
        "description": (
            "Estimate the daily travel budget for a destination based on travel style "
            "(budget, mid-range, luxury)."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "destination": {
                    "type": "string",
                    "description": "City or country name",
                },
                "travel_style": {
                    "type": "string",
                    "enum": ["budget", "mid-range", "luxury"],
                    "description": "The traveler's preferred spending level",
                },
                "duration_days": {
                    "type": "integer",
                    "description": "Number of days for the trip",
                },
            },
            "required": ["destination", "travel_style", "duration_days"],
        },
    },
    # ── Phase 2 tools (uncomment and implement when ready) ──────────────────
    # {
    #     "name": "get_weather",
    #     "description": "Get current weather and forecast for a destination.",
    #     "input_schema": { ... }
    # },
    # {
    #     "name": "search_flights",
    #     "description": "Search for available flights between two cities.",
    #     "input_schema": { ... }
    # },
    # {
    #     "name": "search_hotels",
    #     "description": "Search for hotels at a destination.",
    #     "input_schema": { ... }
    # },
]
