from datetime import datetime, timedelta

def delete_old_records(db):
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    db.query(__import__("models").WaterData)\
      .filter(__import__("models").WaterData.timestamp < seven_days_ago)\
      .delete()
    db.commit()