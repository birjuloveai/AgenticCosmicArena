"""
Trip Planner Agent — Multi-turn with Memory
Maintains conversation history and an explicit trip notes store across queries.
"""

import anthropic
from config import MODEL, MAX_TOKENS, SYSTEM_PROMPT
from tools import TOOL_DEFINITIONS, execute_tool


class TripPlannerSession:
    """
    Stateful trip planning session.

    Attributes:
        messages:    Full conversation history sent to Claude on every turn.
        trip_notes:  Explicit facts/decisions saved by Claude via save_trip_note.
    """

    def __init__(self):
        self.messages: list[dict] = []
        self.trip_notes: list[str] = []
        self._client = anthropic.Anthropic()

    # ── Public API ────────────────────────────────────────────────────────────

    def chat(self, user_query: str, verbose: bool = True) -> str:
        """
        Send a message and get a response, preserving history across calls.

        Args:
            user_query: Natural language request from the user.
            verbose:    Print tool calls as they happen.

        Returns:
            Final text response from Claude.
        """
        self.messages.append({"role": "user", "content": user_query})

        if verbose:
            print(f"\n[Agent] Processing: {user_query}\n")

        # Agentic loop — continue until Claude stops calling tools
        while True:
            response = self._client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=self._system_prompt(),
                tools=TOOL_DEFINITIONS,
                messages=self.messages,
            )

            if response.stop_reason == "end_turn":
                # Persist the final assistant turn
                self.messages.append({"role": "assistant", "content": response.content})
                break

            if response.stop_reason == "tool_use":
                tool_results = []

                for block in response.content:
                    if block.type == "tool_use":
                        if verbose:
                            print(f"[Tool] {block.name}({_summarize(block.input)})")

                        if block.name == "save_trip_note":
                            # Handled locally — save to memory, return confirmation
                            note = block.input.get("note", "").strip()
                            if note:
                                self.trip_notes.append(note)
                                if verbose:
                                    print(f"[Memory] Saved: {note}")
                            result = '{"saved": true}'
                        else:
                            result = execute_tool(block.name, block.input)

                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result,
                        })

                # Append assistant turn + tool results before next iteration
                self.messages.append({"role": "assistant", "content": response.content})
                self.messages.append({"role": "user", "content": tool_results})
            else:
                # Unexpected stop reason — persist and exit
                self.messages.append({"role": "assistant", "content": response.content})
                break

        # Extract final text from the last assistant message
        last_content = self.messages[-1]["content"]
        final_text = next(
            (block.text for block in last_content if hasattr(block, "text") and block.type == "text"),
            "No response generated.",
        )
        return final_text

    def clear(self):
        """Reset conversation history and trip notes."""
        self.messages = []
        self.trip_notes = []

    # ── Internals ─────────────────────────────────────────────────────────────

    def _system_prompt(self) -> str:
        """Build system prompt, injecting saved trip notes when present."""
        prompt = SYSTEM_PROMPT
        if self.trip_notes:
            notes_block = "\n".join(f"- {n}" for n in self.trip_notes)
            prompt += (
                "\n\nTrip Memory (facts and decisions saved from earlier in this session):\n"
                + notes_block
            )
        return prompt


# ── Legacy stateless helper (kept for backwards compatibility) ────────────────

def run_trip_planner(user_query: str, verbose: bool = True) -> str:
    """Single-shot stateless query (creates a fresh session each time)."""
    return TripPlannerSession().chat(user_query, verbose)


# ── Utilities ─────────────────────────────────────────────────────────────────

def _summarize(input_dict: dict) -> str:
    """Compact representation of tool inputs for logging."""
    parts = []
    for k, v in list(input_dict.items())[:3]:
        parts.append(f"{k}={repr(v)[:30]}")
    return ", ".join(parts)
