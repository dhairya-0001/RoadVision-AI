import torch
from .model import SteeringCNN
from .utils import preprocess_image
import os

class SteeringPredictor:
    def __init__(self, model_path='models/steering_model.pth'):
        self.device = torch.device('cpu') # Optimizing for low-end hardware
        self.model = SteeringCNN()
        
        if os.path.exists(model_path):
            self.model.load_state_dict(torch.load(model_path, map_location=self.device, weights_only=True))
            print(f"Loaded model from {model_path}")
        else:
            print(f"Warning: Model not found at {model_path}. Using uninitialized weights.")
            
        self.model.to(self.device)
        self.model.eval() # Set model to evaluation mode
        self.smoothed_angle = 0.0
        self.smoothing_factor = 0.2

    @torch.no_grad()
    def predict(self, image):
        """ Predict steering angle from frame and apply smoothing. """
        tensor = preprocess_image(image).to(self.device)
        prediction = self.model(tensor).item()
        
        # Smooth steering to avoid jitter
        self.smoothed_angle += self.smoothing_factor * (prediction - self.smoothed_angle)
        
        return self.smoothed_angle
