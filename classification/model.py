import torch
import torch.nn as nn
from torchvision.models import mobilenet_v2, MobileNet_V2_Weights

def get_model(num_classes=4):
    """
    Returns a MobileNetV2 model appropriate for our Road Classification task.
    """
    # Load MobileNetV2 pretrained on ImageNet
    model = mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT)
    
    # Freeze early layers for faster training and to preserve generic feature extractors
    for param in model.features.parameters():
        param.requires_grad = False
        
    # Replace the final classification layer
    model.classifier[1] = nn.Sequential(
        nn.Dropout(0.2),
        nn.Linear(model.last_channel, num_classes)
    )
    
    return model
