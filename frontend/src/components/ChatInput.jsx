import { useState, useRef } from "react";

const SUGGESTIONS = [
  "Plan a 7-day trip to Tokyo",
  "Best time to visit Bali",
  "Budget estimate for Paris — 5 days, mid-range",
  "Top attractions in New York City",
];

export default function ChatInput({ onSend, isLoading }) {
  const [text, setText] = useState("");
  const textareaRef = useRef(null);

  const submit = () => {
    const trimmed = text.trim();
    if (!trimmed || isLoading) return;
    onSend(trimmed);
    setText("");
    textareaRef.current?.focus();
  };

  const onKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      submit();
    }
  };

  return (
    <div style={styles.container}>
      {/* Quick-start suggestions (only visible when textarea is empty) */}
      {!text && (
        <div style={styles.suggestions}>
          {SUGGESTIONS.map((s) => (
            <button key={s} style={styles.chip} onClick={() => onSend(s)} disabled={isLoading}>
              {s}
            </button>
          ))}
        </div>
      )}

      <div style={styles.inputRow}>
        <textarea
          ref={textareaRef}
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={onKeyDown}
          placeholder="Ask me anything about travel… (Enter to send)"
          rows={1}
          style={styles.textarea}
          disabled={isLoading}
        />
        <button onClick={submit} disabled={!text.trim() || isLoading} style={styles.sendBtn}>
          {isLoading ? "…" : "➤"}
        </button>
      </div>
      <p style={styles.hint}>Shift+Enter for new line</p>
    </div>
  );
}

const styles = {
  container: {
    padding: "12px 20px 16px",
    borderTop: "1px solid var(--border)",
    background: "var(--surface)",
    flexShrink: 0,
  },
  suggestions: {
    display: "flex",
    flexWrap: "wrap",
    gap: 8,
    marginBottom: 10,
  },
  chip: {
    padding: "5px 12px",
    borderRadius: 20,
    border: "1px solid var(--border)",
    background: "var(--accent-soft)",
    color: "var(--accent)",
    fontSize: 12,
    cursor: "pointer",
    whiteSpace: "nowrap",
  },
  inputRow: { display: "flex", gap: 8, alignItems: "flex-end" },
  textarea: {
    flex: 1,
    resize: "none",
    padding: "10px 14px",
    borderRadius: "var(--radius)",
    border: "1px solid var(--border)",
    background: "var(--surface-2)",
    color: "var(--text)",
    fontSize: 14,
    fontFamily: "inherit",
    lineHeight: 1.5,
    outline: "none",
    maxHeight: 140,
    overflowY: "auto",
  },
  sendBtn: {
    width: 42, height: 42,
    borderRadius: "var(--radius)",
    border: "none",
    background: "var(--accent)",
    color: "#fff",
    fontSize: 16,
    cursor: "pointer",
    flexShrink: 0,
    transition: "opacity 0.15s",
  },
  hint: { fontSize: 11, color: "var(--text-muted)", marginTop: 6 },
};
