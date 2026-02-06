from datetime import datetime
from app.extensions import db

class Detection(db.Model):
    __tablename__ = "detections"

    id = db.Column(db.Integer, primary_key = True)
    upload_id = db.Column(db.Integer, db.ForeignKey("uploads.id"), nullable = False)

    label = db.Column(db.String(100), nullable = False)
    confidence = db.Column(db.Float, nullable = False)

    x1 = db.Column(db.Integer, nullable = True)
    y1 = db.Column(db.Integer, nullable = True)
    x2 = db.Column(db.Integer, nullable = True)
    y2 = db.Column(db.Integer, nullable = True)

    created_at = db.Column(db.DateTime, default = datetime.utcnow)  
    upload = db.relationship("Upload", back_populates = "detections")