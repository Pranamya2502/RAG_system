export default function Button({
    children,
    onClick,
    type = "button",
    variant = "primary",
}) {
    const styles = {
        primary: {
            background: "var(--color-primary)",
            color: "#fff",
        },
        secondary: {
            background: "#fff",
            color: "var(--color-primary)",
            border: "2px solid var(--color-primary)",
        },
    };

    return (
        <button
            type={type}
            onClick={onClick}
            style={{
                ...styles[variant],
                padding: "14px 28px",
                borderRadius: "12px",
                fontSize: "1rem",
                fontWeight: "700",
                cursor: "pointer",
                transition: "0.25s",
            }}
        >
            {children}
        </button>
    );
}