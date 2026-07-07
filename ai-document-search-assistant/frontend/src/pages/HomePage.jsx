import { Link } from "react-router-dom";
import {
    Upload,
    Search,
    Brain,
} from "lucide-react";

import hero from "../assets/hero.png";

import MainLayout from "../components/layout/MainLayout";
import Button from "../components/ui/Button";
import Card from "../components/ui/Card";

export default function HomePage() {
    return (
        <MainLayout>
            {/* Hero Section */}

            <section
                style={{
                    display: "grid",
                    gridTemplateColumns: "1fr 1fr",
                    alignItems: "center",
                    gap: "4rem",
                    minHeight: "75vh",
                }}
            >
                <div>
                    <h1
                        style={{
                            fontSize: "4rem",
                            lineHeight: 1.1,
                            marginBottom: "1.5rem",
                        }}
                    >
                        AI Powered
                        <br />
                        Document Search
                    </h1>

                    <p
                        style={{
                            fontSize: "1.2rem",
                            color: "var(--color-text-secondary)",
                            marginBottom: "2rem",
                        }}
                    >
                        Upload your documents, search using AI,
                        retrieve relevant knowledge instantly,
                        and generate intelligent summaries.
                    </p>

                    <div
                        style={{
                            display: "flex",
                            gap: "1rem",
                        }}
                    >
                        <Link to="/upload">
                            <Button>
                                Upload Documents
                            </Button>
                        </Link>

                        <Link to="/search">
                            <Button variant="secondary">
                                Start Searching
                            </Button>
                        </Link>
                    </div>
                </div>

                <div>
                    <img
                        src={hero}
                        alt="KnowFlow"
                    />
                </div>
            </section>

            {/* Features */}

            <section
                className="section"
                style={{
                    display: "grid",
                    gridTemplateColumns: "repeat(3,1fr)",
                    gap: "2rem",
                }}
            >
                <Card>
                    <Upload
                        size={42}
                        color="#2563eb"
                    />

                    <h2
                        style={{
                            margin: "1rem 0",
                        }}
                    >
                        Upload Files
                    </h2>

                    <p>
                        Upload PDF, DOCX and TXT
                        documents securely.
                    </p>
                </Card>

                <Card>
                    <Search
                        size={42}
                        color="#2563eb"
                    />

                    <h2
                        style={{
                            margin: "1rem 0",
                        }}
                    >
                        Hybrid Search
                    </h2>

                    <p>
                        Combine TF-IDF and semantic
                        search for accurate retrieval.
                    </p>
                </Card>

                <Card>
                    <Brain
                        size={42}
                        color="#2563eb"
                    />

                    <h2
                        style={{
                            margin: "1rem 0",
                        }}
                    >
                        AI Summary
                    </h2>

                    <p>
                        Generate concise answers using
                        Retrieval-Augmented Generation.
                    </p>
                </Card>
            </section>
        </MainLayout>
    );
}