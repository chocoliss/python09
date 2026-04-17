from pydantic import BaseModel, Field
from typing import Optional

class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1,max_length=10)
    crew_size: int = Filed(ge=1,le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: str = Field(...)
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_lenght=200)