from datetime import datetime
import json
from app.extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(60), unique = True, nullable = False)
    email = db.Column(db.String(120), unique = True, nullable = False)
    password_hash = db.Column(db.String(200), nullable = False)
    allergens = db.Column(db.Text, nullable = False, default = "[]")
    created_at = db.Column(db.DateTime, default = datetime.utcnow)

    uploads = db.relationship("Upload", back_populates = "user", cascade = "all, delete-orphan")
    recipes = db.relationship("Recipe", back_populates = "user", cascade = "all, delete-orphan")
    favorites = db.relationship("FavoriteRecipe", back_populates = "user", cascade = "all, delete-orphan")
    histories = db.relationship("History", back_populates = "user", cascade = "all, delete-orphan")
    

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def get_allergens(self):
        try:
            return json.loads(self.allergens or "[]")
        except Exception:
            return []

    def set_allergens(self, items):
        try:
            self.allergens = json.dumps(items or [])
        except Exception:
            self.allergens = "[]"
