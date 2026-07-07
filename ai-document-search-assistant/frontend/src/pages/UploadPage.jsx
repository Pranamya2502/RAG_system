import MainLayout from "../components/layout/MainLayout";
import DragDropUploader from "../components/upload/DragDropUploader";

export default function UploadPage() {

    return(

        <MainLayout>

            <div className="upload-page">

                <div className="upload-header">

                    <h1>

                        Upload Documents

                    </h1>

                    <p>

                        Upload PDF, DOCX and TXT files to build your AI knowledge base.

                    </p>

                </div>

                <DragDropUploader/>

            </div>

        </MainLayout>

    );

}