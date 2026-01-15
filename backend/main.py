from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import engine
from models import Base
from routers import incidents, vehicles, users

app = FastAPI(title="Emergency Dispatch API", version="1.0.0")

app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
	print("Creating database tables...")
	Base.metadata.create_all(bind=engine)
	print("Database tables created successfully")


@app.get("/health")
def health_check():
	return {"status": "ok", "message": "Backend is running"}


app.include_router(vehicles.router)
app.include_router(incidents.router)
app.include_router(users.router)
