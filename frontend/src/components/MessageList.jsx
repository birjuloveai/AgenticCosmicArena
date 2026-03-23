import { useEffect, useRef } from "react";
import Message from "./Message.jsx";

const WELCOME = `Hi! I'm your AI travel planning assistant. 🌍

I can help you with:
- **Destination info** — best times to visit, culture, attractions
- **Budget estimates** — daily costs by travel style
- **Itinerary ideas** — day-by-day trip planning

*Try asking: "Plan a 7-day trip to Tokyo on a mid-range budget"*`;

export default function MessageList({ messages, isLoading }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isLoading]);

  return (
    <div style={styles.list}>
      {/* Welcome screen */}
      {messages.length === 0 && (
        <Message role="assistant" content={WELCOME} />
      )}

      {messages.map((msg, i) => (
        <Message key={i} role={msg.role} content={msg.content} />
      ))}

      {/* Typing indicator */}
      {isLoading && (
        <div style={styles.typingWrapper}>
          <div style={styles.avatar}>🤖</div>
          <div style={styles.typing}>
            <span style={styles.dot} />
            <span style={{ ...styles.dot, animationDelay: "0.2s" }} />
            <span style={{ ...styles.dot, animationDelay: "0.4s" }} />
          </div>
        </div>
      )}

      <div ref={bottomRef} />
    </div>
  );
}

const styles = {
  list: {
    flex: 1,
    overflowY: "auto",
    padding: "24px 20px",
    display: "flex",
    flexDirection: "column",
    gap: 16,
  },
  typingWrapper: { display: "flex", gap: 10, alignItems: "center" },
  avatar: { fontSize: 22 },
  typing: {
    display: "flex",
    gap: 5,
    padding: "12px 16px",
    background: "var(--ai-bubble)",
    border: "1px solid var(--border)",
    borderRadius: "var(--radius)",
    borderBottomLeftRadius: 4,
  },
  dot: {
    width: 8, height: 8,
    borderRadius: "50%",
    background: "var(--text-muted)",
    display: "inline-block",
    animation: "bounce 1s infinite",
  },
};
