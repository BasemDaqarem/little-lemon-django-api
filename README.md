# Little Lemon Restaurant API

A Django REST Framework capstone project that serves a responsive restaurant
page and provides authenticated APIs for menu items and table bookings. The
application supports MySQL, token authentication, CRUD operations, validation,
automated tests, and an Insomnia request collection.

## Rubric coverage

- The Django project package is `littlelemon`.
- The application package is named `reastaurant` to match the supplied rubric.
- `INSTALLED_APPS` includes `reastaurant`, `rest_framework`, and `djoser`.
- Template discovery includes `BASE_DIR / "templates"`, with `index.html`
  rendered by the `index` view.
- Django serves static HTML at `http://127.0.0.1:8000/restaurant/`.
- MySQL is configured through environment variables and Docker Compose.
- The data models are named `Menu` and `Booking` and are registered in admin.
- `MenuSerializer` and `BookingSerializer` expose both models through the API.
- `MenuViewSet` and `BookingViewSet` provide complete CRUD behavior.
- `/restaurant/api-token-auth/` invokes DRF's `obtain_auth_token` view.
- Menu APIs implement `GET`, `POST`, `PUT`, `PATCH`, and `DELETE`.
- Booking APIs implement authenticated `GET`, `POST`, `PUT`, `PATCH`, and
  `DELETE`, with records restricted to their owner.
- Djoser provides user registration and token login/logout.
- `test_models.py` and `test_views.py` cover models, static content,
  permissions, authentication, CRUD, data isolation, and validation errors.
- `insomnia/Little-Lemon-API.json` can be imported into Insomnia.

## API endpoints

| Method | Endpoint | Access |
| --- | --- | --- |
| GET | `/restaurant/` | Public HTML page |
| GET | `/restaurant/menu/` | Public |
| GET | `/restaurant/menu/<id>/` | Public |
| POST/PUT/PATCH/DELETE | Menu endpoints | Admin token |
| GET/POST | `/restaurant/booking/tables/` | Authenticated |
| GET/PUT/PATCH/DELETE | `/restaurant/booking/tables/<id>/` | Owner or staff |
| POST | `/auth/users/` | Public registration |
| POST | `/auth/token/login/` | Public token generation |
| POST | `/auth/token/logout/` | Authenticated |
| POST | `/restaurant/api-token-auth/` | Public token generation |

## Quick start with SQLite

SQLite is the no-configuration local fallback used for tests.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata menu
python manage.py createsuperuser
python manage.py runserver
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata menu
python manage.py createsuperuser
python manage.py runserver
```

## Run with MySQL

Docker Desktop provides the simplest reproducible MySQL setup:

```bash
docker compose up --build
```

This starts MySQL 8.4 and Django, runs migrations, and loads sample menu data.
Open `http://127.0.0.1:8000/restaurant/`.

For an existing MySQL server, copy `.env.example` to `.env`, update the
credentials, create the named database, then run:

```bash
python manage.py migrate
python manage.py loaddata menu
python manage.py runserver
```

Never commit the real `.env` file or production credentials.

## Authentication example

Register:

```http
POST /auth/users/
Content-Type: application/json

{
  "username": "reviewer",
  "email": "reviewer@example.com",
  "password": "StrongPass123!",
  "re_password": "StrongPass123!"
}
```

Generate a token:

```http
POST /auth/token/login/
Content-Type: application/json

{
  "username": "reviewer",
  "password": "StrongPass123!"
}
```

Send the returned token with protected requests:

```http
Authorization: Token YOUR_TOKEN
```

## Tests

The test suite uses an isolated SQLite test database by default:

```bash
python manage.py test
```

## Insomnia

1. Import `insomnia/Little-Lemon-API.json`.
2. Run **Register user**, then **Generate auth token**.
3. Paste `auth_token` from the response into the collection environment.
4. Run menu and booking requests. Menu writes require an admin user.
