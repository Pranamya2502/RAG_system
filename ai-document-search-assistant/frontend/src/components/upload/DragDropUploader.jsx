import { useRef, useState } from "react";
import { UploadCloud, FileText } from "lucide-react";
import { toast } from "sonner";

import { uploadDocument } from "../../services/api";

export default function DragDropUploader() {
    const inputRef = useRef(null);

    const [selectedFile, setSelectedFile] = useState(null);
    const [uploading, setUploading] = useState(false);
    const [result, setResult] = useState(null);

    function handleSelect(file) {
        if (!file) return;

        const allowedExtensions = [
            ".pdf",
            ".docx",
            ".txt",
        ];

        const extension = file.name
            .substring(file.name.lastIndexOf("."))
            .toLowerCase();

        if (!allowedExtensions.includes(extension)) {
            toast.error(
                "Only PDF, DOCX and TXT files are allowed."
            );
            return;
        }

        setSelectedFile(file);
        setResult(null);
    }

    async function handleUpload() {
        if (!selectedFile) {
            toast.warning(
                "Please select a document first."
            );
            return;
        }

        setUploading(true);

        try {
            const response = await uploadDocument(
                selectedFile
            );

            setResult(response);

            toast.success(
                "Document uploaded successfully."
            );
        } catch (error) {
            console.error(error);

            toast.error(
                "Upload failed. Please try again."
            );
        } finally {
            setUploading(false);
        }
    }

    return (
        <>
            <div
                className="drop-zone"
                onClick={() => inputRef.current.click()}
                onDragOver={(e) => e.preventDefault()}
                onDrop={(e) => {
                    e.preventDefault();
                    handleSelect(
                        e.dataTransfer.files[0]
                    );
                }}
            >
                <UploadCloud
                    size={70}
                    color="#2563eb"
                />

                <h2
                    style={{
                        marginTop: "1rem",
                    }}
                >
                    Drag & Drop Files
                </h2>

                <p>
                    PDF • DOCX • TXT
                </p>

                <input
                    hidden
                    ref={inputRef}
                    type="file"
                    accept=".pdf,.docx,.txt"
                    onChange={(e) =>
                        handleSelect(
                            e.target.files[0]
                        )
                    }
                />
            </div>

            {selectedFile && (
                <div className="file-card">
                    <div
                        style={{
                            display: "flex",
                            gap: "15px",
                            alignItems: "center",
                        }}
                    >
                        <FileText
                            size={40}
                            color="#2563eb"
                        />

                        <div>
                            <h3>
                                {selectedFile.name}
                            </h3>

                            <p>
                                {(
                                    selectedFile.size /
                                    1024
                                ).toFixed(2)}{" "}
                                KB
                            </p>
                        </div>
                    </div>

                    <button
                        onClick={handleUpload}
                        disabled={uploading}
                        style={{
                            marginTop: "20px",
                            padding: "12px 26px",
                            background:
                                "var(--color-primary)",
                            color: "white",
                            borderRadius: "12px",
                            opacity: uploading
                                ? 0.7
                                : 1,
                            cursor: uploading
                                ? "not-allowed"
                                : "pointer",
                            transition: "0.3s",
                        }}
                    >
                        {uploading
                            ? "Uploading Document..."
                            : "Upload Document"}
                    </button>
                </div>
            )}

            {result && (
                <div className="upload-result">
                    <h2>
                        ✅ Upload Successful
                    </h2>

                    <p>
                        <strong>Filename:</strong>{" "}
                        {result.filename}
                    </p>

                    <p>
                        <strong>Language:</strong>{" "}
                        {result.language}
                    </p>

                    <p>
                        <strong>Word Count:</strong>{" "}
                        {result.word_count}
                    </p>
                </div>
            )}
        </>
    );
}