import {
    ResponsiveContainer,
    BarChart,
    Bar,
    CartesianGrid,
    XAxis,
    YAxis,
    Tooltip,
} from "recharts";

export default function ScoreChart({ data }) {
    return (
        <div
            style={{
                background: "white",
                marginTop: "2rem",
                padding: "24px",
                borderRadius: "18px",
                boxShadow: "var(--shadow-md)",
            }}
        >
            <h2
                style={{
                    marginBottom: "20px",
                }}
            >
                Search Type Distribution
            </h2>

            <ResponsiveContainer
                width="100%"
                height={320}
            >
                <BarChart data={data}>
                    <CartesianGrid strokeDasharray="3 3" />

                    <XAxis dataKey="name" />

                    <YAxis />

                    <Tooltip />

                    <Bar
                        dataKey="value"
                        radius={[8, 8, 0, 0]}
                    />
                </BarChart>
            </ResponsiveContainer>
        </div>
    );
}