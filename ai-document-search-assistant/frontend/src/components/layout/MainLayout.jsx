import Navbar from "./Navbar";
import Footer from "./Footer";
import Container from "./Container";

export default function MainLayout({ children }) {
    return (
        <>
            <Navbar />

            <Container>
                <main
                    style={{
                        minHeight: "80vh",
                        paddingTop: "2rem",
                    }}
                >
                    {children}
                </main>
            </Container>

            <Footer />
        </>
    );
}