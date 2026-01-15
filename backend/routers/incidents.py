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

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.get("/", response_model=List[schemas.IncidentOut])
def list_incidents(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=500), db: Session = Depends(get_db)):
	return crud.list_incidents(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.IncidentOut, status_code=201)
def create_incident(payload: schemas.IncidentCreate, db: Session = Depends(get_db)):
	return crud.create_incident(db, payload)


@router.get("/{incident_id}", response_model=schemas.IncidentOut)
def get_incident(incident_id: int, db: Session = Depends(get_db)):
	incident = crud.get_incident(db, incident_id)
	if not incident:
		raise HTTPException(status_code=404, detail="Incident not found")
	return incident


@router.patch("/{incident_id}", response_model=schemas.IncidentOut)
def update_incident(incident_id: int, payload: schemas.IncidentUpdate, db: Session = Depends(get_db)):
	incident = crud.get_incident(db, incident_id)
	if not incident:
		raise HTTPException(status_code=404, detail="Incident not found")
	return crud.update_incident(db, incident, payload)


@router.delete("/{incident_id}", status_code=204)
def delete_incident(incident_id: int, db: Session = Depends(get_db)):
	incident = crud.get_incident(db, incident_id)
	if not incident:
		raise HTTPException(status_code=404, detail="Incident not found")
	crud.delete_incident(db, incident)
	return


