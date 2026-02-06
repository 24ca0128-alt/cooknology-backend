from datetime import datetime
from app.extensions import db
from app.models.favorite import FavoriteRecipe
from app.constants import EASY_MAX_MINUTES

class Recipe(db.Model):
    __tablename__ = "recipes"

    id = db.Column(db.Integer, primary_key = True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable = False)
    upload_id = db.Column(db.Integer, db.ForeignKey("uploads.id"), nullable = True)
    is_public = db.Column(db.Boolean, default = False)
    title = db.Column(db.String(255), nullable = False)
    description = db.Column(db.Text, nullable = True)

    instructions = db.Column(db.Text, nullable = False)

    servings = db.Column(db.Integer, default = 1)
    cook_time_minutes = db.Column(db.Integer, nullable = True)
    total_calories = db.Column(db.Integer, nullable = True)

    taste_profile = db.Column(db.String(50), nullable = True)

    is_child_friendly = db.Column(db.Boolean, default = False)
    cuisine_type = db.Column(db.String(100), nullable = True)

    created_at = db.Column(db.DateTime, default = datetime.utcnow)

    user = db.relationship("User", back_populates = "recipes")
    upload = db.relationship("Upload", back_populates = "recipes")
    ingredients = db.relationship("Ingredient", back_populates = "recipe", cascade = "all, delete-orphan")
    favorites = db.relationship("FavoriteRecipe", back_populates = "recipe", cascade = "all, delete-orphan")
    histories = db.relationship("History", back_populates = "recipe", cascade = "all, delete-orphan")

    @property
    def favourite_count(self):
        return len(self.favorites)

    @property
    def is_easy(self):
        if self.cook_time_minutes is None:
            return False
        return self.cook_time_minutes <= EASY_MAX_MINUTES
