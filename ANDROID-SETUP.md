# Android / Termux setup

This starter is configured to use SQLite by default on Android. SQLite is included
with Python, so do not try to install MySQL Server or `mysqlclient` inside Termux.

1. Install Termux from F-Droid: https://f-droid.org/packages/com.termux/
2. In Termux run:

   ```bash
   pkg update && pkg upgrade -y
   pkg install python unzip -y
   ```

3. Download this ZIP to your phone, then extract it into a folder you can access.
   One simple route is to place the ZIP in Downloads, then in Termux run:

   ```bash
   termux-setup-storage
   cd ~/storage/downloads
   unzip rongo_university_portal_starter.zip
   cd rongo_university_portal
   ```

   If you extracted it using a file manager, use `cd` to enter the extracted folder
   instead. Folder names may vary depending on where you extracted it.

4. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

5. Install Android requirements:

   ```bash
   pip install -r requirements-android.txt
   ```

6. Copy `.env.example` to `.env`, then set a new `DJANGO_SECRET_KEY`.
   Keep `DJANGO_DEBUG=True` only for local development. The example email backend
   prints verification and password-reset links in the Termux terminal; this is
   for testing only, not real email delivery.

7. Create the database tables and an administrator:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

8. Start the local server:

   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

9. Open Chrome on the phone and visit:

   `http://127.0.0.1:8000/`

   Registration: `/accounts/register/`
   Login: `/accounts/login/`
   Admin: `/admin/`

Stop the server with Ctrl+C in Termux.

## Important
- This is a local development prototype. It is not connected to Rongo University's
  official student records, email system, or production infrastructure.
- An email suffix check is not proof of enrollment. Before real student use, the
  university ICT team must verify students against an authorized student registry.
- Do not enter real student personal information until the system is securely
  deployed, reviewed, and approved.
- For a production deployment, use HTTPS, a production database such as MySQL,
  real transactional email, backups, rate limiting, and university authorization.
