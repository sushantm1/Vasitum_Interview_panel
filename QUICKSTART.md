# Quick Start Guide

## Getting Started in 5 Minutes

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Database Tables
```bash
python manage.py migrate
```

### 3. Create Admin Account
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 4. Run the Server
```bash
python manage.py runserver
```

### 5. Access the Application

| URL | Purpose |
|-----|---------|
| http://localhost:8000/ | Home page |
| http://localhost:8000/login/ | User login |
| http://localhost:8000/register/student/ | Student registration |
| http://localhost:8000/register/interviewer/ | Interviewer registration |
| http://localhost:8000/dashboard/ | User dashboard |
| http://localhost:8000/admin/ | Admin panel |

---

## Test Accounts

After running migrations, create test accounts:

### Test Student Account
```bash
python manage.py shell
>>> from apps.users.models import CustomUser, StudentProfile
>>> user = CustomUser.objects.create_user(
...     username='student1@test.com',
...     email='student1@test.com',
...     password='testpass123',
...     first_name='John',
...     last_name='Doe',
...     role='student'
... )
>>> StudentProfile.objects.create(
...     user=user,
...     roll_number='CS001',
...     department='Computer Science',
...     cgpa=3.8
... )
>>> exit()
```

### Test Interviewer Account
```bash
python manage.py shell
>>> from apps.users.models import CustomUser, InterviewerProfile
>>> user = CustomUser.objects.create_user(
...     username='interviewer1@test.com',
...     email='interviewer1@test.com',
...     password='testpass123',
...     first_name='Jane',
...     last_name='Smith',
...     role='interviewer'
... )
>>> InterviewerProfile.objects.create(
...     user=user,
...     company_name='TechCorp',
...     designation='Senior Developer',
...     expertise='Python, Django, REST APIs',
...     years_of_experience=5,
...     is_verified=True
... )
>>> exit()
```

---

## Common Commands

### Create New App
```bash
python manage.py startapp app_name
```

### Make Migrations
```bash
python manage.py makemigrations
```

### Apply Migrations
```bash
python manage.py migrate
```

### Run Tests
```bash
python manage.py test
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Collect Static Files
```bash
python manage.py collectstatic
```

### Open Django Shell
```bash
python manage.py shell
```

---

## API Testing with cURL

### Get All Users
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" http://localhost:8000/api/auth/users/
```

### Get Verified Interviewers
```bash
curl http://localhost:8000/api/auth/users/interviewers/
```

### Create Interview
```bash
curl -X POST http://localhost:8000/api/interviews/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "student": 1,
    "interviewer": 2,
    "title": "Software Engineer Interview",
    "scheduled_at": "2025-01-20T10:00:00Z",
    "duration_minutes": 45
  }'
```

---

## Troubleshooting

### Migration Issues
```bash
python manage.py migrate --run-syncdb
```

### Clear Cache
```bash
python manage.py shell
>>> from django.core.cache import cache
>>> cache.clear()
```

### Reset Database
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Check Django Version
```bash
python -m django --version
```

---

## Project Architecture

```
Interview Panel
├── User Management
│   ├── Student Registration & Profiles
│   └── Interviewer Registration & Profiles
│
├── Interview Management
│   ├── Schedule Interviews
│   ├── Interview Feedback
│   └── Interview Status Tracking
│
├── Question Management
│   ├── Create Interview Questions
│   └── Collect Answers
│
├── Rating System
│   ├── Rate Users
│   └── Calculate Average Ratings
│
└── Admin Panel
    ├── User Management
    ├── Verification Control
    └── Statistics & Reports
```

---

## Next Steps

1. Customize settings in `config/settings.py`
2. Add email configuration for notifications
3. Integrate video calling (Zoom/Google Meet)
4. Deploy to production
5. Set up CI/CD pipeline
6. Add automated tests

---

Happy interviewing! 🎉
