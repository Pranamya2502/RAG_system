import { useState } from "react";
import { toast } from "sonner";

import MainLayout from "../components/layout/MainLayout";
import SearchBar from "../components/search/SearchBar";
import SearchModeToggle from "../components/search/SearchModeToggle";
import ResultCard from "../components/results/ResultCard";

import {
    tfidfSearch,
    semanticSearch,
    hybridSearch,
    ragQuery,
} from "../services/api";

export default function SearchPage() {
    const [query, setQuery] = useState("");
    const [mode, setMode] = useState("hybrid");

    const [loading, setLoading] = useState(false);
    const [results, setResults] = useState([]);
    const [answer, setAnswer] = useState("");

    async function handleSearch() {
        if (!query.trim()) {
            toast.warning("Please enter a search query.");
            return;
        }

        setLoading(true);

        try {
            let response;

            switch (mode) {
                case "tfidf":
                    response = await tfidfSearch(query);
                    break;

                case "semantic":
                    response = await semanticSearch(query);
                    break;

                default:
                    response = await hybridSearch(query);
            }

            setResults(response.results || []);

            toast.success(
                `${response.results?.length || 0} document(s) found`
            );

            try {
                const rag = await ragQuery(query);

                setAnswer(
                    rag.answer ||
                    rag.response ||
                    "No AI answer generated."
                );
            } catch {
                setAnswer("Unable to generate AI answer.");
                toast.warning(
                    "Search completed, but AI answer could not be generated."
                );
            }
        } catch (error) {
            console.error(error);
            toast.error("Search failed. Please try again.");
        } finally {
            setLoading(false);
        }
    }

    return (
        <MainLayout>
            <div className="search-page">

                <div className="search-header">
                    <h1>Search Workspace</h1>

                    <p>
                        Search across your uploaded documents
                        using Hybrid AI Retrieval.
                    </p>
                </div>

                <SearchBar
                    query={query}
                    setQuery={setQuery}
                    onSearch={handleSearch}
                    loading={loading}
                />

                <SearchModeToggle
                    mode={mode}
                    setMode={setMode}
                />

                {answer && (
                    <div className="ai-answer">
                        <h2>🤖 AI Generated Answer</h2>

                        <p
                            style={{
                                lineHeight: 1.8,
                            }}
                        >
                            {answer}
                        </p>
                    </div>
                )}

                <div className="search-results">

                    {results.length === 0 && !loading ? (
                        <div className="empty-results">
                            No matching documents found.
                        </div>
                    ) : (
                        results.map((result) => (
                            <ResultCard
                                key={result.document_id}
                                result={result}
                            />
                        ))
                    )}

                </div>

            </div>
        </MainLayout>
    );
}