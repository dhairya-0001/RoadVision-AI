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
