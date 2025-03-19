from sqlalchemy import Column, Integer, Float, DateTime, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class CoverageData(Base):
    __tablename__ = 'coverage_data'
    id = Column(Integer, primary_key=True)
    coverage_percentage = Column(Float, nullable=False)
    timestamp = Column(DateTime, nullable=False)

# Database setup
DATABASE_URL = 'sqlite:///./coverage.db'
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)