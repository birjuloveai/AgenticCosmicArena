"""
Trip Planner Tools (mock implementations for boilerplate)
Replace with real API integrations (Amadeus, Google Hotels, OpenWeather, etc.)
"""

import json
from datetime import datetime


# ── Tool schemas for Claude ──────────────────────────────────────────────────

TOOL_DEFINITIONS = [
    {
        "name": "search_flights",
        "description": "Search for available flights to/from a destination. Returns flight options with prices and times.",
        "input_schema": {
            "type": "object",
            "properties": {
                "origin": {"type": "string", "description": "Departure city or airport code"},
                "destination": {"type": "string", "description": "Arrival city or airport code"},
                "date": {"type": "string", "description": "Travel date in YYYY-MM-DD format"},
                "passengers": {"type": "integer", "description": "Number of passengers", "default": 1},
            },
            "required": ["origin", "destination", "date"],
        },
    },
    {
        "name": "search_hotels",
        "description": "Search for hotels near a location. Returns options with pricing and amenities.",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "City or neighborhood to search near"},
                "check_in": {"type": "string", "description": "Check-in date YYYY-MM-DD"},
                "check_out": {"type": "string", "description": "Check-out date YYYY-MM-DD"},
                "guests": {"type": "integer", "description": "Number of guests", "default": 1},
                "max_price_per_night": {"type": "number", "description": "Maximum budget per night in USD"},
            },
            "required": ["location", "check_in", "check_out"],
        },
    },
    {
        "name": "get_weather_forecast",
        "description": "Get the weather forecast for a location and date range.",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "City name"},
                "start_date": {"type": "string", "description": "Start date YYYY-MM-DD"},
                "end_date": {"type": "string", "description": "End date YYYY-MM-DD"},
            },
            "required": ["location", "start_date", "end_date"],
        },
    },
    {
        "name": "search_restaurants",
        "description": "Find restaurant recommendations near a location.",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "Neighborhood or address in SF"},
                "cuisine": {"type": "string", "description": "Type of cuisine (optional)"},
                "group_size": {"type": "integer", "description": "Number of diners"},
                "budget": {"type": "string", "description": "Budget level: budget / mid / upscale"},
            },
            "required": ["location"],
        },
    },
    {
        "name": "save_trip_note",
        "description": (
            "Save an important fact, decision, or preference to memory so it is "
            "available in future queries this session. Use this whenever the user "
            "confirms a choice (hotel, dates, budget, dietary needs, etc.) or shares "
            "context you should remember."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "note": {
                    "type": "string",
                    "description": "The fact or decision to remember, written as a clear sentence.",
                },
            },
            "required": ["note"],
        },
    },
    {
        "name": "build_itinerary",
        "description": "Generate a structured day-by-day itinerary for the trip.",
        "input_schema": {
            "type": "object",
            "properties": {
                "destination": {"type": "string", "description": "Trip destination"},
                "start_date": {"type": "string", "description": "Trip start date YYYY-MM-DD"},
                "end_date": {"type": "string", "description": "Trip end date YYYY-MM-DD"},
                "team_size": {"type": "integer", "description": "Number of team members"},
                "workshop_days": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of dates (YYYY-MM-DD) when workshop is scheduled",
                },
                "interests": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Team interests for free-time activities",
                },
            },
            "required": ["destination", "start_date", "end_date"],
        },
    },
]


# ── Mock tool implementations ────────────────────────────────────────────────

def search_flights(origin: str, destination: str, date: str, passengers: int = 1) -> dict:
    """Mock flight search — replace with Amadeus or similar API."""
    return {
        "results": [
            {
                "airline": "United Airlines",
                "flight": "UA 237",
                "origin": origin.upper(),
                "destination": "SFO",
                "departure": f"{date} 07:30",
                "arrival": f"{date} 10:45",
                "duration": "5h 15m",
                "price_per_person": 389,
                "total_price": 389 * passengers,
                "class": "Economy",
                "stops": 0,
            },
            {
                "airline": "Delta",
                "flight": "DL 1820",
                "origin": origin.upper(),
                "destination": "SFO",
                "departure": f"{date} 11:00",
                "arrival": f"{date} 14:20",
                "duration": "5h 20m",
                "price_per_person": 342,
                "total_price": 342 * passengers,
                "class": "Economy",
                "stops": 0,
            },
            {
                "airline": "Southwest",
                "flight": "WN 3045",
                "origin": origin.upper(),
                "destination": "SFO",
                "departure": f"{date} 15:45",
                "arrival": f"{date} 19:10",
                "duration": "5h 25m",
                "price_per_person": 278,
                "total_price": 278 * passengers,
                "class": "Economy",
                "stops": 1,
            },
        ],
        "searched_at": datetime.now().isoformat(),
        "note": "Prices are estimates. Book early for best rates.",
    }


