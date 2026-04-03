import React, { useRef, useEffect, useState, useCallback } from 'react';
import Webcam from 'react-webcam';

const WebcamStream = ({ enhance }) => {
  const webcamRef = useRef(null);
  const canvasRef = useRef(null);
  const [isStreaming, setIsStreaming] = useState(false);
  const [alert, setAlert] = useState(false);
  const socketRef = useRef(null);

  const startStream = useCallback(() => {
    setIsStreaming(true);
    socketRef.current = new WebSocket('ws://localhost:8000/ws/video');
    
    socketRef.current.onopen = () => {
      console.log('WebSocket Connected');
    };

    socketRef.current.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.detections) {
        drawBoundingBoxes(data.detections);
        setAlert(data.detections.some(d => d.label.includes('No')));
      }
    };
  }, []);

  const stopStream = useCallback(() => {
    setIsStreaming(false);
    if (socketRef.current) {
      socketRef.current.close();
    }
    // Clear canvas
    if (canvasRef.current && webcamRef.current?.video) {
        const ctx = canvasRef.current.getContext('2d');
        ctx.clearRect(0, 0, canvasRef.current.width, canvasRef.current.height);
    }
  }, []);

  useEffect(() => {
    let interval;
    if (isStreaming) {
      interval = setInterval(() => {
        if (webcamRef.current && socketRef.current?.readyState === WebSocket.OPEN) {
          const imageSrc = webcamRef.current.getScreenshot();
          if (imageSrc) {
            socketRef.current.send(JSON.stringify({ frame: imageSrc, enhance }));
          }
        }
      }, 300); // Send ~3 frames per second for real-time inference loop
    } else {
      clearInterval(interval);
    }

    return () => clearInterval(interval);
  }, [isStreaming, enhance]);

  const drawBoundingBoxes = (detections) => {
    const video = webcamRef.current?.video;
    const canvas = canvasRef.current;
    if (!video || !canvas) return;

    // Make canvas same size as video dimension strictly
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    const ctx = canvas.getContext('2d');
    
    ctx.clearRect(0, 0, canvas.width, canvas.height); // clear previous

    detections.forEach(det => {
      const [x1, y1, x2, y2] = det.box;
      const isViolation = det.label.includes('No');
      
      ctx.strokeStyle = isViolation ? '#ef4444' : '#10b981'; // Red / Green
      ctx.lineWidth = 4;
      ctx.strokeRect(x1, y1, x2 - x1, y2 - y1);
      
      // Draw Label Background
      ctx.fillStyle = isViolation ? '#ef4444' : '#10b981';
      const textWidth = ctx.measureText(`${det.label} ${(det.confidence*100).toFixed(0)}%`).width;
      ctx.fillRect(x1, y1 - 25, textWidth + 10, 25);
      
      // Draw Label Text
      ctx.fillStyle = '#ffffff';
      ctx.font = '16px Inter sans-serif';
      ctx.fillText(`${det.label} ${(det.confidence*100).toFixed(0)}%`, x1 + 5, y1 - 6);
    });
  };

  return (
    <div className="dashboard-panel glass-panel">
      <h2 style={{ marginBottom: '1.5rem' }}>Live Webcam Feed</h2>
      
      <div className="webcam-container">
        <Webcam
          ref={webcamRef}
          audio={false}
          screenshotFormat="image/jpeg"
          videoConstraints={{ facingMode: "user" }}
          style={{ width: '100%', display: 'block' }}
        />
        <canvas
          ref={canvasRef}
          className="overlay"
        />
      </div>

      <div style={{ marginTop: '1.5rem' }}>
        {!isStreaming ? (
          <button className="btn-primary" onClick={startStream}>
            Start Detection
          </button>
        ) : (
          <button 
            className="btn-primary" 
            style={{ background: 'var(--danger)', boxShadow: '0 4px 15px rgba(239, 68, 68, 0.4)' }}
            onClick={stopStream}
          >
            Stop Detection
          </button>
        )}
      </div>

      {alert && (
        <div className="alert-banner">
          ⚠️ ALERT: No Helmet Detected!
        </div>
      )}
    </div>
  );
};

export default WebcamStream;
