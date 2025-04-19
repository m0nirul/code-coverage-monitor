from sqlalchemy import Column, Integer, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class CoverageData(Base):
    __tablename__ = 'coverage_data'

    id = Column(Integer, primary_key=True)
    coverage_percentage = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
