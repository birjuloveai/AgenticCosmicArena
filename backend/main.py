"""
FastAPI server for the Travel Planning Agent.
Exposes a single /chat endpoint that accepts a conversation history
and returns the agent's next reply plus the updated history.
"""

import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

load_dotenv()

# Guard: fail early if API key is missing
if not os.getenv("ANTHROPIC_API_KEY"):
    raise RuntimeError(
        "ANTHROPIC_API_KEY is not set. "
        "Copy backend/.env.example to backend/.env and add your key."
    )

from agent import run_agent  # noqa: E402 — import after env is validated

app = FastAPI(
    title="Travel Planning Agent API",
    description="Stateless FastAPI backend powered by Claude + Anthropic Agent SDK",
    version="0.1.0",
)

# Allow the Vite dev server (and any localhost origin) during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Request / Response models ─────────────────────────────────────────────────

class Message(BaseModel):
    role: str           # "user" | "assistant"
    content: str        # Plain text for display in the UI


class ChatRequest(BaseModel):
    messages: list[Message]


class ChatResponse(BaseModel):
    reply: str
    messages: list[Message]   # Full updated history


# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.get("/health")
def health():
    return {"status": "ok", "version": app.version}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    """
    Accept conversation history, run the agent, and return the reply
    plus the updated history.

    The frontend is responsible for persisting history between turns.
    """
    # Convert UI messages → Anthropic API format
    anthropic_messages = [
        {"role": m.role, "content": m.content}
        for m in req.messages
    ]

    try:
        reply_text, updated_anthropic = run_agent(anthropic_messages)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # Convert back to the simple UI format (skip tool-use blocks)
    updated_ui: list[Message] = []
    for msg in updated_anthropic:
        role = msg["role"]
        content = msg["content"]

        if isinstance(content, str):
            updated_ui.append(Message(role=role, content=content))
        elif isinstance(content, list):
            # Flatten text blocks; skip tool_use / tool_result blocks
            text_parts = [
                (b.text if hasattr(b, "text") else b.get("text", ""))
                for b in content
                if (hasattr(b, "type") and b.type == "text")
                or (isinstance(b, dict) and b.get("type") == "text")
            ]
            combined = "\n".join(text_parts).strip()
            if combined:
                updated_ui.append(Message(role=role, content=combined))

    return ChatResponse(reply=reply_text, messages=updated_ui)
