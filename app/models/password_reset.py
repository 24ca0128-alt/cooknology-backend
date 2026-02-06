from app.extensions import db
from datetime import datetime, timedelta
import uuid

class PasswordResetToken(db.Model):
      __tablename__ = "password_reset_tokens"

      id = db.Column(db.Integer, primary_key = True)
      token = db.Column(db.String(128), unique = True, nullable = False)
      user_id = db.Column(db.Integer, nullable = False)
      expires_at = db.Column(db.DateTime, nullable = False)
      used = db.Column(db.Boolean, default = False)

      @staticmethod
      def create(user_id, minutes = 10):
            return PasswordResetToken(
                  token = str(uuid.uuid4()),
                  user_id = user_id,
                  expires_at = datetime.utcnow() + timedelta(minutes=minutes)
            )
