<<<<<<< HEAD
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
=======
<<<<<<< HEAD
# RoadVision AI

RoadVision AI is a lightweight Road Surface Condition Classification system built specifically for CPU-execution on low-end hardware. It aims to accurately classify real-world road states (Dry, Wet, Snowy, or Damaged) in real-time from camera or video feeds, aiding in safe driving behavior.

## Project Overview

This tool acts as a prototype for advanced perception modules utilized inside Advanced Driver Assistance Systems (ADAS) and autonomous vehicles. The system predicts surface types and issues responsive safety warnings (e.g., "Low Traction", "Slippery Road") when dangerous conditions are detected. 

## Model Architecture and Transfer Learning

The vision core utilizes **MobileNetV2** combined with Transfer Learning:
- **Optimization**: MobileNetV2 uses depthwise separable convolutions to drastically reduce parameters, making inference extremely fast on standard CPUs.
- **Transfer Learning**: Pre-trained on ImageNet, we froze the early convolutional feature extractors and fine-tuned the final fully-connected layer to target our 4 distinct classes.
- **Output Classes**: `Dry`, `Wet`, `Snowy`, `Damaged`.

## Dataset Preparation pipeline

Our simple dataset curation pipeline focuses on minimal, effective augmentations to improve robustness:
- Resize to 128x128 for speed.
- Normalization aligned with ImageNet logic.
- Lightweight augmentations (horizontal flip, subtle 10-degree rotations, +/- brightness jitter).

## System Architecture

- **Backend**: Built with `FastAPI` to serve asynchronous API endpoints and WebRTC/Multipart-stream endpoints for live video streaming.
- **Frontend**: A minimal, responsive HTML/JS interface wrapped in an engaging futuristic/cyberpunk dark mode design.
- **Inference Module**: Deep learning operations backed by PyTorch, optimized with `.eval()`, `torch.no_grad()`, and automated frame dropping to maintain real-time tracking performance.

## Optimization Techniques Implemented

* **Inference Guarding (`torch.no_grad()`)**: Removes memory overhead related to gradient tracking.
* **Conditional Frame Skipping**: Configurable via `config.yaml` to process only every $N$'th frame.
* **Low Resolution Processing**: Reduced input resolution footprint speeds up the computation drastically.
* **Asynchronous Web Handlers**: `yield` and `asyncio.sleep` to allow server background execution during frame processing.

## Installation Steps

1. Install Python 3.8+ or activate your environment.
2. Navigate to this directory and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Prepare the model weights! Check and modify `config.yaml` to configure paths. Place your `.pth` model into `models/road_classifier.pth` or use the trainer.

## Getting Started

1. Place your data in `dataset/road_conditions/Dry`, etc., if you intend to train. Otherwise skip to step 3. 
2. **Train your model**:
   ```bash
   python -m classification.train
   ```
3. **Run the AI Dashboard**:
   ```bash
   uvicorn backend.main:app --reload
   ```
4. Access via **`http://localhost:8000`**. Use the UI's mode selection to try Webcam, Image, or Video classifications! 
=======
# RoadVision-AI
Developed a CPU-optimized road surface classification system using MobileNetV2 transfer learning to detect dry, wet, snowy, and damaged roads in real time, deployed through an interactive FastAPI web dashboard for autonomous driving safety analysis.
>>>>>>> 42d25bd8b179bd3ba573dbf396cc58bb1048dac7
>>>>>>> 104e8a0c8902f0b73df18c54f76e955d6af94391
