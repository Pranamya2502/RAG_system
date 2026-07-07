import { NavLink } from "react-router-dom";
import { Search } from "lucide-react";

export default function Navbar() {
    const navStyle = ({ isActive }) => ({
        color: isActive ? "var(--color-primary)" : "var(--color-text)",
        fontWeight: isActive ? "700" : "500",
        textDecoration: "none",
    });

    return (
        <header
            style={{
                background: "white",
                borderBottom: "1px solid var(--color-border)",
                position: "sticky",
                top: 0,
                zIndex: 1000,
            }}
        >
            <div
                className="container"
                style={{
                    height: "72px",
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "space-between",
                }}
            >
                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "10px",
                        fontWeight: "800",
                        fontSize: "1.5rem",
                        color: "var(--color-primary)",
                    }}
                >
                    <Search size={28} />
                    KnowFlow
                </div>

                <nav
                    style={{
                        display: "flex",
                        gap: "2rem",
                    }}
                >
                    <NavLink to="/" style={navStyle}>
                        Home
                    </NavLink>

                    <NavLink to="/upload" style={navStyle}>
                        Upload
                    </NavLink>

                    <NavLink to="/search" style={navStyle}>
                        Search
                    </NavLink>

                    <NavLink to="/analytics" style={navStyle}>
                        Analytics
                    </NavLink>
                </nav>
            </div>
        </header>
    );
}