import ReactMarkdown from "react-markdown";

export default function Message({ role, content }) {
  const isUser = role === "user";

  return (
    <div style={{ ...styles.wrapper, justifyContent: isUser ? "flex-end" : "flex-start" }}>
      {!isUser && <div style={styles.avatar}>🤖</div>}
      <div style={{ ...styles.bubble, ...(isUser ? styles.userBubble : styles.aiBubble) }}>
        {isUser ? (
          <p style={styles.userText}>{content}</p>
        ) : (
          <div style={styles.markdown}>
            <ReactMarkdown>{content}</ReactMarkdown>
          </div>
        )}
      </div>
      {isUser && <div style={styles.avatar}>👤</div>}
    </div>
  );
}

const styles = {
  wrapper: {
    display: "flex",
    gap: 10,
    alignItems: "flex-start",
    maxWidth: "100%",
  },
  avatar: {
    fontSize: 22,
    flexShrink: 0,
    paddingTop: 4,
  },
  bubble: {
    maxWidth: "72%",
    padding: "12px 16px",
    borderRadius: "var(--radius)",
    lineHeight: 1.6,
    fontSize: 14,
  },
  userBubble: {
    background: "var(--user-bubble)",
    borderBottomRightRadius: 4,
  },
  aiBubble: {
    background: "var(--ai-bubble)",
    border: "1px solid var(--border)",
    borderBottomLeftRadius: 4,
  },
  userText: { color: "var(--text)" },
  markdown: {
    color: "var(--text)",
    // Markdown element styles applied via CSS class overrides in App.css
  },
};
