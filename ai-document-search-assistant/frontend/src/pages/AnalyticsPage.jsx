import { useEffect, useMemo, useState } from "react";

import MainLayout from "../components/layout/MainLayout";
import StatCard from "../components/analytics/StatCard";
import ScoreChart from "../components/analytics/ScoreChart";

import { getAnalytics } from "../services/api";

export default function AnalyticsPage() {
    const [analytics, setAnalytics] = useState(null);

    useEffect(() => {
        async function loadAnalytics() {
            try {
                const data = await getAnalytics();
                setAnalytics(data);
            } catch (error) {
                console.error(error);
            }
        }

        loadAnalytics();
    }, []);

    const chartData = useMemo(() => {
        if (!analytics) return [];

        return analytics.search_types.map((item) => ({
            name: item.search_type,
            value: item.count,
        }));
    }, [analytics]);

    const mostUsed = useMemo(() => {
        if (!analytics || analytics.search_types.length === 0)
            return "N/A";

        return analytics.search_types.reduce((prev, curr) =>
            curr.count > prev.count ? curr : prev
        ).search_type;
    }, [analytics]);

    if (!analytics) {
        return (
            <MainLayout>
                <h2>Loading Analytics...</h2>
            </MainLayout>
        );
    }

    return (
        <MainLayout>

            <h1
                style={{
                    fontSize: "2.8rem",
                    marginBottom: "2rem",
                }}
            >
                Analytics Dashboard
            </h1>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit,minmax(220px,1fr))",
                    gap: "1.5rem",
                }}
            >

                <StatCard
                    title="Documents"
                    value={analytics.total_documents}
                />

                <StatCard
                    title="Searches"
                    value={analytics.total_searches}
                />

                <StatCard
                    title="Avg Response"
                    value={`${analytics.average_response_time_ms} ms`}
                />

                <StatCard
                    title="Most Used"
                    value={mostUsed}
                />

            </div>

            <ScoreChart data={chartData} />

            <div
                style={{
                    background: "white",
                    padding: "24px",
                    borderRadius: "18px",
                    marginTop: "2rem",
                    boxShadow: "var(--shadow-md)",
                }}
            >

                <h2
                    style={{
                        marginBottom: "20px",
                    }}
                >
                    Recent Searches
                </h2>

                {analytics.recent_queries.length === 0 ? (
                    <p>No searches yet.</p>
                ) : (
                    <ul
                        style={{
                            lineHeight: "2",
                        }}
                    >
                        {analytics.recent_queries.map(
                            (query, index) => (
                                <li key={index}>
                                    {query}
                                </li>
                            )
                        )}
                    </ul>
                )}

            </div>

        </MainLayout>
    );
}