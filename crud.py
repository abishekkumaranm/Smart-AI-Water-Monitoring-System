from models import WaterData

def create_reading(db, data):
    record = WaterData(**data.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_last_readings(db, limit=10):
    return db.query(WaterData)\
             .order_by(WaterData.timestamp.desc())\
             .limit(limit)\
             .all()