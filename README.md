# Clinic Appointment Manager API

RESTful CRUD API built with **Django 5.2**, **Django REST Framework**, and **MySQL** for managing clinic appointments.

## Tech Stack
- Python 3.11, Django 5.2 LTS, Django REST Framework 3.18
- MySQL (deployed on Railway) with SQLite fallback for local development
- Gunicorn + WhiteNoise

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/appointments/` | List all appointments |
| `POST` | `/api/appointments/` | Create a new appointment |
| `GET` | `/api/appointments/{id}/` | Retrieve a single appointment |
| `PUT` / `PATCH` | `/api/appointments/{id}/` | Update an appointment |
| `DELETE` | `/api/appointments/{id}/` | Delete an appointment |

### Filtering & Search
- Filter by status: `/api/appointments/?status=scheduled` (`scheduled`, `completed`, `cancelled`)
- Search by patient, doctor, or department: `/api/appointments/?search=cardiology`

## Local Setup
1. Create and activate a virtual environment, then install dependencies:
   `pip install -r requirements.txt`
2. Run migrations:
   `python manage.py migrate`
3. Start the server (with `DEBUG=True`):
   `python manage.py runserver`
