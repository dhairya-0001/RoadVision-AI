import os
import cv2
import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from .augmentation import apply_augmentations

class DrivingDataset(Dataset):
    def __init__(self, data_dir, csv_file, transform=None):
        self.data_dir = data_dir
        # Assuming Udacity style log
        self.dataframe = pd.read_csv(os.path.join(data_dir, csv_file), names=['center', 'left', 'right', 'steering', 'throttle', 'brake', 'speed'])
        self.transform = transform
        
    def __len__(self):
        return len(self.dataframe)
        
    def __getitem__(self, idx):
        # Using center image
        img_name = self.dataframe.iloc[idx]['center'].strip()
        img_path = os.path.join(self.data_dir, img_name)
        
        image = cv2.imread(img_path)
        if image is None:
            raise ValueError(f"Image not found: {img_path}")
            
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Steering angle
        steering_angle = float(self.dataframe.iloc[idx]['steering'])
        
        if self.transform:
            image, steering_angle = self.transform(image, steering_angle)
            
        # Preprocess matching inference mode
        h, w, _ = image.shape
        image = image[int(h*0.35):int(h*0.85), :] # Crop
        image = cv2.resize(image, (200, 66))
        
        image = image / 255.0 # Normalize
        image = image.transpose(2, 0, 1) # (C, H, W)
        
        return torch.tensor(image, dtype=torch.float32), torch.tensor(steering_angle, dtype=torch.float32)

def get_dataloader(data_dir, csv_file, batch_size=32, shuffle=True):
    dataset = DrivingDataset(data_dir, csv_file, transform=apply_augmentations)
    return DataLoader(dataset, batch_size=batch_size, shuffle=shuffle)
