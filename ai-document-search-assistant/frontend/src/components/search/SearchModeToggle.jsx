export default function SearchModeToggle({
    mode,
    setMode,
}) {
    const modes = [
        {
            id: "tfidf",
            label: "TF-IDF",
        },
        {
            id: "semantic",
            label: "Semantic",
        },
        {
            id: "hybrid",
            label: "Hybrid",
        },
    ];

    return (
        <div
            style={{
                display: "flex",
                justifyContent: "center",
                gap: "1rem",
                marginBottom: "2rem",
            }}
        >
            {modes.map((item) => (
                <button
                    key={item.id}
                    onClick={() => setMode(item.id)}
                    style={{
                        padding: "12px 22px",
                        borderRadius: "12px",
                        border: "1px solid var(--color-border)",
                        background:
                            mode === item.id
                                ? "var(--color-primary)"
                                : "#fff",
                        color:
                            mode === item.id
                                ? "#fff"
                                : "var(--color-text)",
                        fontWeight: "600",
                        transition: "0.2s",
                    }}
                >
                    {item.label}
                </button>
            ))}
        </div>
    );
}