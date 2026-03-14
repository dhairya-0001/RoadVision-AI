# NeuroDrive AI - Autonomous Driving Simulation

## Project Overview
NeuroDrive AI is a lightweight end-to-end autonomous driving simulation system that predicts steering angles directly from camera images. Designed to run efficiently on low-end hardware (CPU only), it demonstrates how neural networks can learn driving behavior using visual inputs and behavioral cloning.

## Behavioral Cloning
Behavioral Cloning is a method where a neural network is trained to mimic human actions. In this project, the model learns the relationship between the front-facing camera images and the corresponding steering angles recorded by a human driver in a simulator.

## CNN Steering Architecture
The deep learning model is inspired by NVIDIA's end-to-end autonomous driving architecture, simplified for CPU performance.
- **Input:** 66x200 RGB Image
- **CNN Layers:** 3 Convolutional layers with ReLU activations extract essential road and lane features.
- **Fully Connected Layers:** 2 Dense layers to compute the final steering value.
- **Output:** A single continuous value representing the steering angle.

## Dataset Preparation
Using the Udacity Self-Driving Car Simulator dataset:
1. **Resize:** Images are cropped and resized to 66x200.
2. **Normalize:** Pixel values are normalized.
3. **Augmentation:** Light augmentation such as brightness variation, horizontal flipping (with inverted steering angles), and slight rotation are applied to improve model robustness.

## System Architecture

```text
Camera Frame / Video
        │
        ▼
   Preprocessing  (Resize: 66x200, Normalize)
        │
        ▼
   CNN Model      (Feature Extraction & Fully Connected layers)
        │
        ▼
Steering Output   (Predicted Steering Angle)
        │
        ▼
 Visualization    (Steering Dashboard, Lane Overlay, FPS)
```

## Optimization Strategies
To ensure smooth performance on 8GB RAM CPU-only systems:
- **Frame Skipping:** Processes every 2nd frame to reduce compute load.
- **Resolution Scaling:** Works with lightweight 66x200 resolution.
- **Steering Smoothing:** Applies a moving average filter to prevent jittery steering.
- **Inference Mode:** Runs with `torch.no_grad()` and `model.eval()`.

## Installation Instructions

1. Clone the repository and navigate to the project root.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Instructions

1. Start the backend server:
   ```bash
   python backend/main.py
   ```
2. Open your browser and navigate to `http://localhost:8000`.
3. Upload a driving video or image to see the simulation in action!

## Resume-Ready Project Description
**NeuroDrive AI: End-to-End Autonomous Driving Simulator**
Developed a lightweight deep learning system utilizing Convolutional Neural Networks (Behavioral Cloning) to predict steering angles from raw camera feeds. Implemented a full-stack dashboard with FastAPI and OpenCV lane detection, optimized for real-time CPU inference (frame skipping, smooth filtering, `torch.no_grad()`). Demonstrated proficiency in PyTorch, modern UI design, and efficient video processing pipelines.
