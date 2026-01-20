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

def load_questions():
    questions_data = [
        # Topic 1: Computer Fundamentals (10 questions)
        {'topic': 'Computer Fundamentals', 'question_text': 'Which is the brain of the computer?', 'option_a': 'RAM', 'option_b': 'CPU', 'option_c': 'Hard Disk', 'option_d': 'Keyboard', 'correct_answer': 'b'},
        {'topic': 'Computer Fundamentals', 'question_text': 'Which of these is an input device?', 'option_a': 'Monitor', 'option_b': 'Keyboard', 'option_c': 'Printer', 'option_d': 'Speaker', 'correct_answer': 'b'},
        {'topic': 'Computer Fundamentals', 'question_text': 'What does RAM stand for?', 'option_a': 'Random Access Memory', 'option_b': 'Read Access Memory', 'option_c': 'Rapid Access Memory', 'option_d': 'Real Access Memory', 'correct_answer': 'a'},
        {'topic': 'Computer Fundamentals', 'question_text': 'Which is a storage device?', 'option_a': 'Monitor', 'option_b': 'Hard Drive', 'option_c': 'Keyboard', 'option_d': 'Mouse', 'correct_answer': 'b'},
        {'topic': 'Computer Fundamentals', 'question_text': 'What is the full form of CPU?', 'option_a': 'Central Processing Unit', 'option_b': 'Computer Processing Unit', 'option_c': 'Central Program Unit', 'option_d': 'Computer Program Unit', 'correct_answer': 'a'},
        {'topic': 'Computer Fundamentals', 'question_text': 'Which device is used to display output?', 'option_a': 'Keyboard', 'option_b': 'Mouse', 'option_c': 'Monitor', 'option_d': 'Scanner', 'correct_answer': 'c'},
        {'topic': 'Computer Fundamentals', 'question_text': 'What is the smallest unit of data in a computer?', 'option_a': 'Byte', 'option_b': 'Bit', 'option_c': 'Kilobyte', 'option_d': 'Megabyte', 'correct_answer': 'b'},
        {'topic': 'Computer Fundamentals', 'question_text': 'Which component stores data permanently?', 'option_a': 'RAM', 'option_b': 'Cache', 'option_c': 'Hard Disk', 'option_d': 'Register', 'correct_answer': 'c'},
        {'topic': 'Computer Fundamentals', 'question_text': 'What does GPU stand for?', 'option_a': 'Graphics Processing Unit', 'option_b': 'General Processing Unit', 'option_c': 'Game Processing Unit', 'option_d': 'Global Processing Unit', 'correct_answer': 'a'},
        {'topic': 'Computer Fundamentals', 'question_text': 'Which is an output device?', 'option_a': 'Microphone', 'option_b': 'Camera', 'option_c': 'Printer', 'option_d': 'Scanner', 'correct_answer': 'c'},
        
        # Topic 2: Computational Thinking (10 questions)
        {'topic': 'Computational Thinking', 'question_text': 'What is decomposition in computational thinking?', 'option_a': 'Breaking problems into smaller parts', 'option_b': 'Solving the problem directly', 'option_c': 'Writing code randomly', 'option_d': 'Ignoring unnecessary steps', 'correct_answer': 'a'},
        {'topic': 'Computational Thinking', 'question_text': 'Which of these is an example of pattern recognition?', 'option_a': 'Noticing similarities in code blocks', 'option_b': 'Testing code', 'option_c': 'Debugging errors', 'option_d': 'Writing new code', 'correct_answer': 'a'},
        {'topic': 'Computational Thinking', 'question_text': 'What is abstraction in computational thinking?', 'option_a': 'Making things more complex', 'option_b': 'Hiding unnecessary details', 'option_c': 'Adding more features', 'option_d': 'Writing longer code', 'correct_answer': 'b'},
        {'topic': 'Computational Thinking', 'question_text': 'Which is the first step in problem solving?', 'option_a': 'Writing code', 'option_b': 'Understanding the problem', 'option_c': 'Testing solution', 'option_d': 'Debugging', 'correct_answer': 'b'},
        {'topic': 'Computational Thinking', 'question_text': 'What is an algorithm?', 'option_a': 'A programming language', 'option_b': 'A step-by-step solution', 'option_c': 'A computer program', 'option_d': 'A software application', 'correct_answer': 'b'},
        {'topic': 'Computational Thinking', 'question_text': 'Which thinking skill helps identify recurring elements?', 'option_a': 'Decomposition', 'option_b': 'Pattern Recognition', 'option_c': 'Abstraction', 'option_d': 'Algorithm Design', 'correct_answer': 'b'},
        {'topic': 'Computational Thinking', 'question_text': 'What is the purpose of flowcharts?', 'option_a': 'To write code', 'option_b': 'To visualize algorithms', 'option_c': 'To test programs', 'option_d': 'To debug errors', 'correct_answer': 'b'},
        {'topic': 'Computational Thinking', 'question_text': 'Which symbol represents decision in flowchart?', 'option_a': 'Rectangle', 'option_b': 'Circle', 'option_c': 'Diamond', 'option_d': 'Triangle', 'correct_answer': 'c'},
        {'topic': 'Computational Thinking', 'question_text': 'What is pseudocode?', 'option_a': 'Real programming code', 'option_b': 'Fake code', 'option_c': 'Algorithm in plain language', 'option_d': 'Error in code', 'correct_answer': 'c'},
        {'topic': 'Computational Thinking', 'question_text': 'What is debugging?', 'option_a': 'Writing new code', 'option_b': 'Finding and fixing errors', 'option_c': 'Adding features', 'option_d': 'Deleting code', 'correct_answer': 'b'},
        
        # Topic 3: Basic Programming & Algorithms (10 questions)
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'Which of these is a high-level programming language?', 'option_a': 'Assembly', 'option_b': 'Python', 'option_c': 'Machine Language', 'option_d': 'Binary', 'correct_answer': 'b'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'What is the first step in designing an algorithm?', 'option_a': 'Coding', 'option_b': 'Understanding the problem', 'option_c': 'Testing', 'option_d': 'Compiling', 'correct_answer': 'b'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'What is a variable in programming?', 'option_a': 'A constant value', 'option_b': 'A storage location with a name', 'option_c': 'A function', 'option_d': 'An error', 'correct_answer': 'b'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'Which loop executes at least once?', 'option_a': 'for loop', 'option_b': 'while loop', 'option_c': 'do-while loop', 'option_d': 'if loop', 'correct_answer': 'c'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'What is a function in programming?', 'option_a': 'A variable', 'option_b': 'A reusable block of code', 'option_c': 'An error', 'option_d': 'A comment', 'correct_answer': 'b'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'Which data type stores whole numbers?', 'option_a': 'float', 'option_b': 'string', 'option_c': 'integer', 'option_d': 'boolean', 'correct_answer': 'c'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'What is an array?', 'option_a': 'A single variable', 'option_b': 'A collection of similar data types', 'option_c': 'A function', 'option_d': 'A loop', 'correct_answer': 'b'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'Which operator is used for assignment?', 'option_a': '==', 'option_b': '=', 'option_c': '!=', 'option_d': '>=', 'correct_answer': 'b'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'What is the purpose of comments in code?', 'option_a': 'Execute instructions', 'option_b': 'Store data', 'option_c': 'Explain code functionality', 'option_d': 'Create variables', 'correct_answer': 'c'},
        {'topic': 'Basic Programming & Algorithms', 'question_text': 'Which is a conditional statement?', 'option_a': 'for', 'option_b': 'while', 'option_c': 'if', 'option_d': 'function', 'correct_answer': 'c'},
        
        # Topic 4: Web & Digital Technologies (10 questions)
        {'topic': 'Web & Digital Technologies', 'question_text': 'Which tag is used to create a hyperlink in HTML?', 'option_a': '<link>', 'option_b': '<a>', 'option_c': '<href>', 'option_d': '<url>', 'correct_answer': 'b'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'CSS is used for:', 'option_a': 'Structuring content', 'option_b': 'Styling web pages', 'option_c': 'Database management', 'option_d': 'Programming logic', 'correct_answer': 'b'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'What does HTML stand for?', 'option_a': 'HyperText Markup Language', 'option_b': 'High Tech Modern Language', 'option_c': 'Home Tool Markup Language', 'option_d': 'Hyperlink and Text Markup Language', 'correct_answer': 'a'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'Which HTML tag is used for the largest heading?', 'option_a': '<h6>', 'option_b': '<h1>', 'option_c': '<header>', 'option_d': '<title>', 'correct_answer': 'b'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'JavaScript is primarily used for:', 'option_a': 'Styling web pages', 'option_b': 'Structuring content', 'option_c': 'Adding interactivity', 'option_d': 'Database management', 'correct_answer': 'c'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'Which tag is used to insert an image?', 'option_a': '<image>', 'option_b': '<img>', 'option_c': '<picture>', 'option_d': '<photo>', 'correct_answer': 'b'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'What is the correct CSS syntax?', 'option_a': 'body {color: blue;}', 'option_b': '{body: color=blue;}', 'option_c': 'body: color=blue;', 'option_d': '{body; color: blue;}', 'correct_answer': 'a'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'Which HTML tag creates a line break?', 'option_a': '<break>', 'option_b': '<br>', 'option_c': '<lb>', 'option_d': '<newline>', 'correct_answer': 'b'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'What does CSS stand for?', 'option_a': 'Cascading Style Sheets', 'option_b': 'Computer Style Sheets', 'option_c': 'Creative Style Sheets', 'option_d': 'Colorful Style Sheets', 'correct_answer': 'a'},
        {'topic': 'Web & Digital Technologies', 'question_text': 'Which attribute specifies the URL of a link?', 'option_a': 'src', 'option_b': 'href', 'option_c': 'link', 'option_d': 'url', 'correct_answer': 'b'},
        
        # Topic 5: Digital Citizenship & Cyber Security (10 questions)
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'Which of the following is an example of a strong password?', 'option_a': 'password123', 'option_b': 'Nancy@2026', 'option_c': '123456', 'option_d': 'abcdef', 'correct_answer': 'b'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'Firewall is used for:', 'option_a': 'Protecting data', 'option_b': 'Storing files', 'option_c': 'Running programs', 'option_d': 'Printing documents', 'correct_answer': 'a'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'What is phishing?', 'option_a': 'A type of fishing', 'option_b': 'Fraudulent attempt to obtain sensitive information', 'option_c': 'A programming technique', 'option_d': 'A web browser', 'correct_answer': 'b'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'What does two-factor authentication provide?', 'option_a': 'Faster login', 'option_b': 'Extra security layer', 'option_c': 'Better graphics', 'option_d': 'More storage', 'correct_answer': 'b'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'What is malware?', 'option_a': 'Good software', 'option_b': 'Malicious software', 'option_c': 'Hardware component', 'option_d': 'Operating system', 'correct_answer': 'b'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'Which is a safe practice online?', 'option_a': 'Sharing passwords', 'option_b': 'Clicking unknown links', 'option_c': 'Using strong passwords', 'option_d': 'Downloading from untrusted sources', 'correct_answer': 'c'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'What is cyberbullying?', 'option_a': 'Physical bullying', 'option_b': 'Bullying using digital technologies', 'option_c': 'A computer virus', 'option_d': 'A security software', 'correct_answer': 'b'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'What should you do if you receive a suspicious email?', 'option_a': 'Open all attachments', 'option_b': 'Reply immediately', 'option_c': 'Delete or report it', 'option_d': 'Forward to friends', 'correct_answer': 'c'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'What is digital footprint?', 'option_a': 'Physical footprint', 'option_b': 'Trail of data you leave online', 'option_c': 'Computer hardware', 'option_d': 'Software installation', 'correct_answer': 'b'},
        {'topic': 'Digital Citizenship & Cyber Security', 'question_text': 'Which is an example of personal information?', 'option_a': 'Weather forecast', 'option_b': 'Social Security Number', 'option_c': 'Public news', 'option_d': 'Movie reviews', 'correct_answer': 'b'},
        
        # Topic 6: Productivity Tools (10 questions)
        {'topic': 'Productivity Tools', 'question_text': 'Google Docs is primarily used for:', 'option_a': 'Presentations', 'option_b': 'Word Processing', 'option_c': 'Spreadsheets', 'option_d': 'Drawing', 'correct_answer': 'b'},
        {'topic': 'Productivity Tools', 'question_text': 'Which tool is used for task management?', 'option_a': 'Trello', 'option_b': 'Photoshop', 'option_c': 'Visual Studio', 'option_d': 'Excel', 'correct_answer': 'a'},
        {'topic': 'Productivity Tools', 'question_text': 'Microsoft Excel is used for:', 'option_a': 'Word processing', 'option_b': 'Spreadsheet calculations', 'option_c': 'Image editing', 'option_d': 'Video editing', 'correct_answer': 'b'},
        {'topic': 'Productivity Tools', 'question_text': 'Which is a presentation software?', 'option_a': 'PowerPoint', 'option_b': 'Notepad', 'option_c': 'Calculator', 'option_d': 'Paint', 'correct_answer': 'a'},
        {'topic': 'Productivity Tools', 'question_text': 'What is Google Drive?', 'option_a': 'A car', 'option_b': 'Cloud storage service', 'option_c': 'A web browser', 'option_d': 'An operating system', 'correct_answer': 'b'},
        {'topic': 'Productivity Tools', 'question_text': 'Which tool is used for video conferencing?', 'option_a': 'Zoom', 'option_b': 'Notepad', 'option_c': 'Paint', 'option_d': 'Calculator', 'correct_answer': 'a'},
        {'topic': 'Productivity Tools', 'question_text': 'What is Slack used for?', 'option_a': 'Image editing', 'option_b': 'Team communication', 'option_c': 'Video editing', 'option_d': 'Gaming', 'correct_answer': 'b'},
        {'topic': 'Productivity Tools', 'question_text': 'Which is a note-taking application?', 'option_a': 'Evernote', 'option_b': 'Photoshop', 'option_c': 'AutoCAD', 'option_d': 'Blender', 'correct_answer': 'a'},
        {'topic': 'Productivity Tools', 'question_text': 'What is the main purpose of calendar apps?', 'option_a': 'Edit photos', 'option_b': 'Schedule and organize events', 'option_c': 'Play games', 'option_d': 'Browse internet', 'correct_answer': 'b'},
        {'topic': 'Productivity Tools', 'question_text': 'Which Google tool is used for surveys?', 'option_a': 'Google Docs', 'option_b': 'Google Forms', 'option_c': 'Google Sheets', 'option_d': 'Google Slides', 'correct_answer': 'b'},
        
        # Topic 7: Data Representation & Number System (10 questions)
        {'topic': 'Data Representation & Number System', 'question_text': 'Binary system uses which digits?', 'option_a': '0 and 1', 'option_b': '1 and 2', 'option_c': '0-9', 'option_d': '0-F', 'correct_answer': 'a'},
        {'topic': 'Data Representation & Number System', 'question_text': '1010 in binary equals which decimal number?', 'option_a': '10', 'option_b': '12', 'option_c': '9', 'option_d': '11', 'correct_answer': 'a'},
        {'topic': 'Data Representation & Number System', 'question_text': 'How many bits are in a byte?', 'option_a': '4', 'option_b': '8', 'option_c': '16', 'option_d': '32', 'correct_answer': 'b'},
        {'topic': 'Data Representation & Number System', 'question_text': 'Hexadecimal system uses base:', 'option_a': '8', 'option_b': '10', 'option_c': '16', 'option_d': '2', 'correct_answer': 'c'},
        {'topic': 'Data Representation & Number System', 'question_text': 'What is the decimal value of binary 1111?', 'option_a': '15', 'option_b': '16', 'option_c': '14', 'option_d': '17', 'correct_answer': 'a'},
        {'topic': 'Data Representation & Number System', 'question_text': 'Octal system uses base:', 'option_a': '8', 'option_b': '10', 'option_c': '16', 'option_d': '2', 'correct_answer': 'a'},
        {'topic': 'Data Representation & Number System', 'question_text': 'ASCII stands for:', 'option_a': 'American Standard Code for Information Interchange', 'option_b': 'Advanced Standard Code for Information Interchange', 'option_c': 'American System Code for Information Interchange', 'option_d': 'Automated Standard Code for Information Interchange', 'correct_answer': 'a'},
        {'topic': 'Data Representation & Number System', 'question_text': 'What is the binary representation of decimal 5?', 'option_a': '101', 'option_b': '110', 'option_c': '111', 'option_d': '100', 'correct_answer': 'a'},
        {'topic': 'Data Representation & Number System', 'question_text': 'Unicode is used for:', 'option_a': 'Number representation', 'option_b': 'Character encoding', 'option_c': 'Image compression', 'option_d': 'Audio encoding', 'correct_answer': 'b'},
        {'topic': 'Data Representation & Number System', 'question_text': 'What is 1 KB equal to?', 'option_a': '1000 bytes', 'option_b': '1024 bytes', 'option_c': '1048 bytes', 'option_d': '1200 bytes', 'correct_answer': 'b'},
        
        # Topic 8: Networking & Internet Basics (10 questions)
        {'topic': 'Networking & Internet Basics', 'question_text': 'HTTP stands for:', 'option_a': 'HyperText Transfer Protocol', 'option_b': 'HyperText Transmission Protocol', 'option_c': 'HighText Transfer Protocol', 'option_d': 'HyperText Transfer Program', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'Device used to connect multiple computers in a network?', 'option_a': 'Router', 'option_b': 'Monitor', 'option_c': 'Printer', 'option_d': 'Keyboard', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'What does IP stand for?', 'option_a': 'Internet Protocol', 'option_b': 'Internal Protocol', 'option_c': 'Information Protocol', 'option_d': 'Interactive Protocol', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'Which is a valid IP address format?', 'option_a': '192.168.1.1', 'option_b': '192.168.1', 'option_c': '192.168', 'option_d': '192', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'What is a URL?', 'option_a': 'Uniform Resource Locator', 'option_b': 'Universal Resource Locator', 'option_c': 'Unique Resource Locator', 'option_d': 'United Resource Locator', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'Which protocol is used for email?', 'option_a': 'HTTP', 'option_b': 'FTP', 'option_c': 'SMTP', 'option_d': 'TCP', 'correct_answer': 'c'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'What is bandwidth?', 'option_a': 'Width of cable', 'option_b': 'Data transfer capacity', 'option_c': 'Network security', 'option_d': 'Computer speed', 'correct_answer': 'b'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'DNS stands for:', 'option_a': 'Domain Name System', 'option_b': 'Data Name System', 'option_c': 'Digital Name System', 'option_d': 'Dynamic Name System', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'What is a modem?', 'option_a': 'Modulator-Demodulator', 'option_b': 'Modern Device', 'option_c': 'Mobile Device', 'option_d': 'Monitor Device', 'correct_answer': 'a'},
        {'topic': 'Networking & Internet Basics', 'question_text': 'Which topology connects all devices to a central hub?', 'option_a': 'Bus', 'option_b': 'Ring', 'option_c': 'Star', 'option_d': 'Mesh', 'correct_answer': 'c'},
        
        # Topic 9: Software & Operating Systems (10 questions)
        {'topic': 'Software & Operating Systems', 'question_text': 'Which is an example of an Operating System?', 'option_a': 'Linux', 'option_b': 'Python', 'option_c': 'Java', 'option_d': 'HTML', 'correct_answer': 'a'},
        {'topic': 'Software & Operating Systems', 'question_text': 'Main function of an Operating System?', 'option_a': 'Manage hardware and software resources', 'option_b': 'Run applications only', 'option_c': 'Store files', 'option_d': 'Connect to internet', 'correct_answer': 'a'},
        {'topic': 'Software & Operating Systems', 'question_text': 'Which is a mobile operating system?', 'option_a': 'Windows', 'option_b': 'Android', 'option_c': 'Linux', 'option_d': 'macOS', 'correct_answer': 'b'},
        {'topic': 'Software & Operating Systems', 'question_text': 'What is system software?', 'option_a': 'Games and entertainment', 'option_b': 'Software that manages computer hardware', 'option_c': 'Web browsers', 'option_d': 'Office applications', 'correct_answer': 'b'},
        {'topic': 'Software & Operating Systems', 'question_text': 'Which is application software?', 'option_a': 'Device drivers', 'option_b': 'Operating system', 'option_c': 'Microsoft Word', 'option_d': 'BIOS', 'correct_answer': 'c'},
        {'topic': 'Software & Operating Systems', 'question_text': 'What is multitasking?', 'option_a': 'Running one program at a time', 'option_b': 'Running multiple programs simultaneously', 'option_c': 'Shutting down computer', 'option_d': 'Installing software', 'correct_answer': 'b'},
        {'topic': 'Software & Operating Systems', 'question_text': 'Which Windows version came after Windows 10?', 'option_a': 'Windows 12', 'option_b': 'Windows 11', 'option_c': 'Windows XP', 'option_d': 'Windows Vista', 'correct_answer': 'b'},
        {'topic': 'Software & Operating Systems', 'question_text': 'What is a device driver?', 'option_a': 'Hardware component', 'option_b': 'Software that controls hardware', 'option_c': 'User application', 'option_d': 'Operating system', 'correct_answer': 'b'},
        {'topic': 'Software & Operating Systems', 'question_text': 'Which is open source operating system?', 'option_a': 'Windows', 'option_b': 'macOS', 'option_c': 'Linux', 'option_d': 'iOS', 'correct_answer': 'c'},
        {'topic': 'Software & Operating Systems', 'question_text': 'What is booting?', 'option_a': 'Shutting down computer', 'option_b': 'Starting up computer', 'option_c': 'Installing software', 'option_d': 'Deleting files', 'correct_answer': 'b'},
        
        # Topic 10: Emerging Tools (10 questions)
        {'topic': 'Emerging Tools', 'question_text': 'ChatGPT is an example of:', 'option_a': 'Web Browser', 'option_b': 'AI Language Model', 'option_c': 'Database', 'option_d': 'Operating System', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'Which technology is used for self-driving cars?', 'option_a': 'Cloud Computing', 'option_b': 'Artificial Intelligence', 'option_c': 'HTML', 'option_d': 'CSS', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'What is machine learning?', 'option_a': 'Teaching machines manually', 'option_b': 'Computers learning from data', 'option_c': 'Building machines', 'option_d': 'Repairing computers', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'Which is a cloud computing platform?', 'option_a': 'Microsoft Word', 'option_b': 'Amazon Web Services', 'option_c': 'Photoshop', 'option_d': 'Calculator', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'What is IoT?', 'option_a': 'Internet of Things', 'option_b': 'Internal of Things', 'option_c': 'Information of Things', 'option_d': 'Interactive of Things', 'correct_answer': 'a'},
        {'topic': 'Emerging Tools', 'question_text': 'Blockchain is primarily used for:', 'option_a': 'Gaming', 'option_b': 'Secure transactions', 'option_c': 'Image editing', 'option_d': 'Music production', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'What is virtual reality?', 'option_a': 'Real world simulation', 'option_b': 'Computer-generated environment', 'option_c': 'Physical reality', 'option_d': 'Television technology', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'Which is a version control system?', 'option_a': 'Git', 'option_b': 'Photoshop', 'option_c': 'Excel', 'option_d': 'PowerPoint', 'correct_answer': 'a'},
        {'topic': 'Emerging Tools', 'question_text': 'What is augmented reality?', 'option_a': 'Completely virtual world', 'option_b': 'Digital overlay on real world', 'option_c': 'Enhanced graphics', 'option_d': 'Better sound quality', 'correct_answer': 'b'},
        {'topic': 'Emerging Tools', 'question_text': 'What is 5G?', 'option_a': 'Fifth generation mobile network', 'option_b': 'Five gigabytes', 'option_c': 'Five computers', 'option_d': 'Five programs', 'correct_answer': 'a'}
    ]
    
    for q_data in questions_data:
        question = Question(**q_data)
        db.session.add(question)
    
    db.session.commit()
    print("100 Questions loaded successfully! (10 per topic)")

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

