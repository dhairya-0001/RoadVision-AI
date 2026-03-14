import torch
import torch.nn as nn
import torch.optim as optim
import sys
import os

# Ensure project root is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from model.model import SteeringCNN
from training.dataset_loader import get_dataloader

def train_model(data_dir, csv_file, epochs=10, batch_size=32, lr=1e-3, save_path='models/steering_model.pth'):
    device = torch.device("cpu") # Focus on low-end hardware capabilities
    print(f"Using device: {device}")
    
    # Create models directory if needed
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    
    model = SteeringCNN().to(device)
    optimizer = optim.Adam(model.parameters(), lr=lr)
    criterion = nn.MSELoss()
    
    try:
        dataloader = get_dataloader(data_dir, csv_file, batch_size=batch_size)
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return
        
    print(f"Starting training on {device} for {epochs} epochs...")
    
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        
        for i, (images, steering) in enumerate(dataloader):
            images, steering = images.to(device), steering.to(device)
            
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs.squeeze(), steering)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item()
            
        avg_loss = running_loss / len(dataloader)
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {avg_loss:.4f}")
        
    # Save the model weights
    torch.save(model.state_dict(), save_path)
    print(f"Model saved to {save_path}")

if __name__ == "__main__":
    train_model(data_dir="data/", csv_file="driving_log.csv")
