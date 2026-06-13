function Header() {
  return (
    <div className="chat-header">
      <div className="header-badge">
        <span className="pulse-dot" />
        AI online
      </div>

      <div className="title-row">
        <div className="icon-circle">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none"
            stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
            <path d="M3 12h3l3-8 4 16 3-8h5" />
          </svg>
        </div>
        <h2>Medical Chatbot</h2>
      </div>

      <p>AI-Powered Medical Assistant</p>

      <div className="ecg-wrap">
        <svg width="240" height="32" viewBox="0 0 240 32" fill="none">
          <polyline className="ecg-line"
            points="0,18 25,18 35,18 44,3 52,28 60,3 68,18 90,18 115,18 125,18 134,3 142,28 150,3 158,18 180,18 205,18 215,18 224,3 232,28 240,18"
            stroke="#e24b4a" strokeWidth="1.5"
            strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </div>
    </div>
  );
}

export default Header;