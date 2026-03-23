export default function Header({ onClear }) {
  return (
    <header style={styles.header}>
      <div style={styles.left}>
        <span style={styles.icon}>✈️</span>
        <div>
          <h1 style={styles.title}>AI Travel Planner</h1>
          <p style={styles.subtitle}>Powered by Claude</p>
        </div>
      </div>
      <button onClick={onClear} style={styles.clearBtn} title="Start new conversation">
        New Chat
      </button>
    </header>
  );
}

const styles = {
  header: {
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    padding: "16px 24px",
    borderBottom: "1px solid var(--border)",
    background: "var(--surface)",
    flexShrink: 0,
  },
  left: { display: "flex", alignItems: "center", gap: 12 },
  icon: { fontSize: 28 },
  title: { fontSize: 18, fontWeight: 700, color: "var(--text)" },
  subtitle: { fontSize: 12, color: "var(--text-muted)", marginTop: 2 },
  clearBtn: {
    padding: "7px 14px",
    borderRadius: 8,
    border: "1px solid var(--border)",
    background: "transparent",
    color: "var(--text-muted)",
    cursor: "pointer",
    fontSize: 13,
    transition: "all 0.15s",
  },
};
