# Wedding Planner API (Backend) — Starter

## Quick start (Linux / macOS)

# 1. Clone & create venv
git clone <your-repo-url>
cd wedding-planner-api
python -m venv venv
source venv/bin/activate

# 2. Install
pip install -r requirements.txt

# 3. Create Django project
# If you haven't created 'backend' project yet:
django-admin startproject backend .

# 4. Create apps
python manage.py startapp accounts
python manage.py startapp weddings

# 5. Paste provided files into the project structure:
# - backend/settings.py (replace with provided template)
# - backend/urls.py (replace with provided)
# - accounts/serializers.py, accounts/views.py, accounts/urls.py
# - weddings/models.py, weddings/serializers.py, weddings/permissions.py, weddings/views.py, weddings/urls.py

# 6. Migrate & create superuser
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# 7. Run server
python manage.py runserver

## API endpoints (examples)
POST   /api/auth/register/
POST   /api/auth/token/       (JWT obtain)
POST   /api/auth/token/refresh/
GET    /api/weddings/         (list user's weddings)
POST   /api/weddings/         (create wedding)
GET    /api/weddings/{id}/    (retrieve)
PUT    /api/weddings/{id}/    (update - owner only)
DELETE /api/weddings/{id}/    (delete - owner only)

## Notes
- This project uses Django default User model.
- JWT tokens via djangorestframework-simplejwt are configured in settings.
- Keep `.env` for secrets in production and use Postgres (Heroku/Production).
