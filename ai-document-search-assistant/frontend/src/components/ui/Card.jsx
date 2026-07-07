export default function Card({ children }) {
    return (
        <div
            style={{
                background: "#fff",
                borderRadius: "18px",
                padding: "24px",
                boxShadow: "var(--shadow-md)",
                border: "1px solid var(--color-border)",
                height: "100%",
            }}
        >
            {children}
        </div>
    );
}