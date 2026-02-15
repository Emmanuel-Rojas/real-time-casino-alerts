from pydantic import BaseModel
from datetime import datetime

class MachineEvent(BaseModel):
    machine_id: int
    zone: str
    event: str
    timestamp: datetime