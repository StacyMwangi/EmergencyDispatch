from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import json
from datetime import datetime

app = FastAPI(title="Emergency Dispatch API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock data
emergencies = []
vehicles = [
    {"id": "AMB001", "type": "AMBULANCE", "status": "AVAILABLE", "licensePlate": "KCA 123A", "isOperational": True, "currentLocation": {"address": "Nairobi Hospital", "latitude": -1.2921, "longitude": 36.8219}},
    {"id": "FIRE001", "type": "FIRE_TRUCK", "status": "DISPATCHED", "licensePlate": "KCB 456B", "isOperational": True, "currentLocation": {"address": "Westlands", "latitude": -1.2676, "longitude": 36.8108}},
    {"id": "POL001", "type": "POLICE_CAR", "status": "AVAILABLE", "licensePlate": "KCC 789C", "isOperational": True, "currentLocation": {"address": "CBD", "latitude": -1.2864, "longitude": 36.8172}}
]

@app.get("/")
def root():
    return {"message": "Emergency Dispatch API is running"}

@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/emergencies")
def get_emergencies():
    return {"emergencies": emergencies}

@app.get("/vehicles")
def get_vehicles():
    return {"vehicles": vehicles}

@app.post("/report")
def report_emergency(emergency: dict):
    emergency["id"] = f"EMG{len(emergencies)+1:03d}"
    emergency["status"] = "ACTIVE"
    emergency["reportedAt"] = datetime.now().isoformat()
    emergencies.append(emergency)
    return {"message": "Emergency reported successfully", "id": emergency["id"]}

# Serve static files
app.mount("/", StaticFiles(directory="../frontend", html=True), name="frontend")