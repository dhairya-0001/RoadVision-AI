import os
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'

import torch
import torch.nn as nn
import torch.optim as optim
from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader
import os

from classification.utils import load_config, get_transforms
from classification.model import get_model

def train():
    config = load_config()
    input_size = config['dataset']['input_size']
    batch_size = config['dataset']['batch_size']
    epochs = config['training']['epochs']
    lr = config['training']['learning_rate']
    model_path = config['model']['path']
    classes = config['dataset']['classes']
    
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[*] Training on device: {device}")
    
    train_transform, _ = get_transforms(input_size)
    
    train_dir = "dataset/road_conditions"
    if not os.path.exists(train_dir) or not os.listdir(train_dir):
        print(f"[!] Dataset directory not found or is empty: {train_dir}")
        print("Please structure your data inside dataset/road_conditions/ with class subfolders: Dry, Wet, Snowy, Damaged.")
        return
        
    dataset = ImageFolder(root=train_dir, transform=train_transform)
    dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
    
    model = get_model(num_classes=len(classes))
    model = model.to(device)
    
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=lr)
    
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        
        for inputs, labels in dataloader:
            inputs, labels = inputs.to(device), labels.to(device)
            
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item() * inputs.size(0)
            
        epoch_loss = running_loss / len(dataset)
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {epoch_loss:.4f}")
        
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    torch.save(model.state_dict(), model_path)
    print(f"[*] Model successfully trained and saved to {model_path}")

if __name__ == "__main__":
    train()
