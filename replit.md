# Car Rental Management Web Application

A Django-based car rental system with user registration, booking, payment, and review functionality.

## Architecture

- **Backend:** Python 3.12 + Django 6.0.4
- **Database:** SQLite3 (`car_rental_project/db.sqlite3`)
- **Frontend:** Django templates with custom CSS/JS
- **Static files:** `rental/static/`
- **Media uploads:** `media/car_images/`

## Project Structure

```
car_rental_project/
├── car_rental_project/   # Django project config (settings, urls, wsgi)
├── rental/               # Main app (models, views, forms, templates, static)
│   ├── management/commands/seedcars.py  # Seeds 50+ sample cars
│   └── migrations/
├── media/                # User-uploaded files
└── manage.py
```

## Running the App

The workflow runs:
```
cd car_rental_project && python manage.py runserver 0.0.0.0:5000
```

## Seed Data

To populate sample cars:
```bash
cd car_rental_project && python manage.py seedcars
```

## Key Configuration

- `ALLOWED_HOSTS = ['*']` — allows Replit proxy
- `CSRF_TRUSTED_ORIGINS` — includes Replit dev domain dynamically via `REPLIT_DEV_DOMAIN` env var
- Port: **5000** (required for Replit webview)
