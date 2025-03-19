from sqlalchemy.orm import Session
from models import CoverageData

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def add_coverage_data(coverage_percentage: float, timestamp: datetime):
    db = next(get_db())
    coverage_entry = CoverageData(coverage_percentage=coverage_percentage, timestamp=timestamp)
    db.add(coverage_entry)
    db.commit()