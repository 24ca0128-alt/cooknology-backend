import uuid
from datetime import datetime
from app.extensions import db

def _uuid() -> str:
      return str(uuid.uuid4())

class ChatConversation(db.Model):
      __tablename__ = "chat_conversations"

      id = db.Column(db.String(36), primary_key=True, default=_uuid)
      user_id = db.Column(db.Integer, nullable=False, index=True)
      title = db.Column(db.String(200), nullable=True)
      created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
      updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

class ChatMessage(db.Model):
      __tablename__ = "chat_messages"
      id = db.Column(db.Integer, primary_key=True)
      conversation_id = db.Column(db.String(36), nullable=False, index=True)
      user_id = db.Column(db.Integer, nullable=False, index=True)

      # "user" or "assistant"
      sender = db.Column(db.String(20), nullable=False)

      text = db.Column(db.Text, nullable=True)

      # English comment: store small ai meta for debugging
      ai_label = db.Column(db.String(120), nullable=True)
      ai_confidence = db.Column(db.Float, nullable=True)

      created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)