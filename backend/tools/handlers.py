"""
Tool call handlers — mock implementations for Phase 1.
Each function maps 1-to-1 with a tool name in definitions.py.
Replace the mock data with real API calls in Phase 2.
"""

import json


# ── Mock data ─────────────────────────────────────────────────────────────────

_DESTINATION_DATA = {
    "paris": {
        "best_time": "April–June, September–October",
        "currency": "Euro (EUR)",
        "language": "French",
        "attractions": ["Eiffel Tower", "Louvre Museum", "Notre-Dame Cathedral", "Montmartre"],
        "visa_info": "Schengen visa required for non-EU citizens",
    },
    "tokyo": {
        "best_time": "March–May (cherry blossoms), October–November",
        "currency": "Japanese Yen (JPY)",
        "language": "Japanese",
        "attractions": ["Senso-ji Temple", "Shibuya Crossing", "Tsukiji Market", "Shinjuku"],
        "visa_info": "Visa-free for many nationalities (up to 90 days)",
    },
    "bali": {
        "best_time": "April–October (dry season)",
        "currency": "Indonesian Rupiah (IDR)",
        "language": "Balinese, Indonesian",
        "attractions": ["Ubud Monkey Forest", "Tanah Lot", "Seminyak Beach", "Mount Batur"],
        "visa_info": "Visa on arrival available for most nationalities",
    },
    "new york": {
        "best_time": "April–June, September–November",
        "currency": "US Dollar (USD)",
        "language": "English",
        "attractions": ["Central Park", "Times Square", "MoMA", "Brooklyn Bridge"],
        "visa_info": "ESTA or US visa required for most visitors",
    },
}

_BUDGET_DATA = {
    "budget": {"low": 40, "high": 80, "description": "Hostels, street food, public transport"},
    "mid-range": {"low": 100, "high": 200, "description": "3-star hotels, restaurants, mix of transport"},
    "luxury": {"low": 300, "high": 600, "description": "5-star hotels, fine dining, private transfers"},
}


# ── Handlers ──────────────────────────────────────────────────────────────────

def _get_destination_info(destination: str) -> dict:
    key = destination.lower().strip()
    if key in _DESTINATION_DATA:
        return {"destination": destination, **_DESTINATION_DATA[key]}
    # Fallback for unknown destinations
    return {
        "destination": destination,
        "note": (
            f"Detailed mock data for '{destination}' is not available yet. "
            "In Phase 2 this will fetch live data from a travel API."
        ),
        "best_time": "Check local travel guides for seasonal recommendations",
        "currency": "Check xe.com for current exchange rates",
        "language": "Check official tourism website for language information",
        "attractions": ["Contact local tourism board for top recommendations"],
        "visa_info": "Check your government's travel advisory for visa requirements",
    }


def _estimate_budget(destination: str, travel_style: str, duration_days: int) -> dict:
    style_info = _BUDGET_DATA.get(travel_style, _BUDGET_DATA["mid-range"])
    daily_low = style_info["low"]
    daily_high = style_info["high"]

    # Simple regional cost multiplier (mock)
    multipliers = {"paris": 1.3, "tokyo": 1.1, "new york": 1.4, "bali": 0.7}
    key = destination.lower().strip()
    multiplier = multipliers.get(key, 1.0)

    return {
        "destination": destination,
        "travel_style": travel_style,
        "duration_days": duration_days,
        "style_description": style_info["description"],
        "estimated_daily_usd": {"low": int(daily_low * multiplier), "high": int(daily_high * multiplier)},
        "estimated_total_usd": {
            "low": int(daily_low * multiplier * duration_days),
            "high": int(daily_high * multiplier * duration_days),
        },
        "note": "These are rough estimates. Flights are not included.",
    }


# ── Dispatcher ────────────────────────────────────────────────────────────────

def handle_tool_call(tool_name: str, tool_input: dict) -> str:
    """Route a tool call to the correct handler and return a JSON string result."""
    try:
        if tool_name == "get_destination_info":
            result = _get_destination_info(**tool_input)
        elif tool_name == "estimate_budget":
            result = _estimate_budget(**tool_input)
        else:
            result = {"error": f"Unknown tool: {tool_name}"}
    except Exception as e:
        result = {"error": str(e)}

    return json.dumps(result)
