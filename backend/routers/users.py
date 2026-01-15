from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import get_db
import schemas
import crud

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/register", response_model=schemas.UserOut, status_code=201)
def register_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
	existing_user = crud.get_user(db, payload.username)
	if existing_user:
		raise HTTPException(status_code=400, detail="Username already exists")
	return crud.create_user(db, payload)


@router.get("/{username}", response_model=schemas.UserOut)
def get_user(username: str, db: Session = Depends(get_db)):
	user = crud.get_user(db, username)
	if not user:
		raise HTTPException(status_code=404, detail="User not found")
	return user
