# Rongo University Student Portal — Django + MySQL starter

This is a starter backend, not a live connection to Rongo University's systems.
It creates a registration/login flow using an institutional email address, email verification,
and Django's secure password-reset flow.

## Requirements
- Python 3.11+
- MySQL 8+
- A mail account/service authorized to send verification and password-reset emails
- Permission to use the `rongouniversity.ac.ke` email domain

## Setup
1. Create a virtual environment and install:
   `pip install -r requirements.txt`
2. Create a MySQL database and user, then copy `.env.example` to `.env`.
3. Set `SECRET_KEY`, database credentials, and real SMTP credentials in `.env`.
4. Run:
   `python manage.py makemigrations accounts`
   `python manage.py migrate`
   `python manage.py createsuperuser`
   `python manage.py runserver`
5. Visit `/accounts/register/`, `/accounts/login/`, and `/accounts/password-reset/`.

Email verification links are sent using Django email settings. For local testing, set
`EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`; links will print in the
server console. Do not use console email backend in production.

## Important production steps
- Have Rongo University ICT authorize the domain and confirm the approved student roster.
- Do not treat an email domain check alone as proof that someone is an enrolled student.
  Add verification against an official student registry or administrator approval.
- Configure HTTPS, secure cookies, allowed hosts, CSRF protection, backups, monitoring,
  rate limiting, and a production WSGI/ASGI server.
- Use a dedicated transactional email provider or authorized university SMTP service.
- Never collect or store real student passwords in spreadsheets or chat.
