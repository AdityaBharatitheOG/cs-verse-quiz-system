# Quiz System - CS Topics MCQ Platform

A comprehensive quiz system with user authentication, profile management, and progress tracking featuring 20 multiple-choice questions across 10 computer science topics.

## 🚀 Features

### User Authentication
- **Registration**: Name, Email, Password with validation
- **Login**: Secure email/password authentication
- **Profile Management**: Edit name and email

### Quiz System
- **20 MCQs**: 2 questions per topic across 10 CS subjects
- **Randomized Questions**: Shuffled for each attempt
- **Instant Feedback**: See correct answers immediately
- **Progress Tracking**: Visual progress bar and question navigation
- **Score Calculation**: Automatic scoring with percentage

### Dashboard & Analytics
- **User Dashboard**: Overview of quiz statistics
- **Progress Tracking**: Total quizzes, scores, and averages
- **Quiz History**: Complete history of all attempts
- **Visual Progress**: Progress bars and statistics

## 📚 Topics Covered

1. **Computer Fundamentals** - Hardware, software, basic components
2. **Computational Thinking** - Problem-solving methodologies
3. **Basic Programming & Algorithms** - Programming concepts and logic
4. **Web & Digital Technologies** - HTML, CSS, web protocols
5. **Digital Citizenship & Cyber Security** - Online safety, security
6. **Productivity Tools** - Office applications, collaboration tools
7. **Data Representation & Number System** - Binary, decimal, data units
8. **Networking & Internet Basics** - Networks, protocols, connectivity
9. **Software & Operating Systems** - OS functions, system software
10. **Emerging Tools** - AI, blockchain, VR/AR, IoT

## 🛠 Technology Stack

### Backend
- **Flask** - Python web framework
- **SQLAlchemy** - Database ORM
- **SQLite** - Database
- **Flask-CORS** - Cross-origin resource sharing
- **Werkzeug** - Password hashing

### Frontend
- **React** - UI framework
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **CSS3** - Styling with gradients and animations

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Node.js 16+
- npm or yarn

### Backend Setup
```bash
cd quiz_system/backend
pip3 install -r requirements.txt
python3 app.py
```
Backend runs on: http://127.0.0.1:5002

### Frontend Setup
```bash
cd quiz_system/frontend
npm install
npm run dev
```
Frontend runs on: http://localhost:5175

## 📱 Usage

1. **Register** a new account or **Login** with existing credentials
2. **Dashboard** shows your quiz statistics and history
3. **Take Quiz** - Answer 20 randomized questions
4. **View Results** - See instant feedback and detailed explanations
5. **Profile** - Manage your account and view complete history

## 🎯 Quiz Features

- **Question Navigation**: Jump to any question or use Previous/Next
- **Answer Selection**: Click to select answers with visual feedback
- **Progress Indicator**: Visual progress bar and question counter
- **Completion Tracking**: Dots show answered vs unanswered questions
- **Submit Protection**: Can only submit when all questions answered
- **Detailed Results**: See correct answers and explanations
- **Retry Option**: Take the quiz multiple times

## 📊 Database Schema

### Users Table
- id, name, email, password_hash, created_at

### Questions Table
- id, topic, question_text, option_a/b/c/d, correct_answer

### Quiz Attempts Table
- id, user_id, score, total_questions, percentage, completed_at

## 🔒 Security Features

- Password hashing with Werkzeug
- Input validation and sanitization
- CORS protection
- SQL injection prevention via ORM
- Client-side route protection

## 🎨 UI/UX Features

- **Responsive Design**: Works on desktop and mobile
- **Modern Styling**: Gradient backgrounds and smooth animations
- **Interactive Elements**: Hover effects and transitions
- **Progress Visualization**: Progress bars and statistics
- **Intuitive Navigation**: Clear navigation and user flow

## 📈 Future Enhancements

- Timer for quiz attempts
- Question categories and difficulty levels
- Leaderboard and rankings
- Export quiz results
- Admin panel for question management
- Email verification
- Password reset functionality

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

---

**Ready to test your CS knowledge? Start the quiz system and challenge yourself!** 🧠✨