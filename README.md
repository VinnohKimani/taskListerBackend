# TaskLister Backend

TaskLister Backend is the RESTful API service powering the TaskLister application. Built with Flask, Flask-RESTful, and SQLAlchemy, it provides secure user authentication, role-based authorization (users and administrators), and complete task lifecycle management.

---

## Related Repositories

- **Frontend Repository**: [TaskLister Frontend](https://github.com/VinnohKimani/taskListerFrontend) — Single Page Application built with React 19, Vite, Tailwind CSS, and React Router.

---

## Features

- **Authentication & Authorization**:
  - Secure user registration (`/signup`) with email validation and strict password requirements.
  - User login (`/login`) with JWT access tokens managed by Flask-JWT-Extended.
  - Password hashing with Bcrypt.
- **Task Management**:
  - Authenticated CRUD operations (`/tasks`, `/tasks/<task_id>`).
  - Tasks belong to individual users with ownership checks on patch and delete operations.
  - Mark tasks complete/incomplete and edit task descriptions.
- **User & Admin Administration**:
  - Role-based access control (`user` and `admin` roles).
  - Admin endpoints (`/users`, `/users/<user_id>`) to list and delete user accounts.
  - Cascade deletion: deleting a user deletes all associated tasks.
- **Database & Migrations**:
  - SQLAlchemy ORM with Flask-Migrate (Alembic) support for schema versioning.
  - Supports PostgreSQL (production) and SQLite (local development).

---

## Tech Stack

- **Framework**: Flask & Flask-RESTful
- **ORM & Database**: SQLAlchemy, Flask-SQLAlchemy, psycopg2
- **Migrations**: Flask-Migrate / Alembic
- **Authentication**: Flask-JWT-Extended, Flask-Bcrypt
- **Validation**: email-validator
- **Deployment**: Gunicorn, Flask-Cors

---

## Project Structure

```text
taskListerBackend/
├── app.py               # Flask application entry point, configuration & route registrations
├── extensions.py        # Bcrypt extension initialization
├── models.py            # User and Task SQLAlchemy database models
├── requirements.txt     # Python dependency list
├── Pipfile & lock       # Pipenv environment configurations
├── Resources/
│   ├── tasks.py         # Task resource endpoints (GET, POST, PATCH, DELETE)
│   └── users.py         # User authentication & admin management endpoints
└── migrations/          # Alembic database migration scripts
```

---

## API Endpoints

### Authentication & Users
| Method | Endpoint | Access | Description |
|---|---|---|---|
| `POST` | `/signup` | Public | Register a new user (`first_name`, `last_name`, `email`, `password`, optional `role`) |
| `POST` | `/login` | Public | Authenticate credentials and receive a JWT token |
| `GET` | `/users` | Admin Only (JWT) | List all registered users |
| `GET` | `/users/<int:user_id>` | Authenticated (JWT) | Retrieve a specific user's profile |
| `DELETE` | `/users/<int:user_id>` | Admin Only (JWT) | Delete a user account and associated tasks |

### Tasks
| Method | Endpoint | Access | Description |
|---|---|---|---|
| `GET` | `/tasks` | Authenticated (JWT) | List all tasks for the authenticated user |
| `POST` | `/tasks` | Authenticated (JWT) | Create a new task (`task`, optional `completed`) |
| `PATCH` | `/tasks/<int:task_id>` | Owner (JWT) | Update task title and/or completion status |
| `DELETE` | `/tasks/<int:task_id>` | Owner (JWT) | Delete a task |

---

## Getting Started

### Prerequisites

- Python 3.8+
- PostgreSQL or SQLite
- `pip` or `pipenv`

### Installation & Setup

1. Clone the repository and enter the directory:
   ```bash
   git clone git@github.com:VinnohKimani/taskListerBackend.git
   cd taskListerBackend
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   # or with pipenv:
   # pipenv shell
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # or:
   # pipenv install
   ```

4. Configure environment variables in a `.env` file:
   ```env
   DATABASE_URL=sqlite:///instance/taskLister.db
   # Or for PostgreSQL:
   # DATABASE_URL=postgresql://<user>:<password>@localhost:5432/<dbname>
   JWT_SECRET_KEY=your_jwt_secret_key_here
   ```

5. Run database migrations:
   ```bash
   flask db upgrade
   ```

6. Start the development server:
   ```bash
   python app.py
   # or using flask cli:
   # flask run --port=5000
   ```

The API will be accessible at `http://127.0.0.1:5000`.

---

## Connected Frontend

To run the full application with the user interface, refer to the [TaskLister Frontend repository](https://github.com/VinnohKimani/taskListerFrontend).
