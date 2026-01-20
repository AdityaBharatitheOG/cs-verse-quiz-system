from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
import random

app = Flask(__name__)
CORS(app)

# Database configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'quiz_system.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

db = SQLAlchemy(app)

# Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    quiz_attempts = db.relationship('QuizAttempt', backref='user', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'created_at': self.created_at.isoformat()
        }

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    topic = db.Column(db.String(100), nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(200), nullable=False)
    option_b = db.Column(db.String(200), nullable=False)
    option_c = db.Column(db.String(200), nullable=False)
    option_d = db.Column(db.String(200), nullable=False)
    correct_answer = db.Column(db.String(1), nullable=False)  # 'a', 'b', 'c', or 'd'
    
    def to_dict(self):
        return {
            'id': self.id,
            'topic': self.topic,
            'question_text': self.question_text,
            'option_a': self.option_a,
            'option_b': self.option_b,
            'option_c': self.option_c,
            'option_d': self.option_d
        }

class QuizAttempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    total_questions = db.Column(db.Integer, nullable=False)
    percentage = db.Column(db.Float, nullable=False)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'score': self.score,
            'total_questions': self.total_questions,
            'percentage': self.percentage,
            'completed_at': self.completed_at.isoformat()
        }
class TopicView(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    topic_slug = db.Column(db.String(100), nullable=False)
    topic_title = db.Column(db.String(100), nullable=False)
    viewed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'topic_slug': self.topic_slug,
            'topic_title': self.topic_title,
            'viewed_at': self.viewed_at.isoformat()
        }

class UserQuestionHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    selected_answer = db.Column(db.String(1), nullable=False)
    is_correct = db.Column(db.Boolean, nullable=False)
    answered_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    question = db.relationship('Question', backref='user_answers')
    
    def to_dict(self):
        return {
            'id': self.id,
            'question_id': self.question_id,
            'selected_answer': self.selected_answer,
            'is_correct': self.is_correct,
            'answered_at': self.answered_at.isoformat(),
            'question': self.question.to_dict() if self.question else None
        }

# Initialize database and load questions
def init_db():
    db.create_all()
    
    # Check if questions already exist
    if Question.query.count() == 0:
        load_questions()

