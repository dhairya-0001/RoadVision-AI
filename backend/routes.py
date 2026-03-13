from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, StreamingResponse
from PIL import Image
import io
import cv2
import time
import os
import asyncio

from classification.inference import RoadClassifier
from classification.utils import load_config

router = APIRouter()
classifier = RoadClassifier()
config = load_config()

@router.get("/health")
async def health_check():
    return {"status": "ok"}

@router.post("/predict-image")
async def predict_image(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert('RGB')
        
        prediction = classifier.predict_image(image)
        return JSONResponse(content=prediction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def generate_frames(video_source=0):
    cap = cv2.VideoCapture(video_source)
    process_every_n = config['inference']['process_every_n_frames']
    frame_count = 0
    prev_time = time.time()
    last_prediction = {"condition": "Unknown", "confidence": 0.0, "warning": None}
    
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break
            
        # Optimization: frame skipping
        if frame_count % process_every_n == 0:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_frame)
            
            # Predict
            last_prediction = classifier.predict_image(pil_image)
            
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time)
        prev_time = curr_time
        
        annotated_frame = classifier.overlay_prediction(frame, last_prediction, fps)
        
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
               
        frame_count += 1
        await asyncio.sleep(0.01) # Small sleep yielding focus to other tasks
        
    cap.release()

@router.get("/video_feed")
async def video_feed():
    return StreamingResponse(generate_frames(0), media_type="multipart/x-mixed-replace; boundary=frame")

@router.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):
    try:
        os.makedirs("uploads", exist_ok=True)
        file_path = f"uploads/{file.filename}"
        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())
        return JSONResponse(content={"filename": file.filename})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/video_file_feed/{filename}")
async def video_file_feed(filename: str):
    file_path = f"uploads/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Video not found")
    return StreamingResponse(generate_frames(file_path), media_type="multipart/x-mixed-replace; boundary=frame")
