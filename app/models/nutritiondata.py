from datetime import datetime
from app.extensions import db

class NutritionData(db.Model):
    __tablename__ = "nutrition_data"

    id = db.Column(db.Integer, primary_key=True)

    # "chicken", "onion" (lookup key)
    name = db.Column(db.String(120), nullable=False, unique=True, index=True)

    # Nutrition Base(per 100g)
    kcal_per_100g = db.Column(db.Float, nullable=False, default=0.0)

    # Unit Conversions (optional)
    density_g_per_ml = db.Column(db.Float, nullable=True)
    grams_per_piece = db.Column(db.Float, nullable=True)
    grams_per_tsp = db.Column(db.Float, nullable=True)
    grams_per_tbsp = db.Column(db.Float, nullable=True)
    grams_per_cup = db.Column(db.Float, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<NutritionData {self.name}>"
