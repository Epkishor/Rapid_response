function EmergencyPanel({ result }) {
  if (!result || !result.alert_required) {
    return null;
  }

  return (
    <div className="emergency-section">
      <h2>Emergency Actions</h2>

      <p>Accident confidence is high. Please verify before sending alert.</p>

      <button className="alert-button">
        Send Alert
      </button>
    </div>
  );
}

export default EmergencyPanel;