@app.route('/api/profile/<int:user_id>', methods=['PUT'])
def update_profile(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    
    if data.get('name'):
        user.name = data['name']
    if data.get('email'):
        # Check if email is already taken by another user
        existing_user = User.query.filter_by(email=data['email']).first()
        if existing_user and existing_user.id != user_id:
            return jsonify({'error': 'Email already taken'}), 400
        user.email = data['email']
    
    db.session.commit()
    return jsonify({'message': 'Profile updated successfully', 'user': user.to_dict()}), 200

@app.route('/api/topic-view', methods=['POST'])
def track_topic_view():
    data = request.get_json()
    user_id = data.get('user_id')
    topic_slug = data.get('topic_slug')
    topic_title = data.get('topic_title')
    
    if not user_id or not topic_slug or not topic_title:
        return jsonify({'error': 'Missing required fields'}), 400
    
    # Check if user exists
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # Check if this topic view already exists for today
    today = datetime.utcnow().date()
    existing_view = TopicView.query.filter_by(
        user_id=user_id,
        topic_slug=topic_slug
    ).filter(
        db.func.date(TopicView.viewed_at) == today
    ).first()
    
    if not existing_view:
        # Create new topic view record
        topic_view = TopicView(
            user_id=user_id,
            topic_slug=topic_slug,
            topic_title=topic_title
        )
        db.session.add(topic_view)
        db.session.commit()
    
    return jsonify({'message': 'Topic view tracked'}), 200

@app.route('/api/recent-topics/<int:user_id>', methods=['GET'])
def get_recent_topics(user_id):
    # Get last 5 recently viewed topics
    recent_topics = TopicView.query.filter_by(user_id=user_id)\
        .order_by(TopicView.viewed_at.desc())\
        .limit(5).all()
    
    return jsonify({
        'recent_topics': [topic.to_dict() for topic in recent_topics]
    }), 200

@app.route('/api/quiz/topics', methods=['GET'])
def get_all_topics():
    # Get all unique topics with question counts
    topics = db.session.query(
        Question.topic,
        db.func.count(Question.id).label('question_count')
    ).group_by(Question.topic).all()
    
    topic_list = []
    for topic, count in topics:
        topic_list.append({
            'name': topic,
            'question_count': count,
            'slug': topic.lower().replace(' ', '-').replace('&', 'and')
        })
    
    return jsonify({
        'topics': topic_list,
        'total_topics': len(topic_list)
    }), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Load questions if they don't exist
        if Question.query.count() == 0:
            load_questions()
    # Use 0.0.0.0 to accept connections from outside container
    app.run(debug=False, host='0.0.0.0', port=5002)