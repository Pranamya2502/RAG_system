import React from "react";
import ReactDOM from "react-dom/client";
import { Toaster } from "sonner";

import "./styles/index.css";
import App from "./App";

ReactDOM.createRoot(document.getElementById("root")).render(
    <React.StrictMode>
        <>
            <App />
            <Toaster
                position="top-right"
                richColors
                closeButton
            />
        </>
    </React.StrictMode>
);