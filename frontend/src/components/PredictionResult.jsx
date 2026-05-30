function PredictionResult({ result }) {
  if (!result) {
    return null;
  }

  const confidencePercent = (result.confidence * 100).toFixed(2);

  return (
    <div className="result-section">
      <h2>Prediction Result</h2>

      <p>
        <strong>Status:</strong> {result.prediction}
      </p>

      <p>
        <strong>Confidence:</strong> {confidencePercent}%
      </p>

      {result.alert_required ? (
        <p className="danger">Accident detected. Alert required.</p>
      ) : (
        <p className="safe">No emergency alert required.</p>
      )}
    </div>
  );
}

export default PredictionResult;