def search_hotels(location: str, check_in: str, check_out: str,
                  guests: int = 1, max_price_per_night: float = None) -> dict:
    """Mock hotel search — replace with Booking.com or Hotels.com API."""
    hotels = [
        {
            "name": "Hotel Zetta San Francisco",
            "address": "55 5th St, SoMa, San Francisco",
            "stars": 4,
            "price_per_night": 249,
            "amenities": ["WiFi", "Fitness center", "Restaurant", "Business center"],
            "distance_to_anthropic": "0.4 miles",
            "rating": 4.4,
            "available": True,
        },
        {
            "name": "The Mosser Hotel",
            "address": "54 4th St, SoMa, San Francisco",
            "stars": 3,
            "price_per_night": 159,
            "amenities": ["WiFi", "Concierge"],
            "distance_to_anthropic": "0.5 miles",
            "rating": 3.9,
            "available": True,
        },
        {
            "name": "Marriott Marquis San Francisco",
            "address": "780 Mission St, SoMa, San Francisco",
            "stars": 4,
            "price_per_night": 329,
            "amenities": ["WiFi", "Pool", "Spa", "Restaurant", "Bar", "Concierge"],
            "distance_to_anthropic": "0.2 miles",
            "rating": 4.6,
            "available": True,
        },
    ]

    if max_price_per_night:
        hotels = [h for h in hotels if h["price_per_night"] <= max_price_per_night]

    return {
        "location": location,
        "check_in": check_in,
        "check_out": check_out,
        "guests": guests,
        "results": hotels,
    }


def get_weather_forecast(location: str, start_date: str, end_date: str) -> dict:
    """Mock weather forecast — replace with OpenWeather or WeatherAPI."""
    return {
        "location": location,
        "forecast": [
            {"date": "2026-03-23", "condition": "Partly cloudy", "high_f": 62, "low_f": 52, "rain_chance": 20},
            {"date": "2026-03-24", "condition": "Sunny", "high_f": 65, "low_f": 54, "rain_chance": 5},
            {"date": "2026-03-25", "condition": "Sunny", "high_f": 67, "low_f": 55, "rain_chance": 5},
            {"date": "2026-03-26", "condition": "Overcast", "high_f": 60, "low_f": 51, "rain_chance": 35},
            {"date": "2026-03-27", "condition": "Light rain", "high_f": 58, "low_f": 50, "rain_chance": 70},
            {"date": "2026-03-28", "condition": "Partly cloudy", "high_f": 61, "low_f": 52, "rain_chance": 25},
            {"date": "2026-03-29", "condition": "Sunny", "high_f": 64, "low_f": 53, "rain_chance": 10},
        ],
        "summary": "Typical SF late-March weather — mild with a mix of sun and clouds. Pack a light jacket.",
    }


def search_restaurants(location: str, cuisine: str = None,
                        group_size: int = 4, budget: str = "mid") -> dict:
    """Mock restaurant search — replace with Yelp or Google Places API."""
    restaurants = [
        {
            "name": "Bix Restaurant",
            "cuisine": "American / Supper Club",
            "address": "56 Gold St, Jackson Square",
            "price_range": "upscale",
            "rating": 4.5,
            "group_friendly": True,
            "note": "Great for team dinners, jazz atmosphere",
        },
        {
            "name": "The Bird SF",
            "cuisine": "American / Fast Casual",
            "address": "115 New Montgomery St, SoMa",
            "price_range": "budget",
            "rating": 4.3,
            "group_friendly": True,
            "note": "Famous fried chicken sandwiches, near Anthropic",
        },
        {
            "name": "Mourad",
            "cuisine": "Moroccan / Contemporary",
            "address": "140 New Montgomery St, SoMa",
            "price_range": "upscale",
            "rating": 4.6,
            "group_friendly": True,
            "note": "Stunning space, excellent for group celebrations",
        },
        {
            "name": "Brenda's French Soul Food",
            "cuisine": "Cajun / Soul Food",
            "address": "652 Polk St, Tenderloin",
            "price_range": "mid",
            "rating": 4.4,
            "group_friendly": False,
            "note": "Best brunch in SF, expect a wait",
        },
        {
            "name": "Souvla",
            "cuisine": "Greek",
            "address": "517 Hayes St, Hayes Valley",
            "price_range": "budget",
            "rating": 4.4,
            "group_friendly": True,
            "note": "Fresh, healthy Greek bowls — quick lunch option",
        },
    ]

    if budget in ("budget", "mid", "upscale"):
        budget_map = {"budget": ["budget"], "mid": ["budget", "mid"], "upscale": ["budget", "mid", "upscale"]}
        restaurants = [r for r in restaurants if r["price_range"] in budget_map[budget]]

    return {
        "location": location,
        "group_size": group_size,
        "results": restaurants[:4],
    }


