from datetime import datetime
from app.extensions import db

class History(db.Model):
    __tablename__ = "histories"

    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable = False)
    recipe_id = db.Column(db.Integer, db.ForeignKey("recipes.id"), nullable = False)

    cooked_at = db.Column(db.DateTime, default = datetime.utcnow)
    rating = db.Column(db.Integer, nullable = True)
    note = db.Column(db.Text, nullable = True)

    user = db.relationship("User", back_populates = "histories")
    recipe = db.relationship("Recipe", back_populates = "histories")