# Interview Panel - Setup & Execution Guide

**Quick Reference for Running the Project**

---

## 🚀 Quick Start (3 Steps)

### Step 1: Activate Virtual Environment

**Windows:**
```bash
cd "d:\project\vasitum project"
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
cd path/to/interview-panel
source venv/bin/activate
```

**Expected Output:**
```
(venv) PS D:\project\vasitum project>
(venv) $
```

### Step 2: Navigate to Project
```bash
cd "d:\project\vasitum project"
```

### Step 3: Run Development Server
```bash
python manage.py runserver
```

**Expected Output:**
```
Watching for file changes with StatReloader
Performing system checks...
System check identified 1 issue (0 silenced).
December 17, 2025 - 23:10:20
Django version 4.2.8, using settings 'config.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

---

## 📍 Access Points

| Feature | URL | Username | Password |
|---------|-----|----------|----------|
| **Home Page** | http://127.0.0.1:8000/ | N/A | N/A |
| **Student Registration** | http://127.0.0.1:8000/register/student/ | N/A | N/A |
| **Interviewer Registration** | http://127.0.0.1:8000/register/interviewer/ | N/A | N/A |
| **Login** | http://127.0.0.1:8000/login/ | N/A | N/A |
| **Admin Panel** | http://127.0.0.1:8000/admin/ | admin | admin123 |
| **Dashboard** | http://127.0.0.1:8000/dashboard/ | (after login) | (after login) |

---

## 📦 Requirements

Before running the project, ensure you have:

- ✅ Python 3.8 or higher: `python --version`
- ✅ Virtual environment: `python -m venv venv`
- ✅ Dependencies installed: Run `pip install -r requirements.txt`
- ✅ Database migrated: Run `python manage.py migrate`

---

## 🔧 Complete Setup Guide (First Time Only)

### If You Haven't Setup Yet:

```bash
# 1. Navigate to project
cd "d:\project\vasitum project"

# 2. Create virtual environment (if not exists)
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\activate

# 4. Install all dependencies
pip install -r requirements.txt

# 5. Create database and tables
python manage.py migrate

# 6. Create admin account
python manage.py createsuperuser
# Follow the prompts to create admin account

# 7. Create static directory
mkdir static

# 8. Run the server
python manage.py runserver
```

---

## 📊 Project Structure

```
interview-panel/
├── config/                 → Project settings and configuration
│   ├── settings.py        → Django settings
│   ├── urls.py            → URL routing
│   └── wsgi.py            → WSGI config
│
├── apps/                   → Main application code
│   ├── users/             → User authentication and profiles
│   ├── interviews/        → Interview scheduling and feedback
│   ├── questions/         → Interview questions and answers
│   └── ratings/           → User rating system
│
├── templates/              → HTML templates
│   ├── base.html          → Base template
│   ├── home.html          → Homepage
│   ├── dashboard.html     → User dashboard
│   └── auth/              → Authentication pages
│
├── static/                 → CSS, JS, images
├── media/                  → User uploads (resumes, pictures)
├── venv/                   → Python virtual environment
├── manage.py              → Django management
├── db.sqlite3             → Database file
└── requirements.txt       → Python dependencies
```

---

## 📋 Initial Setup Points

### 1. Create Admin Account
```bash
python manage.py createsuperuser
# Create account when prompted
```

### 2. Login to Admin Panel
- Visit: http://127.0.0.1:8000/admin/
- Use credentials you just created

### 3. Verify Installation
Check these in admin panel:
- ✅ Users app installed
- ✅ Interviews app installed
- ✅ Questions app installed
- ✅ Ratings app installed

### 4. Create Test Accounts
From Admin Panel:
1. Navigate to **Users**
2. Click **Add User**
3. Create test student account
4. Create test interviewer account

### 5. Verify Interviewer
1. Go to **Interviewer Profiles**
2. Select test interviewer
3. Check **Is Verified**
4. Save

### 6. Test Features
- Register new student
- Schedule interview
- Add feedback
- View ratings

---

## 🎯 Key Features to Test

### Student Features
- [ ] Register with academic profile
- [ ] Upload resume
- [ ] Schedule interview
- [ ] View feedback
- [ ] Rate interviewer

### Interviewer Features
- [ ] Register with professional profile
- [ ] Get verified
- [ ] View interview requests
- [ ] Add questions
- [ ] Provide feedback

### Admin Features
- [ ] Manage users
- [ ] Verify interviewers
- [ ] View interviews
- [ ] Monitor feedback
- [ ] Check ratings

---

## 📱 Testing the Application

### Test Student Flow
```
1. Go to http://127.0.0.1:8000/register/student/
2. Fill registration form
3. Upload resume
4. Submit
5. Login with credentials
6. View dashboard
```

### Test Interviewer Flow
```
1. Go to http://127.0.0.1:8000/register/interviewer/
2. Fill registration form
3. Submit
4. Admin verifies account
5. Login
6. View dashboard
```

### Test Interview Flow
```
1. Student schedules interview
2. Interviewer receives request
3. Interviewer adds questions
4. Student answers questions
5. Interviewer provides feedback
6. Both can rate each other
```

---

## 🔗 API Endpoints

### User APIs
```
GET    /api/users/users/                    → List all users
GET    /api/users/users/me/                 → Get current user
GET    /api/users/users/interviewers/       → List verified interviewers
GET    /api/users/student-profiles/         → List student profiles
GET    /api/users/interviewer-profiles/     → List interviewer profiles
```

### Interview APIs
```
GET    /api/interviews/                     → List interviews
POST   /api/interviews/                     → Create interview
GET    /api/interviews/{id}/                → Get interview detail
PATCH  /api/interviews/{id}/update_status/  → Update status
POST   /api/interviews/{id}/add_feedback/   → Add feedback
```

### Question APIs
```
GET    /api/questions/questions/            → List questions
POST   /api/questions/questions/            → Create question
GET    /api/questions/answers/              → List answers
POST   /api/questions/answers/              → Submit answer
```

### Rating APIs
```
GET    /api/ratings/                        → List ratings
POST   /api/ratings/                        → Create rating
GET    /api/ratings/my_ratings/             → Get my ratings
GET    /api/ratings/my_average_rating/      → Get average rating
```

---

## 🛠️ Useful Commands

### Run Server
```bash
python manage.py runserver
python manage.py runserver 8001              # Different port
```

### Database Operations
```bash
python manage.py migrate                     # Apply migrations
python manage.py makemigrations             # Create migrations
python manage.py migrate --run-syncdb       # Force sync
```

### Admin Operations
```bash
python manage.py createsuperuser            # Create admin
python manage.py changepassword admin       # Change password
python manage.py shell                      # Open Python shell
```

### Testing
```bash
python manage.py test                       # Run tests
python manage.py check                      # Check configuration
```

### Clean Up
```bash
python manage.py flush                      # Clear database
python manage.py collectstatic --noinput    # Collect static files
```

---

## ⚠️ Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: Activate virtual environment and install requirements
```bash
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution**: Run on different port
```bash
python manage.py runserver 8001
```

