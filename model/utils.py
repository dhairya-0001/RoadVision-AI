import cv2
import numpy as np
import torch

def preprocess_image(img):
    """
    Preprocess image for inference (Behavioral Cloning).
    Expected shape: [H, W, 3] (OpenCV BGR)
    Output shape: [1, 3, 66, 200] (Tensor RGB)
    """
    # Convert BGR (OpenCV) to RGB (training format typically)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Crop top (sky/background) and bottom (car hood)
    # Assumes typical simulator image format (e.g., 160x320)
    h, w, _ = img.shape
    img_cropped = img[int(h*0.35):int(h*0.85), :] 
    
    # Resize to 66x200 as required by the model
    img_resized = cv2.resize(img_cropped, (200, 66))
    
    # Normalize pixel values
    img_normalized = img_resized / 255.0
    
    # Transpose to Channel, Height, Width
    img_transposed = img_normalized.transpose(2, 0, 1)
    
    # Add batch dimension and convert to tensor
    tensor = torch.tensor(img_transposed, dtype=torch.float32).unsqueeze(0)
    return tensor
