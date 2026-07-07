import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip,
    ResponsiveContainer,
} from "recharts";

export default function ResponseTimeChart({
    data,
}) {
    return (
        <div
            style={{
                background: "white",
                padding: "24px",
                borderRadius: "18px",
                marginTop: "2rem",
                boxShadow: "var(--shadow-md)",
            }}
        >
            <h2 style={{ marginBottom: "20px" }}>
                Response Time
            </h2>

            <ResponsiveContainer
                width="100%"
                height={300}
            >
                <LineChart data={data}>
                    <XAxis dataKey="name" />
                    <YAxis />
                    <Tooltip />
                    <Line
                        type="monotone"
                        dataKey="value"
                    />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}