import React, { useState } from 'react';
import ImageUpload from './components/ImageUpload';
import WebcamStream from './components/WebcamStream';
import MetricsPanel from './components/MetricsPanel';

function App() {
  const [activeTab, setActiveTab] = useState('upload');
  const [enhance, setEnhance] = useState(false);

  return (
    <div className="app-container">
      <div className="bg-gradient"></div>
      
      <header className="header glass-panel">
        <h1 className="title">Helmet Detection <span className="highlight">Core</span></h1>
        <p className="subtitle">Real-time low-visibility enhancement & detection</p>
      </header>

      <div className="main-content">
        <div className="controls glass-panel">
          <div className="tabs">
            <button 
              className={`tab-btn ${activeTab === 'upload' ? 'active' : ''}`}
              onClick={() => setActiveTab('upload')}
            >
              Image Upload
            </button>
            <button 
              className={`tab-btn ${activeTab === 'webcam' ? 'active' : ''}`}
              onClick={() => setActiveTab('webcam')}
            >
              Live Webcam
            </button>
          </div>
          
          <div className="toggle-container">
            <span>Low-Visibility Enhance</span>
            <label className="switch">
              <input 
                type="checkbox" 
                checked={enhance} 
                onChange={() => setEnhance(!enhance)}
              />
              <span className="slider round"></span>
            </label>
          </div>
        </div>

        <div className="workspace">
          {activeTab === 'upload' ? (
            <ImageUpload enhance={enhance} />
          ) : (
            <WebcamStream enhance={enhance} />
          )}
          
          <MetricsPanel />
        </div>
      </div>
    </div>
  );
}

export default App;
