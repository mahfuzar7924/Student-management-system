# Student Management System

A simple Django application for creating, viewing, updating, and deleting student records. It uses SQLite, so no separate database server is needed.

## Requirements

- Python 3.12 or newer
- pip

## Run locally

From the project directory, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies, create the database tables, and start the development server:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) to manage student records.

The database is created as `db.sqlite3` in the project directory. It is intentionally excluded from Git so each installation starts with its own local database.

## Features

- Add student records with a name, email, age, and department.
- View all students in a responsive directory.
- Edit existing student records.
- Confirm before deleting a student.
- Use Django's built-in admin at `/admin/`.

## Configuration

The application works locally without environment setup. Optional values can be configured through a `.env` file; see `.env.example`. Never commit `.env` or production secrets.

## Tests

Run the application checks and CRUD tests with:

```powershell
python manage.py check
python manage.py test
```