import axios from "axios";

const api = axios.create({
    baseURL: import.meta.env.VITE_API_BASE_URL,
    headers: {
        "Content-Type": "application/json",
    },
});

export default api;

/* ---------------- Upload ---------------- */

export async function uploadDocument(file) {
    const formData = new FormData();
    formData.append("file", file);

    const response = await api.post(
        "/upload/",
        formData,
        {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        }
    );

    return response.data;
}

/* ---------------- Search ---------------- */

export async function tfidfSearch(query, top_k = 5) {
    const response = await api.post("/search/tfidf", {
        query,
        top_k,
    });

    return response.data;
}

export async function semanticSearch(query, top_k = 5) {
    const response = await api.post("/search/semantic", {
        query,
        top_k,
    });

    return response.data;
}

export async function hybridSearch(query, top_k = 5) {
    const response = await api.post("/search/hybrid", {
        query,
        top_k,
    });

    return response.data;
}

/* ---------------- RAG ---------------- */

export async function ragQuery(query) {
    const response = await api.post("/rag/query", {
        query,
    });

    return response.data;
}

/* ---------------- Analytics ---------------- */

export async function getAnalytics() {
    const response = await api.get(
        "/analytics/dashboard"
    );

    return response.data;
}

/* ---------------- Evaluation ---------------- */

export async function getEvaluation(data) {
    const response = await api.post(
        "/evaluation/metrics",
        data
    );

    return response.data;
}