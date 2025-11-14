# app/main.py
from typing import Optional

from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status,Response
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import IntegrityError

from app.database import engine, SessionLocal
from app.models import Base, CustomerDB ,OrderDB
from app.schemas import (CustomerCreate,CustomerRead, CustomerUpdate, OrderCreate, OrderRead, OrderReadWithOwner)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (dev/exam). Prefer Alembic in production.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()

def commit_or_rollback(db:Session,error_msg:str):
    try:
        db
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail=error_msg)
    
# ---- Health ----
@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/customers",response_model=list[CustomerRead])
def list_customers(db:Session=Depends(get_db)):
    stmt= select(CustomerDB).order_by(CustomerDB.id)

    result=db.execute(stmt)
    customers= result.scalars().all()
    return customers

@app.get("/api/customers/{customer_id}",response_model=CustomerRead)
def get_customer(customer_id: int, db:Session = Depends(get_db)):
    customer=db.get(CustomerDB,customer_id)
    if not customer:
        raise HTTPException(status_code= 404, detail = "customer not found")
    return customer

@app.post("/api/customers",response_model=CustomerRead,status_code=status.HTTP_201_CREATED)

def add_customer(payload:CustomerCreate, db:Session= Depends(get_db)):
    customer=CustomerDB(**payload.model_dump())
    db.add(customer)
    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="email already exists")
    return customer

@app.put("/api/customers/{customer_id}", response_model= CustomerRead)
def update_customer(customer_id:str,updated_customer:CustomerCreate,db:Session=Depends(get_db)):
        customer=db.query(CustomerDB).filter(CustomerDB.customer_id==customer_id).first()

        if not customer:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,DETAIL="user not found")
    
        customer.name= updated_customer.name
        customer.email=updated_customer.email
        customer.customer_since=updated_customer.customer_since
        customer.id=updated_customer.customer_id

        try:
            db.commit()
            db.refresh(customer)
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code= 409, detail ="customer already exists")
        return customer
            

            
