import { useState } from "react";
import PredictionResult from "./components/PredictionResult";
import { predictAccident } from "./services/api";
import "./styles/App.css";

function App() {
  const [result, setResult] = useState(null);
  const [selectedFiles, setSelectedFiles] = useState([]);
  const [description, setDescription] = useState("");
  const [contactNumber, setContactNumber] = useState("");
  const [loading, setLoading] = useState(false);

  const handleFileChange = (event) => {
    const files = Array.from(event.target.files).slice(0, 5);
    const previews = files.map((file) => ({
      file,
      url: URL.createObjectURL(file),
      type: file.type,
    }));

    setSelectedFiles(previews);
    setResult(null);
  };

  const removeFile = (fileUrl) => {
    setSelectedFiles((files) => files.filter((item) => item.url !== fileUrl));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    if (!selectedFiles.length) {
      alert("Please upload at least one accident photo or video.");
      return;
    }

    if (!description.trim()) {
      alert("Please write an incident description.");
      return;
    }

    if (!contactNumber.trim()) {
      alert("Please enter a contact number.");
      return;
    }

    try {
      setLoading(true);
      const imageFile = selectedFiles.find((item) =>
        item.type.startsWith("image/")
      );

      if (imageFile) {
        const data = await predictAccident(imageFile.file);
        setResult(data);
      } else {
        setResult({
          prediction: "pending_review",
          confidence: 0,
          alert_required: false,
        });
      }
    } catch (error) {
      console.error(error);
      setResult({
        prediction: "backend_not_connected",
        confidence: 0,
        alert_required: false,
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <nav className="topbar">
        <div className="brand">
          <span className="brand-mark">A</span>
          <span>Accident<span>Report</span></span>
        </div>
        <button className="login-button" type="button">Login</button>
      </nav>

      <main className="report-shell">
        <form className="report-form" onSubmit={handleSubmit}>
          <section className="panel upload-panel">
            <label className="section-label">Evidence Upload</label>
            <label className="drop-zone">
              <input
                type="file"
                accept="image/*,video/*"
                multiple
                onChange={handleFileChange}
              />
              <span className="upload-icon">+</span>
              <strong>Upload Photos / Video</strong>
              <small>Upload up to 5 images or videos</small>
            </label>

            {selectedFiles.length > 0 && (
              <div className="media-grid">
                {selectedFiles.map((item) => (
                  <div className="media-thumb" key={item.url}>
                    {item.type.startsWith("video/") ? (
                      <video src={item.url} muted />
                    ) : (
                      <img src={item.url} alt="Incident evidence" />
                    )}
                    <button
                      type="button"
                      className="remove-media"
                      onClick={() => removeFile(item.url)}
                      aria-label="Remove file"
                    >
                      x
                    </button>
                  </div>
                ))}
              </div>
            )}
          </section>

          <section className="panel">
            <label className="section-label" htmlFor="description">
              Incident Description
            </label>
            <textarea
              id="description"
              value={description}
              onChange={(event) => setDescription(event.target.value)}
              placeholder="Example: A passenger vehicle crashed, passengers injured, send ambulance as soon as possible."
              rows="7"
            />
          </section>

          <section className="panel">
            <label className="section-label" htmlFor="contact">
              Contact Number
            </label>
            <input
              id="contact"
              type="tel"
              value={contactNumber}
              onChange={(event) => setContactNumber(event.target.value)}
              placeholder="98XXXXXXXX"
            />
          </section>
        </form>

        <aside className="side-column">
          <section className="panel map-panel">
            <div className="map-header">
              <div>
                <span className="section-label">Incident Location</span>
                <p>Kathmandu emergency response area</p>
              </div>
              <button type="button" className="map-action">Locate</button>
            </div>
            <iframe
              title="Kathmandu map"
              src="https://www.openstreetmap.org/export/embed.html?bbox=85.291%2C27.680%2C85.357%2C27.730&layer=mapnik&marker=27.706%2C85.324"
            />
          </section>

          <section className="panel submit-panel">
            <button
              className="submit-button"
              type="button"
              onClick={handleSubmit}
              disabled={loading}
            >
              {loading ? "Checking Report..." : "Submit Report"}
            </button>
            <p><strong>Emergency?</strong> Call 100 / 102 immediately</p>
          </section>

          <section className="panel status-panel">
            <h2>AI Detection Status</h2>
            {result ? (
              <PredictionResult result={result} />
            ) : (
              <p className="muted">
                Upload an image and submit the report to check accident probability.
              </p>
            )}
          </section>
        </aside>
      </main>
    </div>
  );
}

export default App;
