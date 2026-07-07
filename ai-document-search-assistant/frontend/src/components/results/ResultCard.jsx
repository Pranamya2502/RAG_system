import { FileText } from "lucide-react";

export default function ResultCard({ result }) {
    return (
        <div
            className="fade-in"
            style={{
                background: "#fff",
                borderRadius: "20px",
                padding: "24px",
                border: "1px solid var(--color-border)",
                boxShadow: "var(--shadow-md)",
                transition: "0.25s",
            }}
        >
            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    marginBottom: "1rem",
                }}
            >
                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "10px",
                    }}
                >
                    <FileText
                        color="#2563eb"
                        size={24}
                    />

                    <h3>{result.filename}</h3>
                </div>

                <span
                    style={{
                        background: "#dbeafe",
                        color: "#2563eb",
                        padding: "6px 12px",
                        borderRadius: "999px",
                        fontWeight: "700",
                    }}
                >
                    {result.score}
                </span>
            </div>

            <p
                style={{
                    color: "var(--color-text-secondary)",
                    lineHeight: 1.7,
                    marginBottom: "1rem",
                }}
            >
                {result.preview}
            </p>

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    color: "var(--color-text-secondary)",
                    fontSize: ".95rem",
                }}
            >
                <span>{result.filetype}</span>

                <span>{result.word_count} words</span>
            </div>
        </div>
    );
}