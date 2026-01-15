from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import get_db
import schemas
import crud
import models

router = APIRouter(prefix="/vehicles", tags=["vehicles"])


@router.get("/", response_model=List[schemas.VehicleOut])
def list_vehicles(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=500), db: Session = Depends(get_db)):
	return crud.list_vehicles(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.VehicleOut, status_code=201)
def create_vehicle(payload: schemas.VehicleCreate, db: Session = Depends(get_db)):
	return crud.create_vehicle(db, payload)


@router.get("/{vehicle_id}", response_model=schemas.VehicleOut)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
	vehicle = crud.get_vehicle(db, vehicle_id)
	if not vehicle:
		raise HTTPException(status_code=404, detail="Vehicle not found")
	return vehicle


@router.patch("/{vehicle_id}", response_model=schemas.VehicleOut)
def update_vehicle(vehicle_id: int, payload: schemas.VehicleUpdate, db: Session = Depends(get_db)):
	vehicle = crud.get_vehicle(db, vehicle_id)
	if not vehicle:
		raise HTTPException(status_code=404, detail="Vehicle not found")
	return crud.update_vehicle(db, vehicle, payload)


@router.delete("/{vehicle_id}", status_code=204)
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
	vehicle = crud.get_vehicle(db, vehicle_id)
	if not vehicle:
		raise HTTPException(status_code=404, detail="Vehicle not found")
	crud.delete_vehicle(db, vehicle)
	return


