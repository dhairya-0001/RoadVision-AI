from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from backend.routes import router
import os

app = FastAPI(title="NeuroDrive AI")

# Ensure required directories exist for the project structure
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("frontend/templates", exist_ok=True)
os.makedirs("frontend/static", exist_ok=True)

# Mount static and templates using absolute paths based on app current working directory
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")

app.include_router(router)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    # When running normally from root directory
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
