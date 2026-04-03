import React, { useState } from 'react';
import axios from 'axios';

const ImageUpload = ({ enhance }) => {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [resultImage, setResultImage] = useState(null);
  const [alert, setAlert] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  const handleDrop = (e) => {
    e.preventDefault();
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileSelected(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFileSelected(e.target.files[0]);
    }
  };

  const handleFileSelected = (file) => {
    setFile(file);
    setPreview(URL.createObjectURL(file));
    setResultImage(null);
    setAlert(false);
  };

  const processImage = async () => {
    if (!file) return;
    setLoading(true);

    const formData = new FormData();
    formData.append('file', file);
    formData.append('enhance', enhance);

    try {
      const response = await axios.post('http://localhost:8000/detect', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      const data = response.data;
      if (data.image) {
        setResultImage(`data:image/jpeg;base64,${data.image}`);
      }
      setAlert(data.has_no_helmet_alert);
    } catch (error) {
      console.error('Error processing image:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard-panel glass-panel">
      <h2 style={{ marginBottom: '1.5rem' }}>Upload Image</h2>
      
      {!preview ? (
        <div 
          className="upload-area"
          onDragOver={handleDragOver}
          onDrop={handleDrop}
          onClick={() => document.getElementById('file-upload').click()}
        >
          <svg style={{width:'64px', height:'64px', color:'var(--text-secondary)'}} fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12" /></svg>
          <p style={{ marginTop: '1rem', color: 'var(--text-secondary)' }}>Click or drag image to upload</p>
          <input 
            id="file-upload" 
            type="file" 
            accept="image/*" 
            style={{ display: 'none' }} 
            onChange={handleChange}
          />
        </div>
      ) : (
        <div style={{ width: '100%', textAlign: 'center' }}>
          <img 
            src={resultImage || preview} 
            alt="Preview" 
            className="image-preview"
          />
          <div style={{ marginTop: '1.5rem' }}>
            <button className="btn-primary" onClick={processImage} disabled={loading}>
              {loading ? 'Processing...' : 'Run Detection'}
            </button>
            <button 
              className="btn-primary" 
              style={{ background: 'transparent', border: '1px solid var(--text-secondary)', marginLeft: '1rem' }}
              onClick={() => { setPreview(null); setFile(null); setResultImage(null); }}
            >
              Clear
            </button>
          </div>
        </div>
      )}

      {alert && (
        <div className="alert-banner">
          ⚠️ ALERT: No Helmet Detected!
        </div>
      )}
    </div>
  );
};

export default ImageUpload;
