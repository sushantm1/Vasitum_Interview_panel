# 📋 Interview Panel - Quick Reference Card

## 🎯 What is Interview Panel?

A **full-stack Django web application** that connects students with experienced interviewers for practice interviews, feedback, and skill improvement.

---

## ⚡ Quick Start (2 Minutes)

```bash
# 1. Activate environment
.\venv\Scripts\activate

# 2. Run server
python manage.py runserver

# 3. Open browser
http://127.0.0.1:8000/
```

---

## 🗂️ Project Structure at a Glance

```
📦 Interview Panel
├── 🎛️  config/          → Django settings
├── 📱 apps/             → 4 main applications
│   ├── users/          → Authentication & profiles
│   ├── interviews/     → Interview management
│   ├── questions/      → Q&A system
│   └── ratings/        → User ratings
├── 🎨 templates/        → HTML pages
├── 📊 static/           → CSS/JS/Images
├── 💾 media/            → User uploads
└── 🗄️  db.sqlite3       → Database
```

---

## 🔑 Key Files to Understand

| File | Purpose |
|------|---------|
| `config/settings.py` | App configuration |
| `config/urls.py` | URL routing |
| `apps/*/models.py` | Database structure |
| `apps/*/views.py` | Business logic |
| `apps/*/serializers.py` | API data format |
| `templates/*.html` | User interface |

---

## 🌐 Website Access

| Feature | URL | User Role |
|---------|-----|-----------|
| **Home** | http://127.0.0.1:8000/ | Anyone |
| **Student Register** | /register/student/ | Guest |
| **Interviewer Register** | /register/interviewer/ | Guest |
| **Login** | /login/ | Guest |
| **Dashboard** | /dashboard/ | Logged In |
| **Admin Panel** | /admin/ | Admin Only |

---

## 👥 User Roles

### 👨‍🎓 Student
- Register with academic profile
- Upload resume
- Schedule interviews
- Receive feedback
- Get ratings

### 💼 Interviewer
- Register with professional profile
- Get verified by admin
- Conduct interviews
- Provide feedback
- Rate candidates

### 🔑 Admin
- Manage all users
- Verify interviewers
- Monitor interviews
- View analytics

---

## 🔐 Default Admin Account

```
Username: admin
Password: admin123
URL: http://127.0.0.1:8000/admin/
```

---

## 📊 Database Models

```
CustomUser
├── StudentProfile
├── InterviewerProfile
└── Rating

Interview
├── InterviewFeedback
├── Question
│   └── Answer
└── Rating
```

---

## 🔌 Main API Endpoints

### Users
```
GET  /api/users/users/              List users
GET  /api/users/users/me/           Current user
GET  /api/users/users/interviewers/ Get interviewers
```

### Interviews
```
GET  /api/interviews/               List interviews
POST /api/interviews/               Create interview
POST /api/interviews/{id}/add_feedback/  Add feedback
```

### Questions
```
POST /api/questions/questions/      Create question
POST /api/questions/answers/        Submit answer
```

### Ratings
```
POST /api/ratings/                  Create rating
GET  /api/ratings/my_ratings/       View my ratings
```

---

## ⚙️ Essential Commands

### Setup
```bash
python -m venv venv                      # Create environment
.\venv\Scripts\activate                  # Activate (Windows)
pip install -r requirements.txt          # Install packages
python manage.py migrate                 # Create database
python manage.py createsuperuser         # Create admin
```

### Running
```bash
python manage.py runserver               # Start server
python manage.py runserver 8001          # Different port
```

### Maintenance
```bash
python manage.py shell                   # Python console
python manage.py check                   # Check setup
python manage.py test                    # Run tests
```

### Database
```bash
python manage.py makemigrations          # Create migrations
python manage.py migrate                 # Apply migrations
python manage.py flush                   # Clear database
```

---

## 🧪 Testing Workflow

### 1. Create Test User
```bash
python manage.py createsuperuser
# Follow prompts
```

### 2. Login to Admin
- URL: http://127.0.0.1:8000/admin/
- Create test student and interviewer

### 3. Test Student Flow
```
1. Register at /register/student/
2. Login
3. View dashboard
4. Schedule interview
```

