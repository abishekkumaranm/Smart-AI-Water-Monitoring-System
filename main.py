from fastapi import FastAPI, Depends, HTTPException, WebSocket
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from typing import List

import models
from database import engine
from dependencies import get_db
from schemas import WaterInput
import crud
import cleanup
import ai_engine
import alerts
import analytics

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart AI Water Monitoring API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store active WebSocket connections
connections: List[WebSocket] = []


# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connections.append(websocket)
    print("WebSocket connected. Total:", len(connections))
    try:
        while True:
            await websocket.receive_text()
    except:
        if websocket in connections:
            connections.remove(websocket)
            print("WebSocket disconnected. Total:", len(connections))


# Data endpoint (REAL-TIME PUSH ENABLED)
@app.post("/data")
async def receive_data(data: WaterInput, db: Session = Depends(get_db)):
    try:
        # Cleanup old data
        cleanup.delete_old_records(db)

        # Store new reading
        crud.create_reading(db, data)

        # Get last 10 readings for AI trend logic
        last_readings = crud.get_last_readings(db, 10)

        # AI evaluation
        result = ai_engine.evaluate(data, last_readings)

        # Send SMS if unsafe or critical
        if result["status"] in ["UNSAFE", "CRITICAL"]:
            alerts.send_sms(
                ", ".join(result.get("reasons", [])),
                result.get("recommendation", "")
            )

        # Build full payload including sensor values
        payload = {
            "tds": data.tds,
            "turbidity": data.turbidity,
            "temperature": data.temperature,
            "ph": data.ph,
            **result
        }

        # Debug print to confirm
        print("WEBSOCKET PAYLOAD:", payload)

        # Push real-time update to all connected clients
        for connection in connections:
            try:
                await connection.send_json(payload)
            except:
                pass

        return payload

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Analytics endpoint
@app.get("/analytics")
def analytics_endpoint(db: Session = Depends(get_db)):
    try:
        return analytics.get_analytics(db)
    except:
        raise HTTPException(status_code=500, detail="Analytics error")