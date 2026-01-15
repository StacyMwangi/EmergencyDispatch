from sqlalchemy.orm import Session
from typing import Optional, List
import models
import schemas


# Vehicles
def create_vehicle(db: Session, data: schemas.VehicleCreate) -> models.Vehicle:
	vehicle = models.Vehicle(**data.model_dump())
	db.add(vehicle)
	db.commit()
	db.refresh(vehicle)
	return vehicle


def get_vehicle(db: Session, vehicle_id: int) -> Optional[models.Vehicle]:
	return db.get(models.Vehicle, vehicle_id)


def list_vehicles(db: Session, skip: int = 0, limit: int = 100) -> List[models.Vehicle]:
	return db.query(models.Vehicle).offset(skip).limit(limit).all()


def update_vehicle(db: Session, vehicle: models.Vehicle, data: schemas.VehicleUpdate) -> models.Vehicle:
	for k, v in data.model_dump(exclude_unset=True).items():
		setattr(vehicle, k, v)
	db.add(vehicle)
	db.commit()
	db.refresh(vehicle)
	return vehicle


def delete_vehicle(db: Session, vehicle: models.Vehicle) -> None:
	db.delete(vehicle)
	db.commit()


# Incidents
def create_incident(db: Session, data: schemas.IncidentCreate) -> models.Incident:
	incident = models.Incident(**data.model_dump())
	db.add(incident)
	db.commit()
	db.refresh(incident)
	return incident


def get_incident(db: Session, incident_id: int) -> Optional[models.Incident]:
	return db.get(models.Incident, incident_id)


def list_incidents(db: Session, skip: int = 0, limit: int = 100) -> List[models.Incident]:
	return db.query(models.Incident).offset(skip).limit(limit).all()


def update_incident(db: Session, incident: models.Incident, data: schemas.IncidentUpdate) -> models.Incident:
	for k, v in data.model_dump(exclude_unset=True).items():
		setattr(incident, k, v)
	db.add(incident)
	db.commit()
	db.refresh(incident)
	return incident


def delete_incident(db: Session, incident: models.Incident) -> None:
	db.delete(incident)
	db.commit()


# Users
def create_user(db: Session, data: schemas.UserCreate) -> models.User:
	user = models.User(**data.model_dump())
	db.add(user)
	db.commit()
	db.refresh(user)
	return user


def get_user(db: Session, username: str) -> Optional[models.User]:
	return db.query(models.User).filter(models.User.username == username).first()


def list_users(db: Session, skip: int = 0, limit: int = 100) -> List[models.User]:
	return db.query(models.User).offset(skip).limit(limit).all()
