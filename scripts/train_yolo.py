import os
from ultralytics import YOLO

def main():
    # Load a model (we use a pretrained YOLOv8n to save training time)
    model = YOLO("yolov8n.pt")  

    # Define path to dataset yaml
    yaml_path = os.path.abspath(r"C:\Users\chira\c\low_visibility_project\data\dataset.yaml")
    
    if not os.path.exists(yaml_path):
        print(f"Dataset not found at {yaml_path}. Did you run prepare_data.py?")
        return
        
    print(f"Starting training on {yaml_path}...")
    
    # Train the model
    results = model.train(
        data=yaml_path,
        epochs=10, # Keep short for demonstration, user can increase
        imgsz=640,
        batch=16,
        name="helmet_detection",
        project=r"C:\Users\chira\c\low_visibility_project\model",
        exist_ok=True
    )
    
    print("Training complete! Evaluating metrics...")
    
    # Evaluate the model
    metrics = model.val()
    
    print("--- EVALUATION METRICS ---")
    print(f"mAP50: {metrics.box.map50:.3f}")
    print(f"mAP50-95: {metrics.box.map:.3f}")
    print(f"Precision: {metrics.box.mp:.3f}")
    print(f"Recall: {metrics.box.mr:.3f}")
    
if __name__ == "__main__":
    main()
