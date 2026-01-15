from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class VehicleBase(BaseModel):
	name: str
	status: str = "available"
	latitude: Optional[float] = None
	longitude: Optional[float] = None


class VehicleCreate(VehicleBase):
	pass


class VehicleUpdate(BaseModel):
	name: Optional[str] = None
	status: Optional[str] = None
	latitude: Optional[float] = None
	longitude: Optional[float] = None


class VehicleOut(VehicleBase):
	id: int
	updated_at: datetime

	class Config:
		from_attributes = True


class IncidentBase(BaseModel):
	type: str = Field(..., description="Type of incident, e.g., fire, medical, police")
	description: Optional[str] = None
	status: str = "reported"
	latitude: float
	longitude: float
	assigned_vehicle_id: Optional[int] = None
	caller_name: Optional[str] = None
	caller_phone: Optional[str] = None


class IncidentCreate(IncidentBase):
	pass


class IncidentUpdate(BaseModel):
	type: Optional[str] = None
	description: Optional[str] = None
	status: Optional[str] = None
	latitude: Optional[float] = None
	longitude: Optional[float] = None
	assigned_vehicle_id: Optional[int] = None
	caller_name: Optional[str] = None
	caller_phone: Optional[str] = None


class IncidentOut(IncidentBase):
	id: int
	reported_at: datetime

	class Config:
		from_attributes = True


class UserBase(BaseModel):
	username: str
	full_name: str


class UserCreate(UserBase):
	password: str


class UserOut(UserBase):
	id: int

	class Config:
		from_attributes = True
