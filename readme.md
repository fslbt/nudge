<div align="center">
  <img src="assets/nudge-logo.png" alt="Nudge Logo" width="400">

  <h1>Nudge</h1>
  <p>A little nudge to get things done.</p>
</div>

# Nudge 

A task management REST API built with Python and Django. The project focuses on backend engineering concepts: REST API development, authentication, authorization, database operations and API documentation.

**Status:** under active development.

## Features

- User registration and login
- JWT-based authentication
- Login rate limiting using Django's cache
- Authenticated user profile
- Create, list and retrieve tasks
- Update task completion status
- Delete one task or all of your tasks
- Interactive API documentation with Swagger UI

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend web framework |
| Django ORM | Database operations |
| SQLite | Database |
| PyJWT | JWT generation and verification |
| OpenAPI 3.0 | API specification |
| Swagger UI | Interactive API documentation |

## Architecture

```mermaid
flowchart TD
    Client["API Client"] --> Router["URL Router"]

    subgraph Django["Django Application"]
        Router --> AuthViews["Signup and Login Views"]
        Router --> UserViews["Profile and Todo Views"]
        AuthViews -->|login| Cache["Rate Limiting (Cache)"]
        UserViews --> Auth["JWT Authentication"]
        AuthViews --> ORM["Django ORM"]
        UserViews --> ORM
        Auth --> ORM
    end

    ORM --> DB[("SQLite")]
```

## Project Structure

```text
nudge-api/
├── api_docs/
│   └── openapi.yaml
├── mysite/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── polls/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── templates/
│   │   └── polls/
│   │       └── swagger.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## API Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/polls/signup/` | Register a new user | No |
| POST | `/polls/login/` | Log in and receive a JWT | No |
| GET | `/polls/profile/` | Get your profile | Yes |
| POST | `/polls/create_todo/` | Create a task | Yes |
| GET | `/polls/list_todo/` | List your tasks | Yes |
| GET | `/polls/get_todo/<id>/` | Get one task | Yes |
| PUT | `/polls/update_todo/<id>/` | Update completion status | Yes |
| DELETE | `/polls/del_todo/<id>/` | Delete one task | Yes |
| DELETE | `/polls/del_todoall/` | Delete all your tasks | Yes |

## Authentication

After a successful login, the API returns a JSON Web Token containing the user's ID and an expiry time. Send it with every protected request:

```http
Authorization: Bearer <your_token>
```

The application verifies the token and identifies the user before allowing access. Users can only access and manage their own tasks.

## API Documentation

The OpenAPI specification is in `api_docs/openapi.yaml`. Swagger UI lets you explore the endpoints, request parameters and expected responses.

Swagger UI address: `http://127.0.0.1:8000/YOUR_SWAGGER_PATH/`

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/fslbt/nudge
   cd nudge-api
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate    # Windows: .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/`.

## Roadmap

- [ ] Improve JWT error handling and authentication security
- [ ] Add automated tests with pytest
- [ ] Add task priorities and due dates
- [ ] Add filtering, pagination and search
- [ ] Add task categories
- [ ] Add PostgreSQL support
- [ ] Add Docker support
- [x] Set up a CI/CD pipeline


