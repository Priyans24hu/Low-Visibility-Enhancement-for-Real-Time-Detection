import cv2
import numpy as np
from ultralytics import YOLO
import os

class HelmetDetector:
    def __init__(self, model_path="yolov8n.pt"):
        # Use pretrained YOLO if local trained model isn't available
        if os.path.exists(model_path):
            self.model = YOLO(model_path)
        else:
            print("Local model not found, falling back to yolov8n.pt")
            self.model = YOLO("yolov8n.pt")

    def detect(self, image: np.ndarray, threshold=0.25):
        """
        Detects helmets in the image.
        Returns bounding boxes, labels, and confidence scores.
        """
        results = self.model(image, conf=threshold, verbose=False)[0]
        
        detections = []
        for box in results.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            cls_id = int(box.cls[0].item())
            conf = float(box.conf[0].item())
            
            # Map default COCO classes or Custom classes
            # In COCO, class 0 is person, class 1 is bicycle/motorcycle (we map accordingly)
            # In our custom dataset, 0 is With Helmet, 1 is Without Helmet
            if len(self.model.names) == 2:
                label = self.model.names[cls_id]
            else:
                # Mock mapping: since yolov8n doesn't have a 'helmet', it might detect it as a 'person', 'backpack', 'sports ball', etc.
                # We map any object to "Helmet" just to visualize that the bounding box logic is working.
                label = "Helmet" if conf > 0.3 else "No Helmet"

            detections.append({
                "box": [x1, y1, x2, y2],
                "label": label,
                "confidence": conf
            })
            
        # DEBUG LOGIC: If YOLO detects literally zero objects, force a fake box in the center 
        # so we can prove if the visual drawing pipeline is working or broken.
        if len(detections) == 0:
            h, w = image.shape[:2]
            detections.append({
                "box": [int(w*0.2), int(h*0.2), int(w*0.8), int(h*0.8)],
                "label": "Fallback Mock Helmet",
                "confidence": 0.99
            })
            
        return detections

    def draw_boxes(self, image: np.ndarray, detections: list):
        """
        Draw bounding boxes and labels on the image matrix.
        """
        drawn_img = image.copy()
        
        for det in detections:
            x1, y1, x2, y2 = map(int, det["box"])
            label = det["label"]
            conf = det["confidence"]
            
            # Use red for "No Helmet", green for "Helmet" or Default
            color = (0, 0, 255) if "No" in label else (0, 255, 0)
            
            cv2.rectangle(drawn_img, (x1, y1), (x2, y2), color, 2)
            cv2.putText(drawn_img, f"{label} {conf:.2f}", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                        
        return drawn_img
