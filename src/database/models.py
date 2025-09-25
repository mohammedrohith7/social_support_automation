# src/database/models.py
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email_address = Column(String)
    phone_number = Column(String, nullable=True)
    address = Column(String)
    total_monthly_income = Column(Float)