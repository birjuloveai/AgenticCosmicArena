"""
Travel Planning Agent — Phase 1
Uses the Anthropic Python SDK with tool use (agentic loop pattern).

The agent maintains no server-side state: conversation history is passed in
from the frontend on every request. This keeps the backend stateless and
makes it easy to persist/restore conversations in the UI.
"""

import anthropic
from tools import TRAVEL_TOOLS, handle_tool_call

# System prompt — edit freely to change the agent's persona and behavior
SYSTEM_PROMPT = """You are an expert travel planning assistant. Your job is to help users
plan memorable trips by providing destination insights, budget estimates, itinerary ideas,
and practical travel advice.

Guidelines:
- Be friendly, enthusiastic, and concise
- Use the available tools to fetch destination info and budget estimates when relevant
- When building an itinerary, structure it clearly (Day 1, Day 2, etc.)
- Always consider the user's budget, interests, and trip duration
- Flag important practical info: visa requirements, best seasons, safety tips
- If you don't have specific info, say so and suggest where to find it

You have access to the following tools:
- get_destination_info: fetch key facts about a destination
- estimate_budget: provide a budget estimate for a trip

In later phases you'll also have tools for live weather, flights, and hotels.
"""


def run_agent(messages: list[dict], max_iterations: int = 10) -> tuple[str, list[dict]]:
    """
    Run the agentic loop for one user turn.

    Args:
        messages: Full conversation history in Anthropic message format.
        max_iterations: Safety limit on tool-call rounds.

    Returns:
        (assistant_text, updated_messages) — the final text reply and the
        full updated history to send back to the frontend.
    """
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

    for _ in range(max_iterations):
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TRAVEL_TOOLS,
            messages=messages,
        )

        # Append the assistant response to the history
        assistant_message = {"role": "assistant", "content": response.content}
        messages = messages + [assistant_message]

        # If the model is done (no more tool calls), return the text
        if response.stop_reason == "end_turn":
            text = _extract_text(response.content)
            return text, messages

        # Process tool calls and feed results back
        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = handle_tool_call(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            messages = messages + [{"role": "user", "content": tool_results}]
            continue  # loop back to get the next model response

        # Unexpected stop reason
        break

    text = _extract_text(messages[-1]["content"] if messages else [])
    return text or "I couldn't generate a response. Please try again.", messages


def _extract_text(content) -> str:
    """Pull plain text out of an Anthropic content block list."""
    if isinstance(content, str):
        return content
    parts = []
    for block in content:
        if hasattr(block, "type") and block.type == "text":
            parts.append(block.text)
        elif isinstance(block, dict) and block.get("type") == "text":
            parts.append(block["text"])
    return "\n".join(parts)
