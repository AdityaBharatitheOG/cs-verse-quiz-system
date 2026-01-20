from datetime import datetime
from extensions import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False) # In production, use hashed passwords!
    is_admin = db.Column(db.Boolean, default=False)
    
    # Relationships
    progress = db.relationship('Progress', backref='user', lazy=True)
    recently_accessed = db.relationship('RecentlyAccessed', backref='user', lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "is_admin": self.is_admin
        }

class Progress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    topic_name = db.Column(db.String(100), nullable=False)
    is_completed = db.Column(db.Boolean, default=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "topic_name": self.topic_name,
            "is_completed": self.is_completed,
            "updated_at": self.updated_at.isoformat()
        }

class RecentlyAccessed(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    topic_name = db.Column(db.String(100), nullable=False)
    accessed_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "topic_name": self.topic_name,
            "accessed_at": self.accessed_at.isoformat()
        }
