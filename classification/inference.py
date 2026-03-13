import torch
import torch.nn.functional as F
from PIL import Image
import cv2
import yaml
import os

from classification.utils import load_config, get_transforms
from classification.model import get_model

class RoadClassifier:
    def __init__(self, config_path="config.yaml"):
        self.config = load_config(config_path)
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.classes = self.config['dataset']['classes']
        self.num_classes = len(self.classes)
        self.threshold = self.config['inference']['confidence_threshold']
        
        self.model = get_model(num_classes=self.num_classes)
        model_path = self.config['model']['path']
        
        if os.path.exists(model_path):
            try:
                self.model.load_state_dict(torch.load(model_path, map_location=self.device))
                print(f"[*] Loaded model from {model_path}")
            except Exception as e:
                print(f"[!] Error loading model weights: {e}")
        else:
            print(f"[!] Warning: Model weights not found at {model_path}. Using initialized weights.")
            
        self.model = self.model.to(self.device)
        self.model.eval() # Set model to evaluation mode for inference
        
        _, self.transform = get_transforms(self.config['dataset']['input_size'])
        
    def predict_image(self, image_pil):
        input_tensor = self.transform(image_pil).unsqueeze(0).to(self.device)
        
        with torch.no_grad(): # Optimization for inference
            outputs = self.model(input_tensor)
            probs = F.softmax(outputs, dim=1)
            confidence, predicted = torch.max(probs, 1)
            
        class_idx = predicted.item()
        condition = self.classes[class_idx]
        conf_score = confidence.item()
        
        # Determine warning based on logic
        warning = None
        if condition in ["Wet", "Snowy", "Damaged"]:
            if condition == "Wet": warning = "Slippery Road"
            elif condition == "Snowy": warning = "Low Traction"
            elif condition == "Damaged": warning = "Road Damage Detected"
            
        return {
            "condition": condition,
            "confidence": conf_score,
            "warning": warning
        }
        
    def overlay_prediction(self, frame, prediction, fps=None):
        condition = prediction['condition']
        confidence = prediction['confidence']
        warning = prediction['warning']
        
        color = (0, 255, 0) # Green for Dry
        if condition in ["Wet", "Snowy"]:
            color = (0, 165, 255) # Orange
        if condition == "Damaged":
            color = (0, 0, 255) # Red
            
        cv2.putText(frame, f"Condition: {condition} ({confidence:.2f})", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                    
        if warning:
            cv2.putText(frame, f"WARNING: {warning}", (10, 70), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                        
        if fps:
            cv2.putText(frame, f"FPS: {fps:.1f}", (10, 110), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
            
        return frame
