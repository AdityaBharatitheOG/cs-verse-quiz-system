from flask import Blueprint, jsonify, request
from extensions import db
from models import User, RecentlyAccessed, Progress
from datetime import datetime

main_bp = Blueprint('main', __name__)

# Hardcoded list of topics as per requirements
TOPICS = [
    {"id": 1, "name": "Computer Fundamentals", "slug": "computer-fundamentals"},
    {"id": 2, "name": "Computational Thinking", "slug": "computational-thinking"},
    {"id": 3, "name": "Basic Programming and Algorithms", "slug": "basic-programming-algorithms"},
    {"id": 4, "name": "Web and Digital Technologies", "slug": "web-digital-technologies"},
    {"id": 5, "name": "Digital Citizenship and Cyber Security", "slug": "digital-citizenship-cyber-security"},
    {"id": 6, "name": "Productivity Tools", "slug": "productivity-tools"},
    {"id": 7, "name": "Data Representation and Number System", "slug": "data-representation-number-system"},
    {"id": 8, "name": "Networking and Internet Basics", "slug": "networking-internet-basics"},
    {"id": 9, "name": "Software and Operating Systems", "slug": "software-operating-systems"},
    {"id": 10, "name": "Emerging Tools", "slug": "emerging-tools"},
]

@main_bp.route('/topics', methods=['GET'])
def get_topics():
    return jsonify({"topics": TOPICS}), 200

@main_bp.route('/recent/<int:user_id>', methods=['GET'])
def get_recently_accessed(user_id):
    # Fetch top 5 recently accessed topics
    recents = RecentlyAccessed.query.filter_by(user_id=user_id).order_by(RecentlyAccessed.accessed_at.desc()).limit(5).all()
    return jsonify({"recent": [r.to_dict() for r in recents]}), 200

@main_bp.route('/recent', methods=['POST'])
def update_recently_accessed():
    data = request.get_json()
    user_id = data.get('user_id')
    topic_name = data.get('topic_name')
    
    if not user_id or not topic_name:
        return jsonify({"error": "Missing user_id or topic_name"}), 400

    # check if already exists to update timestamp or add new
    existing = RecentlyAccessed.query.filter_by(user_id=user_id, topic_name=topic_name).first()
    if existing:
        existing.accessed_at = datetime.utcnow()
    else:
        new_entry = RecentlyAccessed(user_id=user_id, topic_name=topic_name)
        db.session.add(new_entry)
    
    db.session.commit()
    return jsonify({"message": "Recently accessed updated"}), 200

@main_bp.route('/progress/<int:user_id>', methods=['GET'])
def get_progress(user_id):
    progress_records = Progress.query.filter_by(user_id=user_id).all()
    return jsonify({"progress": [p.to_dict() for p in progress_records]}), 200

@main_bp.route('/progress', methods=['POST'])
def update_progress():
    data = request.get_json()
    user_id = data.get('user_id')
    topic_name = data.get('topic_name')
    is_completed = data.get('is_completed', True)
    
    if not user_id or not topic_name:
        return jsonify({"error": "Missing user_id or topic_name"}), 400

    entry = Progress.query.filter_by(user_id=user_id, topic_name=topic_name).first()
    if entry:
        entry.is_completed = is_completed
        entry.updated_at = datetime.utcnow()
    else:
        new_entry = Progress(user_id=user_id, topic_name=topic_name, is_completed=is_completed)
        db.session.add(new_entry)
        
    db.session.commit()
    return jsonify({"message": "Progress updated"}), 200
