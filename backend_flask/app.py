from flask import Flask, jsonify
from flask_cors import CORS
from extensions import db
import os

from routes.auth import auth_bp
from routes.main import main_bp

app = Flask(__name__)
# Enable CORS for all routes
CORS(app)

# Database Setup
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'cs_verse.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(main_bp, url_prefix='/api/main')

@app.route('/')
def health_check():
    """Health check endpoint to verify backend is running."""
    return jsonify({"status": "healthy", "message": "CS Verse Flask Backend is running!"})

if __name__ == '__main__':
    # Initialize DB (create tables if not exist)
    with app.app_context():
        # Import models so they are registered with SQLAlchemy
        from models import User, Progress, RecentlyAccessed
        db.create_all()
    
    # Run server
    app.run(debug=True, port=5000)
