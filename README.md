# Real-Time Helmet Detection with Low-Visibility Enhancement

> This project uses classical image enhancement techniques as a fast approximation of GAN-based low-visibility enhancement. Future work includes CycleGAN or diffusion-based approaches.

## Overview
A full-stack application designed to perform real-time helmet detection under low-visibility conditions. It features a FastAPI backend running a YOLOv8 object detection model with fast GPU-free image enhancement pipelines, and a React-based frontend dashboard with a premium dark-mode aesthetic for metrics, image uploads, and live webcam analysis.

## Features
- **Real-Time Webcam Inference**: WebSockets integration for continuous processing.
- **Image Upload Integration**: Single image analysis.
- **Low-Visibility Enhancement**: CLAHE and Gamma Correction preprocessing algorithms.
- **Safety Alerts**: Automatic UI alerts when a "No Helmet" classification is confidence-mapped.
- **Evaluation Dashboard**: Calculates and tracks models metrics.

## Tech Stack
**Frontend**: React (Vite), Axios, WebSockets, Vanilla CSS (Glassmorphism & CSS Variables)
**Backend**: FastAPI, Uvicorn, Python-Multipart
**AI/CV Core**: OpenCV (Enhancement), Ultralytics YOLOv8, PyTorch
**Metrics**: Scikit-Learn, NumPy

## Requirements & Setup

### 1. Backend Server Setup
From the `low_visibility_project` directory, set up the Python backend environment.
```bash
# Recommended: Create a virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Frontend Dashboard Setup
In a new terminal window, initialize the Vite frontend inside the `frontend` folder:
```bash
cd frontend
npm install
```

## Running the Application

### Start the Backend
From the root project directory (with the venv activated):
```bash
uvicorn backend.main:app --reload
```
The FastAPI instance will launch at `http://localhost:8000`.

### Start the Frontend
From the `frontend` directory:
```bash
npm start
```
Or `npm run dev`. Navigate to `http://localhost:3000` to view the Dashboard!

## Custom Model Training (Kaggle Dataset)
To use the custom Kaggle dataset and train your own YOLOv8 model instead of the default pretrained model:

1. **Prepare Data**:
   Ensure your XML files are in `C:\Users\chira\Downloads\archive\annotations` and images in `...\images`.
   Run the converter to split 80/20 into `data/`:
   ```bash
   python scripts/prepare_data.py
   ```
2. **Train YOLOv8**:
   Once `data/dataset.yaml` is generated, run the trainer:
   ```bash
   python scripts/train_yolo.py
   ```
   *This saves the best weights into `model/weights/best.pt` which the backend will automatically pick up!*

## API Usage Reference
* `POST /detect`: Send an image multipart form. Receives standard JSON schema response of box data, text arrays, and base64 processed image array. (Form flag `enhance=true` invokes CV tuning).
* `WS /ws/video`: Establish WS handshake for stream chunk processing.
* `GET /metrics`: Response containing standard JSON payload metrics object.
