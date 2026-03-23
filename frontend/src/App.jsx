import Header from "./components/Header.jsx";
import MessageList from "./components/MessageList.jsx";
import ChatInput from "./components/ChatInput.jsx";
import { useChat } from "./hooks/useChat.js";

export default function App() {
  const { messages, isLoading, error, sendMessage, clearChat } = useChat();

  return (
    <div style={styles.app}>
      <Header onClear={clearChat} />

      <MessageList messages={messages} isLoading={isLoading} />

      {error && (
        <div style={styles.errorBanner}>
          ⚠️ {error}
          <button onClick={clearChat} style={styles.dismissBtn}>Dismiss</button>
        </div>
      )}

      <ChatInput onSend={sendMessage} isLoading={isLoading} />

      {/* Global animation for typing dots */}
      <style>{`
        @keyframes bounce {
          0%, 80%, 100% { transform: translateY(0); }
          40%            { transform: translateY(-6px); }
        }
        .markdown-body p { margin-bottom: 8px; }
        .markdown-body ul, .markdown-body ol { padding-left: 20px; margin-bottom: 8px; }
        .markdown-body h1, .markdown-body h2, .markdown-body h3 {
          margin-bottom: 8px; font-weight: 600;
        }
        .markdown-body code {
          background: var(--surface-2); padding: 2px 6px;
          border-radius: 4px; font-size: 13px;
        }
        .markdown-body pre {
          background: var(--surface-2); padding: 12px;
          border-radius: 8px; overflow-x: auto; margin-bottom: 8px;
        }
      `}</style>
    </div>
  );
}

const styles = {
  app: {
    display: "flex",
    flexDirection: "column",
    height: "100vh",
    maxWidth: 800,
    margin: "0 auto",
    background: "var(--bg)",
  },
  errorBanner: {
    margin: "0 20px 8px",
    padding: "10px 16px",
    borderRadius: "var(--radius)",
    background: "rgba(220, 53, 69, 0.15)",
    border: "1px solid rgba(220, 53, 69, 0.4)",
    color: "#f08080",
    fontSize: 13,
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
  },
  dismissBtn: {
    background: "transparent",
    border: "none",
    color: "#f08080",
    cursor: "pointer",
    fontSize: 12,
    textDecoration: "underline",
  },
};
