from models import WaterData
from sqlalchemy import func

def get_analytics(db):
    readings = db.query(WaterData)\
                 .order_by(WaterData.timestamp.desc())\
                 .limit(24)\
                 .all()

    avg_tds = db.query(func.avg(WaterData.tds)).scalar()
    max_tds = db.query(func.max(WaterData.tds)).scalar()
    latest = readings[0] if readings else None

    return {
        "last_24_readings": readings,
        "average_tds": avg_tds,
        "max_tds": max_tds,
        "latest_reading": latest
    }