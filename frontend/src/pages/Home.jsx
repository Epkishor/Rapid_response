import { useState } from "react";
import Navbar from "../components/Navbar";
import ImageUpload from "../components/ImageUpload";
import PredictionResult from "../components/PredictionResult";
import EmergencyPanel from "../components/EmergencyPanel";

function Home() {
  const [result, setResult] = useState(null);

  return (
    <div className="app">
      <Navbar />

      <header className="hero">
        <h1>AI Powered Accident Detection System</h1>
        <p>Upload a road image to detect accident possibility and prepare emergency response.</p>
      </header>

      <main className="main-layout">
        <ImageUpload setResult={setResult} />

        <div className="side-panel">
          <PredictionResult result={result} />
          <EmergencyPanel result={result} />
        </div>
      </main>
    </div>
  );
}

export default Home;