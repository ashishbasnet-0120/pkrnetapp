# User Manager (Django + PostgreSQL)

## Setup
1. Create the database:  `psql -U postgres -c "CREATE DATABASE user_manager;"`
2. Create a virtual environment:  `python -m venv venv`
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
3. Install:  `pip install -r requirements.txt`
4. Set your PostgreSQL password if it is not `postgres`:
   - Windows (PowerShell): `$env:DB_PASSWORD="yourpassword"`
   - Linux/Mac: `export DB_PASSWORD=yourpassword`
5. `python manage.py migrate`
6. `python manage.py createsuperuser`  (your login for the app)
7. `python manage.py runserver`

App: http://127.0.0.1:8000/  |  Admin: http://127.0.0.1:8000/admin/

Run tests: `python manage.py test`

## Fields (table `accounts`)
| Field | Type | Notes |
|---|---|---|
| name | varchar(100) | |
| username | varchar(254) | unique, must be @gmail.com |
| password | varchar(128) | hash only |
| quota | integer | 0 or more |
| domain | varchar(255) | |
| isadmin | smallint | 0 = no, 1 = yes |
| active | smallint | 0 = passive, 1 = active |

`isadmin` and `active` are stored data. These accounts do not log in to this app;
if you add such a login, check `active == 1` there.
