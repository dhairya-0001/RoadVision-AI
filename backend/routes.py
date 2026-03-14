from fastapi import APIRouter, File, UploadFile
from fastapi.responses import StreamingResponse
import cv2
import numpy as np
import time
from perception.lane_detection import detect_lanes_overlay
from model.inference import SteeringPredictor

router = APIRouter()
predictor = SteeringPredictor()

current_telemetry = {
    "steering_angle": 0.0,
    "direction": "Straight",
    "fps": 0,
    "status": "Idle" # Idle, Processing, Completed
}

def determine_direction(angle):
    if angle < -0.05:
        return "Left"
    elif angle > 0.05:
        return "Right"
    return "Straight"

# Configuration for low-end hardware
FRAME_SKIP = 2

def stream_video(video_path):
    global current_telemetry
    cap = cv2.VideoCapture(video_path)
    current_telemetry["status"] = "Processing"
    
    frame_count = 0
    start_time = time.time()
    frames_processed = 0
    
    # Check if video opened successfully
    if not cap.isOpened():
        current_telemetry["status"] = "Error"
        return
        
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        frame_count += 1
        
        # Frame skipping: Process every 2nd frame
        if frame_count % FRAME_SKIP != 0:
            continue
            
        frames_processed += 1
        
        # 1. Model Inference
        angle = predictor.predict(frame)
        current_telemetry["steering_angle"] = angle
        current_telemetry["direction"] = determine_direction(angle)
        
        # 2. Perception Overlay (Lane Detection)
        processed_frame = detect_lanes_overlay(frame)
        
        # Calculate FPS
        elapsed_time = time.time() - start_time
        if elapsed_time > 0:
            current_telemetry["fps"] = int(frames_processed / elapsed_time)
            
        # Optional fallback visual HUD on the frame itself
        cv2.putText(processed_frame, f'Steering: {angle:.2f}', (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(processed_frame, f'FPS: {current_telemetry["fps"]}', (30, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Encode Frame to JPEG stream
        _, buffer = cv2.imencode('.jpg', processed_frame)
        frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
               
    cap.release()
    current_telemetry["status"] = "Completed"

@router.get('/video_feed')
async def video_feed(video_path: str = "test_video.mp4"):
    return StreamingResponse(stream_video(video_path), media_type='multipart/x-mixed-replace; boundary=frame')

@router.get('/telemetry')
async def get_telemetry():
    return current_telemetry

@router.post('/upload_video')
async def upload_video(file: UploadFile = File(...)):
    import os
    os.makedirs('uploads', exist_ok=True)
    video_path = f"uploads/{file.filename}"
    
    with open(video_path, "wb") as buffer:
        import shutil
        shutil.copyfileobj(file.file, buffer)
        
    return {"status": "success", "video_path": video_path}
