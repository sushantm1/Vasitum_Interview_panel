# Interview Panel - Django Project

A comprehensive interview panel platform built with Django that connects students with professional interviewers for practice interviews and feedback.

## Features

### For Students
- Register with academic profile (roll number, CGPA, department)
- Upload resume
- Schedule interviews with experienced interviewers
- View scheduled interviews
- Receive feedback and ratings from interviewers
- Answer interview questions
- View interviewer profiles and availability

### For Interviewers
- Register with professional profile (company, designation, experience)
- Account verification process
- Browse student profiles
- Schedule interview slots
- Conduct interviews
- Provide comprehensive feedback
- Rate student performance
- Add interview questions

### General Features
- User authentication and authorization
- Role-based access control (Student, Interviewer, Admin)
- REST API endpoints for all operations
- Admin panel for data management
- Interview feedback system with detailed ratings
- Question and answer management
- User rating system

## Technology Stack

- **Backend**: Django 4.2.8
- **API**: Django REST Framework 3.14.0
- **Database**: SQLite (default, can be changed)
- **Frontend**: HTML/CSS/JavaScript (template-based)
- **Additional Libraries**:
  - django-cors-headers for CORS support
  - Pillow for image handling
  - django-filter for advanced filtering

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Project
```bash
cd d:\project\vasitum project
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
interview-panel/
├── config/                 # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── apps/                  # Django applications
│   ├── users/             # User management (students, interviewers)
│   ├── interviews/        # Interview scheduling & feedback
│   ├── questions/         # Interview questions & answers
│   └── ratings/           # User rating system
├── templates/             # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── dashboard.html
│   └── auth/              # Authentication templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # User uploads (resumes, profile pictures)
├── manage.py              # Django management script
└── requirements.txt       # Project dependencies
```

## API Endpoints

### Authentication
- `GET /` - Home page
- `POST /login/` - User login
- `GET /logout/` - User logout
- `POST /register/student/` - Student registration
- `POST /register/interviewer/` - Interviewer registration

### Users API
- `GET /api/auth/users/` - List all users
- `GET /api/auth/users/me/` - Get current user
- `GET /api/auth/users/interviewers/` - List verified interviewers
- `GET /api/auth/users/students/` - List students

### Interviews API
- `GET /api/interviews/` - List interviews
- `POST /api/interviews/` - Create new interview
- `GET /api/interviews/{id}/` - Get interview details
- `PATCH /api/interviews/{id}/update_status/` - Update interview status
- `POST /api/interviews/{id}/add_feedback/` - Add interview feedback
- `GET /api/interviews/feedback/` - Get feedback

### Questions API
- `GET /api/questions/questions/` - List questions
- `POST /api/questions/questions/` - Create question
- `GET /api/questions/answers/` - List answers
- `POST /api/questions/answers/` - Submit answer

### Ratings API
- `GET /api/ratings/` - List ratings
- `POST /api/ratings/` - Create rating
- `GET /api/ratings/my_ratings/` - Get my ratings
- `GET /api/ratings/my_average_rating/` - Get average rating

## Database Models

### CustomUser
- Extends Django's AbstractUser
- Fields: role, phone, profile_picture, bio

### StudentProfile
- Roll number, department, CGPA, skills, resume

### InterviewerProfile
- Company name, designation, years of experience, expertise, verification status

### Interview
- Schedule, status, location, meeting link, notes, duration

### InterviewFeedback
- Ratings (communication, technical, problem-solving, enthusiasm)
- Would hire decision, strengths, areas for improvement

### Question & Answer
- Interview questions with difficulty levels
- Student answers with ratings

### Rating
- User-to-user rating system

## Usage Examples

### Student Registration & Login
1. Go to `http://127.0.0.1:8000/`
2. Click "Register as Student"
3. Fill in academic details and upload resume
4. Login with your credentials

### Schedule an Interview
1. Login as student
2. Navigate to available interviewers
3. Select an interviewer and available time slot
4. Confirm the interview

### Provide Interview Feedback
1. Login as interviewer
2. Go to interview details
3. Fill in feedback form with ratings
4. Submit feedback

## Admin Panel

Access Django admin at `http://127.0.0.1:8000/admin/`

From the admin panel, you can:
- Manage users and their roles
- Verify interviewer accounts
- Monitor interviews and feedback
- Manage questions and answers
- View ratings and statistics

## Future Enhancements

- Video calling integration (Zoom/Google Meet)
- Real-time notifications
- Interview scheduling calendar
- Payment integration for premium features
- Advanced analytics and reporting
- Mobile app
- Email notifications
- Interview recording
- AI-powered feedback suggestions

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the repository.

## Author

Created as a comprehensive interview practice platform for students and professionals.
