import os
import uuid
import zipfile
import shutil
import asyncio
import json
import webbrowser
import threading
from typing import List, Optional
from datetime import datetime
from fastapi import FastAPI, WebSocket, BackgroundTasks, HTTPException, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .config import SimulationConfig, AnomalyConfig, DeviceConfig
from .engine.orchestrator import Orchestrator

app = FastAPI()

# Setup output dir
OUTPUT_DIR = "generated_logs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Browser auto-launch for standalone executable
def open_browser():
    """Open browser after server starts"""
    import time
    time.sleep(2)  # Wait for server to be ready
    webbrowser.open('http://localhost:8000')

@app.on_event("startup")
async def startup_event():
    # Launch browser in background thread (only in production/exe mode)
    if os.getenv("SYNTRIX_AUTO_BROWSER", "true").lower() == "true":
        threading.Thread(target=open_browser, daemon=True).start()



class GenerateRequest(BaseModel):
    model_config = {"extra": "ignore"}  # Ignore extra fields from frontend
    
    duration: int
    anomalies: List[AnomalyConfig]
    devices: Optional[List[DeviceConfig]] = None
    events_per_second: Optional[int] = 40



def format_syslog(log_entry):
    """Format log entry as RFC 3164 Syslog format"""
    # Priority = Facility * 8 + Severity
    # Facility 16 = local0, Severity based on log level
    severity_map = {
        'CRITICAL': 2,  # Critical
        'ERROR': 3,     # Error
        'WARN': 4,      # Warning
        'INFO': 6,      # Informational
        'DEBUG': 7      # Debug
    }
    
    level = getattr(log_entry, 'level', 'INFO')
    severity = severity_map.get(level, 6)
    priority = 16 * 8 + severity  # local0 facility
    
    # Format: <Priority>Timestamp Hostname Tag: Message
    timestamp = log_entry.timestamp.strftime('%b %d %H:%M:%S')
    service = getattr(log_entry, 'service', 'soc-synth')
    
    return f"<{priority}>{timestamp} {log_entry.host} {service}: {log_entry.message}"

async def generate_logs_task(job_id: str, config: SimulationConfig):
    """Background task to generate logs in Syslog format - ULTRA OPTIMIZED."""
    orchestrator = Orchestrator(config)
    
    # Create job directory
    job_dir = os.path.join(OUTPUT_DIR, job_id)
    os.makedirs(job_dir, exist_ok=True)
    
    log_file_path = os.path.join(job_dir, "syslog_events.log")
    
    # AGGRESSIVE buffering for maximum speed
    buffer = []
    buffer_size = 10000  # Write every 10K lines (10x larger)
    
    # 128KB file buffer for faster disk writes
    with open(log_file_path, "w", encoding="utf-8", buffering=131072) as f:
        async for entry in orchestrator.generate_stream(output_file=None, is_live=False):
            # Format as Syslog and add to buffer
            buffer.append(format_syslog(entry))
            
            # Flush buffer when full
            if len(buffer) >= buffer_size:
                f.write("\n".join(buffer) + "\n")
                buffer.clear()
        
        # Write remaining buffer
        if buffer:
            f.write("\n".join(buffer) + "\n")

    # Zip with FASTEST compression (level 1 = speed priority)
    zip_path = os.path.join(OUTPUT_DIR, f"{job_id}.zip")
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=1) as zipf:
        zipf.write(log_file_path, arcname="syslog_events.log")
    
    # Cleanup raw files
    shutil.rmtree(job_dir)


@app.post("/api/create_dataset")
async def create_dataset(req: GenerateRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())
    
    # Use default devices if not provided
    devices = req.devices or []
    
    config = SimulationConfig(
        duration_seconds=req.duration,
        anomalies=req.anomalies,
        devices=devices,
        events_per_second=req.events_per_second
    )
    
    background_tasks.add_task(generate_logs_task, job_id, config)
    return {"job_id": job_id, "status": "processing"}

@app.get("/api/download/{job_id}")
async def download_dataset(job_id: str):
    file_path = os.path.join(OUTPUT_DIR, f"{job_id}.zip")
    if os.path.exists(file_path):
        return FileResponse(file_path, media_type="application/zip", filename="soc_syslog.zip")
    raise HTTPException(status_code=404, detail="File not processing or not found")

@app.websocket("/ws/live")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    try:
        # Receive initial config from client
        data = await websocket.receive_text()
        config_dict = json.loads(data)
        
        # Parse config objects
        anomalies = [AnomalyConfig(**a) for a in config_dict.get("anomalies", [])]
        devices = [DeviceConfig(**d) for d in config_dict.get("devices", [])]
        
        config = SimulationConfig(
            duration_seconds=config_dict.get("duration", 60),
            anomalies=anomalies,
            devices=devices,
            events_per_second=config_dict.get("events_per_second", 100),
            infinite_mode=config_dict.get("infiniteMode", False)
        )
        
        orchestrator = Orchestrator(config)
        
        async for log_entry in orchestrator.generate_stream():
            payload = {
                "timestamp": log_entry.timestamp.isoformat(),
                "message": log_entry.message,
                "host": log_entry.host,
                "type": log_entry.format
            }
            await websocket.send_json(payload)
            
    except WebSocketDisconnect:
        print("Client disconnected normally")
    except Exception as e:
        print(f"WebSocket Error: {e}")
        # Only try to close if not already closed
        # We can't really check the state effectively in pure ASGI without internal access, 
        # but the try/except block protects against the crash.

# Serve frontend static files (for standalone executable)
# IMPORTANT: This must be at the END after all API routes are defined
frontend_path = os.path.join(os.path.dirname(__file__), "..", "dist", "frontend")

if os.path.exists(frontend_path):
    # 1. Serve assets folder specifically
    assets_path = os.path.join(frontend_path, "assets")
    if os.path.exists(assets_path):
        app.mount("/assets", StaticFiles(directory=assets_path), name="assets")

    # 2. Serve index.html at root
    @app.get("/")
    async def serve_root():
        index_path = os.path.join(frontend_path, "index.html")
        if os.path.exists(index_path):
            return FileResponse(index_path)
        return {"error": "Frontend not found"}

    # 3. Catch-all for other static files (logo.svg) and SPA routing
    @app.get("/{full_path:path}")
    async def catch_all(full_path: str):
        # Skip API routes just in case
        if full_path.startswith("api") or full_path.startswith("ws"):
             raise HTTPException(status_code=404)

        # Check if file exists in frontend dist
        file_path = os.path.join(frontend_path, full_path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return FileResponse(file_path)
        
        # Fallback to index.html for SPA routing (e.g. /dashboard)
        index_path = os.path.join(frontend_path, "index.html")
        if os.path.exists(index_path):
            return FileResponse(index_path)
        
        raise HTTPException(status_code=404)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