### Issue: "Static files not found"
**Solution**: Create static directory
```bash
mkdir static
```

### Issue: "No database tables"
**Solution**: Run migrations
```bash
python manage.py migrate
python manage.py makemigrations
python manage.py migrate
```

### Issue: "Admin password forgotten"
**Solution**: Reset password
```bash
python manage.py changepassword admin
```

---

## 🎓 Learning Resources

### Django Concepts Used
- Models (ORM)
- Views (Function and Class-based)
- Templates (Django Template Language)
- Admin Interface
- REST Framework
- Authentication
- Permissions

### Files to Study
1. **models.py** - Database structure
2. **views.py** - Business logic
3. **urls.py** - URL routing
4. **serializers.py** - API data format
5. **templates/** - Frontend design

---

## 📊 Architecture Overview

```
User Request
    ↓
URL Router (urls.py)
    ↓
View/ViewSet
    ↓
Model (Database Access)
    ↓
Database (SQLite)
    ↓
Response (JSON or HTML)
```

---

## 🔐 Security Features

✅ **Implemented**:
- User authentication
- Role-based access control
- Password hashing
- CSRF protection
- Admin panel authentication
- Secure password validators
- Input validation

---

## 📈 Performance Tips

1. **Use Database Queries Efficiently**
   ```python
   # Good
   users = User.objects.select_related('profile')
   
   # Avoid
   for user in users:
       profile = user.profile  # N+1 query
   ```

2. **Cache Results**
   ```python
   from django.views.decorators.cache import cache_page
   
   @cache_page(60 * 5)  # Cache for 5 minutes
   def my_view(request):
       pass
   ```

3. **Pagination**
   - Default: 10 items per page
   - Configured in settings.py

---

## 📝 Next Steps

1. **Understand the Code**
   - Read models.py in each app
   - Review views.py logic
   - Check URL routing

2. **Customize**
   - Modify templates
   - Add new features
   - Customize admin interface

3. **Deploy**
   - Use Heroku, AWS, or GCP
   - Configure production database
   - Set up email notifications

4. **Enhance**
   - Add more features
   - Improve UI/UX
   - Add automated tests

---

## 📞 Support Files

- **Full Documentation**: FULL_DOCUMENTATION.md
- **Quick Start**: QUICKSTART.md
- **README**: README.md

---

## ✅ Checklist for First Run

- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Database migrated
- [ ] Admin account created
- [ ] Static directory created
- [ ] Server running successfully
- [ ] Admin panel accessible at http://127.0.0.1:8000/admin/
- [ ] Home page loaded at http://127.0.0.1:8000/
- [ ] Login page accessible
- [ ] Registration pages working

---

## 🎉 You're All Set!

The Interview Panel project is ready to use. Start the server and explore the features!

**Happy Coding!** 🚀
