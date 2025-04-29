from dataclasses import dataclass
from datetime import datetime

@dataclass
class CoverageData:
    timestamp: datetime
    coverage: float