def load_questions():
    questions_data = [
        # Topic 1: Computer Fundamentals (20 questions)
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which is the brain of the computer?',
            'option_a': 'RAM',
            'option_b': 'CPU',
            'option_c': 'Hard Disk',
            'option_d': 'Keyboard',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which of these is an input device?',
            'option_a': 'Monitor',
            'option_b': 'Keyboard',
            'option_c': 'Printer',
            'option_d': 'Speaker',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What does RAM stand for?',
            'option_a': 'Random Access Memory',
            'option_b': 'Read Access Memory',
            'option_c': 'Rapid Access Memory',
            'option_d': 'Real Access Memory',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which is a storage device?',
            'option_a': 'Monitor',
            'option_b': 'Hard Drive',
            'option_c': 'Keyboard',
            'option_d': 'Mouse',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What is the full form of CPU?',
            'option_a': 'Central Processing Unit',
            'option_b': 'Computer Processing Unit',
            'option_c': 'Central Program Unit',
            'option_d': 'Computer Program Unit',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which device is used to display output?',
            'option_a': 'Keyboard',
            'option_b': 'Mouse',
            'option_c': 'Monitor',
            'option_d': 'Scanner',
            'correct_answer': 'c'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What is the smallest unit of data in a computer?',
            'option_a': 'Byte',
            'option_b': 'Bit',
            'option_c': 'Kilobyte',
            'option_d': 'Megabyte',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which component stores data permanently?',
            'option_a': 'RAM',
            'option_b': 'Cache',
            'option_c': 'Hard Disk',
            'option_d': 'Register',
            'correct_answer': 'c'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What does GPU stand for?',
            'option_a': 'Graphics Processing Unit',
            'option_b': 'General Processing Unit',
            'option_c': 'Game Processing Unit',
            'option_d': 'Global Processing Unit',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which is an output device?',
            'option_a': 'Microphone',
            'option_b': 'Camera',
            'option_c': 'Printer',
            'option_d': 'Scanner',
            'correct_answer': 'c'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What is the main circuit board of a computer called?',
            'option_a': 'Motherboard',
            'option_b': 'Fatherboard',
            'option_c': 'Mainboard',
            'option_d': 'Systemboard',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which memory is volatile?',
            'option_a': 'ROM',
            'option_b': 'Hard Disk',
            'option_c': 'RAM',
            'option_d': 'Flash Drive',
            'correct_answer': 'c'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What does SSD stand for?',
            'option_a': 'Solid State Drive',
            'option_b': 'Super Speed Drive',
            'option_c': 'System State Drive',
            'option_d': 'Secure State Drive',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which port is commonly used for connecting external devices?',
            'option_a': 'USB',
            'option_b': 'VGA',
            'option_c': 'HDMI',
            'option_d': 'Ethernet',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What is the function of ALU in CPU?',
            'option_a': 'Store data',
            'option_b': 'Perform arithmetic and logical operations',
            'option_c': 'Control input/output',
            'option_d': 'Manage memory',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which is faster: SSD or HDD?',
            'option_a': 'HDD',
            'option_b': 'SSD',
            'option_c': 'Both are same',
            'option_d': 'Depends on brand',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What does BIOS stand for?',
            'option_a': 'Basic Input Output System',
            'option_b': 'Binary Input Output System',
            'option_c': 'Basic Internal Operating System',
            'option_d': 'Binary Internal Operating System',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which component controls the overall operation of computer?',
            'option_a': 'RAM',
            'option_b': 'Hard Disk',
            'option_c': 'CPU',
            'option_d': 'Monitor',
            'correct_answer': 'c'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'What is cache memory?',
            'option_a': 'Permanent storage',
            'option_b': 'High-speed temporary storage',
            'option_c': 'Input device',
            'option_d': 'Output device',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computer Fundamentals',
            'question_text': 'Which technology is used in touchscreens?',
            'option_a': 'Capacitive',
            'option_b': 'Magnetic',
            'option_c': 'Optical',
            'option_d': 'Mechanical',
            'correct_answer': 'a'
        },
        # Topic 2: Computational Thinking (20 questions)
        {
            'topic': 'Computational Thinking',
            'question_text': 'What is decomposition in computational thinking?',
            'option_a': 'Breaking problems into smaller parts',
            'option_b': 'Solving the problem directly',
            'option_c': 'Writing code randomly',
            'option_d': 'Ignoring unnecessary steps',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computational Thinking',
            'question_text': 'Which of these is an example of pattern recognition?',
            'option_a': 'Noticing similarities in code blocks',
            'option_b': 'Testing code',
            'option_c': 'Debugging errors',
            'option_d': 'Writing new code',
            'correct_answer': 'a'
        },
        {
            'topic': 'Computational Thinking',
            'question_text': 'What is abstraction in computational thinking?',
            'option_a': 'Making things more complex',
            'option_b': 'Hiding unnecessary details',
            'option_c': 'Adding more features',
            'option_d': 'Writing longer code',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computational Thinking',
            'question_text': 'Which is the first step in problem solving?',
            'option_a': 'Writing code',
            'option_b': 'Understanding the problem',
            'option_c': 'Testing solution',
            'option_d': 'Debugging',
            'correct_answer': 'b'
        },
        {
            'topic': 'Computational Thinking',
            'question_text': 'What is an algorithm?',
            'option_a': 'A programming language',
            'option_b': 'A step-by-step solution',
            'option_c': 'A computer program',
            'option_d': 'A software application',
            'correct_answer': 'b'
        }
    ]
    
    for q_data in questions_data:
        question = Question(**q_data)
        db.session.add(question)
    
    db.session.commit()
    print("Questions loaded successfully!")

# Routes
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Validation
    if not data.get('name') or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'All fields are required'}), 400
    
    if data.get('password') != data.get('confirmPassword'):
        return jsonify({'error': 'Passwords do not match'}), 400
    
    # Check if user already exists
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 400
    
    # Create new user
    user = User(
        name=data['name'],
        email=data['email'],
        password_hash=generate_password_hash(data['password'])
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'Registration successful', 'user': user.to_dict()}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password are required'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not check_password_hash(user.password_hash, data['password']):
        return jsonify({'error': 'Invalid email or password'}), 401
    
    return jsonify({'message': 'Login successful', 'user': user.to_dict()}), 200

