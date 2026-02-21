from pydantic import BaseModel, Field

class WaterInput(BaseModel):
    tds: float = Field(..., gt=0)
    turbidity: float = Field(..., ge=0)
    temperature: float
    ph: float