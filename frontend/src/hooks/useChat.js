/**
 * useChat — manages conversation state and API communication.
 * Keeps the agent call isolated from UI components.
 */

import { useState, useCallback } from "react";

const API_URL = "/api/chat";

export function useChat() {
  const [messages, setMessages] = useState([]);   // { role, content }[]
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const sendMessage = useCallback(async (userText) => {
    if (!userText.trim() || isLoading) return;
    setError(null);

    const userMessage = { role: "user", content: userText };
    const updatedMessages = [...messages, userMessage];
    setMessages(updatedMessages);
    setIsLoading(true);

    try {
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: updatedMessages }),
      });

      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail || `Server error ${res.status}`);
      }

      const data = await res.json();
      // Use the full history returned by the server (includes tool-call rounds)
      setMessages(data.messages);
    } catch (e) {
      setError(e.message);
      // Remove the optimistic user message on failure
      setMessages(messages);
    } finally {
      setIsLoading(false);
    }
  }, [messages, isLoading]);

  const clearChat = useCallback(() => {
    setMessages([]);
    setError(null);
  }, []);

  return { messages, isLoading, error, sendMessage, clearChat };
}
