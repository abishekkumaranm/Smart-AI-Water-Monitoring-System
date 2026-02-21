from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime
from database import Base

class WaterData(Base):
    __tablename__ = "water_data"

    id = Column(Integer, primary_key=True, index=True)
    tds = Column(Float, nullable=False)
    turbidity = Column(Float, nullable=False)
    temperature = Column(Float, nullable=False)
    ph = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)