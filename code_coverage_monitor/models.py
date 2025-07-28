from pydantic import BaseModel
from datetime import datetime

class CoverageData(BaseModel):
    timestamp: datetime
    lines_covered: int
    total_lines: int

class ProcessedCoverageData(BaseModel):
    timestamp: datetime
    coverage: float