@app.route('/api/profile/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    user = User.query.get_or_404(user_id)
    attempts = QuizAttempt.query.filter_by(user_id=user_id).order_by(QuizAttempt.completed_at.desc()).all()
    
    total_quizzes = len(attempts)
    total_score = sum(attempt.score for attempt in attempts)
    avg_percentage = sum(attempt.percentage for attempt in attempts) / total_quizzes if total_quizzes > 0 else 0
    
    return jsonify({
        'user': user.to_dict(),
        'stats': {
            'total_quizzes': total_quizzes,
            'total_score': total_score,
            'average_percentage': round(avg_percentage, 2)
        },
        'quiz_history': [attempt.to_dict() for attempt in attempts]
    }), 200

@app.route('/api/quiz/start', methods=['GET'])
def start_quiz():
    user_id = request.args.get('user_id')
    
    # Get all questions
    all_questions = Question.query.all()
    
    # If user_id is provided, get previously answered questions
    previously_answered = []
    if user_id:
        answered_question_ids = db.session.query(UserQuestionHistory.question_id)\
            .filter_by(user_id=user_id)\
            .distinct().all()
        previously_answered = [q_id[0] for q_id in answered_question_ids]
    
    # Randomize questions
    random.shuffle(all_questions)
    
    return jsonify({
        'questions': [q.to_dict() for q in all_questions],
        'total_questions': len(all_questions),
        'previously_answered': previously_answered
    }), 200

@app.route('/api/quiz/submit', methods=['POST'])
def submit_quiz():
    data = request.get_json()
    user_id = data.get('user_id')
    answers = data.get('answers')  # {question_id: selected_answer}
    
    if not user_id or not answers:
        return jsonify({'error': 'User ID and answers are required'}), 400
    
    # Calculate score
    correct_count = 0
    total_questions = len(answers)
    results = {}
    
    for question_id, selected_answer in answers.items():
        question = Question.query.get(int(question_id))
        if question:
            is_correct = question.correct_answer == selected_answer
            if is_correct:
                correct_count += 1
            
            # Save individual question history
            question_history = UserQuestionHistory(
                user_id=user_id,
                question_id=int(question_id),
                selected_answer=selected_answer,
                is_correct=is_correct
            )
            db.session.add(question_history)
            
            results[question_id] = {
                'question': question.question_text,
                'selected': selected_answer,
                'correct': question.correct_answer,
                'is_correct': is_correct,
                'topic': question.topic
            }
    
    percentage = (correct_count / total_questions) * 100 if total_questions > 0 else 0
    
    # Save quiz attempt
    attempt = QuizAttempt(
        user_id=user_id,
        score=correct_count,
        total_questions=total_questions,
        percentage=percentage
    )
    
    db.session.add(attempt)
    db.session.commit()
    
    return jsonify({
        'score': correct_count,
        'total_questions': total_questions,
        'percentage': round(percentage, 2),
        'results': results
    }), 200

@app.route('/api/quiz/topic/<topic_name>', methods=['GET'])
def get_questions_by_topic(topic_name):
    user_id = request.args.get('user_id')
    
    # Decode URL-encoded topic name
    topic_name = topic_name.replace('%20', ' ')
    
    # Get questions for specific topic
    questions = Question.query.filter_by(topic=topic_name).all()
    
    # If user_id is provided, get previously answered questions for this topic
    previously_answered = []
    if user_id:
        answered_question_ids = db.session.query(UserQuestionHistory.question_id)\
            .join(Question)\
            .filter(UserQuestionHistory.user_id == user_id)\
            .filter(Question.topic == topic_name)\
            .distinct().all()
        previously_answered = [q_id[0] for q_id in answered_question_ids]
    
    # Randomize questions
    random.shuffle(questions)
    
    return jsonify({
        'questions': [q.to_dict() for q in questions],
        'total_questions': len(questions),
        'topic': topic_name,
        'previously_answered': previously_answered
    }), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Load questions if they don't exist
        if Question.query.count() == 0:
            load_questions()
    app.run(debug=True, port=5002)