def build_itinerary(destination: str, start_date: str, end_date: str,
                    team_size: int = 4, workshop_days: list = None,
                    interests: list = None) -> dict:
    """Generate a structured itinerary skeleton."""
    workshop_days = workshop_days or ["2026-03-24", "2026-03-25", "2026-03-26", "2026-03-27"]
    interests = interests or ["tech", "food", "sightseeing"]

    return {
        "trip": {
            "destination": destination,
            "dates": f"{start_date} to {end_date}",
            "team_size": team_size,
            "theme": "Anthropic Workshop + SF Exploration",
        },
        "schedule": [
            {
                "date": "2026-03-23 (Monday)",
                "type": "arrival",
                "activities": [
                    "Arrive at SFO, check into hotel (SoMa area)",
                    "Team dinner — explore local restaurants",
                    "Brief orientation walk around Mission / SoMa neighborhood",
                ],
            },
            {
                "date": "2026-03-24 (Tuesday)",
                "type": "workshop",
                "activities": [
                    "Anthropic Workshop Day 1 — Foundations of Anthropic Platform",
                    "Lunch provided at workshop",
                    "Evening: Team debrief + dinner at SoMa restaurant",
                ],
            },
            {
                "date": "2026-03-25 (Wednesday)",
                "type": "workshop",
                "activities": [
                    "Anthropic Workshop Day 2 — Building with Claude API & Tool Use",
                    "Lunch provided at workshop",
                    "Evening: Optional visit to Castro or Mission neighborhood",
                ],
            },
            {
                "date": "2026-03-26 (Thursday)",
                "type": "workshop",
                "activities": [
                    "Anthropic Workshop Day 3 — Advanced Agents & Multi-turn Flows",
                    "Lunch provided at workshop",
                    "Evening: Team dinner at upscale SF restaurant",
                ],
            },
            {
                "date": "2026-03-27 (Friday)",
                "type": "workshop",
                "activities": [
                    "Anthropic Workshop Day 4 — End-to-End Solution Building + Showcase",
                    "Closing reception / networking",
                    "Evening: Celebrate at Bix or similar venue",
                ],
            },
            {
                "date": "2026-03-28 (Saturday)",
                "type": "exploration",
                "activities": [
                    "Morning: Golden Gate Bridge walk or bike ride",
                    "Afternoon: Ferry Building Farmers Market + waterfront",
                    "Evening: Optional: Alcatraz night tour or Fisherman's Wharf",
                ],
            },
            {
                "date": "2026-03-29 (Sunday)",
                "type": "departure",
                "activities": [
                    "Morning: Brunch at Brenda's French Soul Food",
                    "Check out from hotel",
                    "Depart SFO",
                ],
            },
        ],
        "tips": [
            "Get a Clipper card for Muni/BART transit",
            "Uber/Lyft are reliable in SF",
            "Weather in late March: 58-67°F, pack layers",
            "Book restaurants at least 3 days ahead for group sizes 4+",
        ],
    }


# ── Tool dispatcher ──────────────────────────────────────────────────────────

def execute_tool(tool_name: str, tool_input: dict) -> str:
    """Route tool calls to their implementations."""
    handlers = {
        "search_flights": lambda i: search_flights(**i),
        "search_hotels": lambda i: search_hotels(**i),
        "get_weather_forecast": lambda i: get_weather_forecast(**i),
        "search_restaurants": lambda i: search_restaurants(**i),
        "build_itinerary": lambda i: build_itinerary(**i),
    }

    if tool_name not in handlers:
        return json.dumps({"error": f"Unknown tool: {tool_name}"})

    try:
        result = handlers[tool_name](tool_input)
        return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})
