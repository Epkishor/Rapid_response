import { useState } from "react";
import { predictAccident } from "../services/api";

function ImageUpload({ setResult }) {
  const [selectedImage, setSelectedImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleImageChange = (event) => {
    const file = event.target.files[0];

    if (file) {
      setSelectedImage(file);
      setPreview(URL.createObjectURL(file));
      setResult(null);
    }
  };

  const handlePredict = async () => {
    if (!selectedImage) {
      alert("Please select an image first.");
      return;
    }

    try {
      setLoading(true);
      const data = await predictAccident(selectedImage);
      setResult(data);
    } catch (error) {
      console.error(error);
      alert("Prediction failed. Make sure FastAPI backend is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="upload-section">
      <h2>Upload Road Accident Image</h2>

      <input type="file" accept="image/*" onChange={handleImageChange} />

      {preview && (
        <div className="preview-box">
          <img src={preview} alt="Selected preview" />
        </div>
      )}

      <button onClick={handlePredict} disabled={loading}>
        {loading ? "Checking..." : "Detect Accident"}
      </button>
    </div>
  );
}

export default ImageUpload;