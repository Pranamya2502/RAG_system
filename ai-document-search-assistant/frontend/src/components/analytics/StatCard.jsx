export default function StatCard({
    title,
    value,
}) {
    return (
        <div
            style={{
                background: "white",
                borderRadius: "18px",
                padding: "24px",
                boxShadow: "var(--shadow-md)",
                border: "1px solid var(--color-border)",
            }}
        >
            <p
                style={{
                    color: "var(--color-text-secondary)",
                    marginBottom: "10px",
                }}
            >
                {title}
            </p>

            <h2
                style={{
                    fontSize: "2rem",
                }}
            >
                {value}
            </h2>
        </div>
    );
}