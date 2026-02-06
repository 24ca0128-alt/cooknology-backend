from datetime import datetime
from app.extensions import db

class Upload(db.Model):
    __tablename__ = 'uploads'

    id = db.Column(db.Integer, primary_key = True)
    filename = db.Column(db.String(256), nullable = False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable = False)
    upload_time = db.Column(db.DateTime, default = datetime.utcnow)
    user_email = db.Column(db.String(100), nullable = True)

    user = db.relationship("User", back_populates = "uploads")
    detections = db.relationship("Detection", back_populates = "upload", cascade = "all, delete-orphan")
    recipes = db.relationship("Recipe", back_populates = "upload", cascade = "all, delete-orphan")