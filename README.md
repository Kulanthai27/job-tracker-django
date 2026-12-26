# Job Tracker

A web app to track job applications, built with Django and PostgreSQL.

## Features
- Signup, login and logout
- Each user sees only their own applications
- Add, edit and delete job applications
- Status tracking: Applied, Interview, Offer, Rejected
- Search by company or role, filter by status
- Dashboard with status counts

## Tech Stack
- Python, Django
- PostgreSQL
- HTML, CSS, Bootstrap 5

## Setup

1. Clone the repo
```
git clone https://github.com/Kulanthai27/job-tracker-django.git
cd job-tracker-django
```

2. Create and activate a virtual environment
```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Create a PostgreSQL database named `jobtracker_db`

5. Copy `.env.example` to `.env` and fill in your values

6. Run migrations and start the server
```
python manage.py migrate
python manage.py runserver
```

## Live Demo
Coming soon

## Screenshots
Coming soon
