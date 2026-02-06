from datetime import datetime
from app.extensions import db

class FavoriteRecipe(db.Model):
    __tablename__ = "favorite_recipes"

    __table_args__ = (
        db.UniqueConstraint("user_id", "recipe_id", name="uq_fav_user_recipe"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    recipe_id = db.Column(db.Integer, db.ForeignKey("recipes.id"), nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="favorites")
    recipe = db.relationship("Recipe", back_populates="favorites")
