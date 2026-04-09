from sqlalchemy import Column, Integer, String, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True)
    url = Column(String)
    result = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)