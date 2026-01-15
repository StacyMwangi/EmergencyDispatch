from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from db import Base


class Vehicle(Base):
	__tablename__ = "vehicles"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	name: Mapped[str] = mapped_column(String(100), nullable=False)
	status: Mapped[str] = mapped_column(String(50), default="available", index=True)
	latitude: Mapped[float | None] = mapped_column(Float, nullable=True)
	longitude: Mapped[float | None] = mapped_column(Float, nullable=True)
	updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

	incidents: Mapped[list["Incident"]] = relationship("Incident", back_populates="assigned_vehicle")


class Incident(Base):
	__tablename__ = "incidents"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	type: Mapped[str] = mapped_column(String(50), nullable=False)
	description: Mapped[str | None] = mapped_column(String(500), nullable=True)
	status: Mapped[str] = mapped_column(String(50), default="reported", index=True)
	latitude: Mapped[float] = mapped_column(Float, nullable=False)
	longitude: Mapped[float] = mapped_column(Float, nullable=False)
	reported_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
	assigned_vehicle_id: Mapped[int | None] = mapped_column(ForeignKey("vehicles.id"), nullable=True)
	caller_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
	caller_phone: Mapped[str | None] = mapped_column(String(20), nullable=True)

	assigned_vehicle: Mapped[Vehicle | None] = relationship("Vehicle", back_populates="incidents")


class User(Base):
	__tablename__ = "users"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
	full_name: Mapped[str] = mapped_column(String(100))
	password: Mapped[str] = mapped_column(String(255))
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
