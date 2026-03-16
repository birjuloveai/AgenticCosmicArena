"""
Trip Planner Configuration
- Stateless boilerplate (v1)
- Future: multi-agent, multi-turn, memory-enabled
"""

#MODEL = "claude-sonnet-4-6"
MODEL = "claude-haiku-4-5"  # Alternative model for testing
MAX_TOKENS = 4096

# Default trip context
TRIP_CONTEXT = {
    "destination": "San Francisco, CA (SFO)",
    "purpose": "Anthropic Workshop — Forward Deployed Engineers",
    "dates": "March 23–27, 2026",
    "workshop_venue": "Anthropic HQ, San Francisco",
    "workshop_focus": "Using Anthropic tools and platform to build end-to-end solutions",
}

SYSTEM_PROMPT = f"""You are an expert trip planner helping a team plan a visit to San Francisco
for the Anthropic Forward Deployed Engineers Workshop.

Trip details:
- Destination: {TRIP_CONTEXT['destination']}
- Dates: {TRIP_CONTEXT['dates']}
- Purpose: {TRIP_CONTEXT['purpose']}
- Workshop focus: {TRIP_CONTEXT['workshop_focus']}

Use the available tools to help with flights, hotels, weather, local dining,
and building a day-by-day itinerary. Be concise and practical.
Prioritize locations near Anthropic HQ in the Mission/SoMa area of SF.
"""
