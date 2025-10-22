# News Project


1. Create and activate a Python virtual environment (recommended):

python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.\.venv\Scripts\activate  # Windows PowerShell / CMD


2. Install dependencies:

pip install -r requirements.txt
# If there's no requirements.txt, typical deps:
# pip install django pillow django-crispy-forms


3. Set environment variables (example `.env` / export):

SECRET_KEY='replace-with-a-secret'
DJANGO_DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3

If the project uses `django-environ` or similar, ensure `.env` is created in project root.

4. Run migrations and create superuser:

python manage.py migrate
python manage.py createsuperuser


5. Collect static files (if needed) and run devserver:

python manage.py collectstatic 
python manage.py runserver


6. Access the site:
- Django admin: `http://127.0.0.1:8000/admin/`
- App home: `http://127.0.0.1:8000/` (depends on URL config)

## Roles & Permissions (how to use)

This project defines three user roles: **Reader**, **Journalist**, **Editor**.

- **Journalist**
  - Can create and submit articles (a "draft" or "pending" status)
  - Use a `JournalistDashboardView` and `ArticleCreateView`

- **Editor**
  - Can view list of pending articles and approve/reject or edit them
  - Use `EditorDashboardView` and endpoints to change `status` to `PUBLISHED` or `REJECTED`

- **Reader**
  - Can view published articles and subscribe to a newsletter
  - Use a subscription model or simple Email capture



## What I changed

-updated `README.md` (this file)


# 📰 Django News App — Capstone Project

This project is a Django-based news publishing application.  
It supports user authentication, article management, and multiple user roles (e.g. publisher, reader, admin).

---

## ⚙️ Local Setup (using venv)

1. Clone the repo:
   git clone https://github.com/Blackninja-2/news_app.git
   cd news_app
