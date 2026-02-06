import os
from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
load_dotenv(os.path.join(BASE_DIR, ".env"))

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret")

    # AI model and classes(text) file text
    FOOD_MODEL_PATH = os.getenv("FOOD_MODEL_PATH", "trained_model.h5")
    FOOD_CLASSES_PATH = os.getenv("FOOD_CLASSES_PATH", "food_dataset/classes.txt")

    # AI decisions
    FOOD_UNKNOWN_THRESHOLD = float(os.getenv("FOOD_UNKNOWN_THRESHOLD", "0.55"))
    FOOD_MARGIN_THRESHOLD = float(os.getenv("FOOD_MARGIN_THRESHOLD", "0.12"))
    FOOD_PREPROCESS_METHOD = os.getenv("FOOD_PREPROCESS_METHOD", "resize")
    FOOD_MIN_OBJECT_AREA_RATIO = float(os.getenv("FOOD_MIN_OBJECT_AREA_RATIO", "0.08"))


    # Connect to Databasse
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:ca@localhost:5432/recipe_db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Folder to save uploaded images
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")