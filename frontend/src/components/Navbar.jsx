function Navbar() {
  return (
    <nav className="navbar">
      <div className="navbar-brand">
        AI Accident Detection
      </div>

      <div className="navbar-links">
        <a href="/">Home</a>
        <a href="/dashboard">Dashboard</a>
        <a href="#emergency">Emergency</a>
      </div>
    </nav>
  );
}

export default Navbar;