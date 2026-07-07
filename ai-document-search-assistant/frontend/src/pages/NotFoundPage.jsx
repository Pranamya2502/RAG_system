import MainLayout from "../components/layout/MainLayout";
import { Link } from "react-router-dom";

export default function NotFoundPage() {
    return (
        <MainLayout>
            <div
                style={{
                    textAlign: "center",
                    padding: "6rem 0",
                }}
            >
                <h1
                    style={{
                        fontSize: "5rem",
                        color: "var(--color-primary)",
                        marginBottom: "1rem",
                    }}
                >
                    404
                </h1>

                <h2
                    style={{
                        marginBottom: "1rem",
                    }}
                >
                    Page Not Found
                </h2>

                <p
                    style={{
                        color: "var(--color-text-secondary)",
                        marginBottom: "2rem",
                    }}
                >
                    The page you're looking for doesn't exist.
                </p>

                <Link
                    to="/"
                    style={{
                        background: "var(--color-primary)",
                        color: "#fff",
                        padding: "12px 24px",
                        borderRadius: "10px",
                        textDecoration: "none",
                        fontWeight: "600",
                    }}
                >
                    Go Back Home
                </Link>
            </div>
        </MainLayout>
    );
}