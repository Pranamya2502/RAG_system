import { Search } from "lucide-react";

export default function SearchBar({
    query,
    setQuery,
    onSearch,
    loading,
}) {
    function handleSubmit(event) {
        event.preventDefault();
        onSearch();
    }

    return (
        <form
            onSubmit={handleSubmit}
            style={{
                display: "flex",
                gap: "1rem",
                marginBottom: "2rem",
            }}
        >
            <input
                type="text"
                placeholder="Ask anything about your uploaded documents..."
                value={query}
                disabled={loading}
                onChange={(e) => setQuery(e.target.value)}
                style={{
                    flex: 1,
                    padding: "18px 20px",
                    borderRadius: "16px",
                    border: "1px solid var(--color-border)",
                    background: "#fff",
                    fontSize: "1rem",
                    outline: "none",
                    boxShadow: "var(--shadow-sm)",
                }}
            />

            <button
                type="submit"
                disabled={loading}
                style={{
                    background: "var(--color-primary)",
                    color: "#fff",
                    borderRadius: "16px",
                    padding: "0 28px",
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    gap: "8px",
                    fontWeight: "700",
                    opacity: loading ? 0.7 : 1,
                    cursor: loading ? "not-allowed" : "pointer",
                    transition: "all 0.3s ease",
                    minWidth: "160px",
                }}
            >
                <Search size={18} />

                {loading ? "Searching..." : "Search"}
            </button>
        </form>
    );
}