### 4. Test Interviewer Flow
```
1. Register at /register/interviewer/
2. Admin verifies account
3. Login
4. Accept interview request
5. Add feedback
```

---

## 📁 Important Directories

| Directory | Purpose |
|-----------|---------|
| `apps/` | Application code |
| `templates/` | HTML files |
| `static/` | CSS, JS, Images |
| `media/` | User uploads |
| `venv/` | Python packages |
| `migrations/` | Database changes |

---

## 🐛 Troubleshooting

### Problem: Django not found
```bash
# Solution: Activate environment and install
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Problem: Port 8000 in use
```bash
# Solution: Use different port
python manage.py runserver 8001
```

### Problem: Database error
```bash
# Solution: Fresh database
rm db.sqlite3
python manage.py migrate
```

### Problem: Static files missing
```bash
# Solution: Create static directory
mkdir static
```

---

## 📚 Documentation Files

| File | Content |
|------|---------|
| `README.md` | Basic overview |
| `QUICKSTART.md` | Quick setup guide |
| `SETUP_GUIDE.md` | Detailed setup |
| `FULL_DOCUMENTATION.md` | Complete documentation |
| `PROJECT_SUMMARY.md` | Professional summary |

---

## 🎯 Features at a Glance

✅ User registration (Student/Interviewer)  
✅ Secure authentication  
✅ Profile management  
✅ Resume upload  
✅ Interview scheduling  
✅ Question management  
✅ Structured feedback  
✅ Rating system  
✅ Admin panel  
✅ REST API  
✅ Responsive design  
✅ Production ready  

---

## 🔧 Technology Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.8+ |
| Framework | Django 4.2.8 |
| API | Django REST Framework |
| Database | SQLite / PostgreSQL |
| Frontend | HTML5 + CSS3 |
| Server | Django Development / Gunicorn |

---

## 📊 Data Flow

```
User Request
    ↓
URL Router (urls.py)
    ↓
View (views.py)
    ↓
Model (models.py)
    ↓
Database (db.sqlite3)
    ↓
Response (JSON/HTML)
```

---

## 🚀 Deployment Checklist

- [ ] Change DEBUG = False
- [ ] Update SECRET_KEY
- [ ] Set ALLOWED_HOSTS
- [ ] Configure PostgreSQL
- [ ] Set up email
- [ ] Enable HTTPS
- [ ] Configure static files
- [ ] Set up backups
- [ ] Configure monitoring
- [ ] Plan scaling

---

## 💡 Key Concepts

### Models
Database tables defined as Python classes

### Views
Functions/classes handling requests

### URLs
Map requests to appropriate views

### Serializers
Convert models to/from JSON

### Admin
Built-in management interface

### Migrations
Track database changes over time

---

## 🎓 Learning Path

1. **Start** → Run server
2. **Explore** → Navigate website
3. **Admin** → Manage data
4. **Read** → Check models.py
5. **Understand** → Study views.py
6. **Extend** → Add features
7. **Deploy** → Go live

---

## 📞 Quick Help

### First time setup?
Read: `SETUP_GUIDE.md`

### Need all details?
Read: `FULL_DOCUMENTATION.md`

### Want quick start?
Read: `QUICKSTART.md`

### Share with HR?
Share: `PROJECT_SUMMARY.md`

### Quick reference?
You are reading it! 📄

---

## 🎉 Ready to Start?

```bash
# Terminal 1: Activate and run
.\venv\Scripts\activate
python manage.py runserver

# Terminal 2: Open browser
http://127.0.0.1:8000/

# That's it! 🚀
```

---

## 📝 Final Checklist Before Sharing

- [ ] All documentation files created ✅
- [ ] Project running successfully ✅
- [ ] Admin account created ✅
- [ ] Features tested ✅
- [ ] Code organized and commented ✅
- [ ] API working ✅
- [ ] Database migrated ✅
- [ ] Security implemented ✅
- [ ] Ready for HR review ✅

---

**Interview Panel - Professional Web Application**  
Version 1.0.0 | December 2025 | Ready for Deployment

Print this card for quick reference! 🖨️
