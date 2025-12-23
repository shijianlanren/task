# Task Management System (Система управления задачами)

A Django-based task management system with REST API support.

## Features

- **Task Management**: Create, view, edit, and delete tasks
- **Executor Management**: Manage task executors/assignees
- **Comments**: Add comments to tasks
- **Role-based Access Control**:
  - **Managers**: Full access to all features
  - **Executors**: Limited access (view/edit assigned tasks, manage comments)
- **Django REST Framework API**: RESTful API endpoints
- **Django Admin**: Built-in admin interface

## Models

- **Task (Задача)**: title, description, status, priority, executor, due_date
- **Executor (Исполнитель)**: user profile with department and phone
- **Comment (Коментарий)**: comments on tasks

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Set up permission groups:
```bash
python manage.py setup_groups
```

5. Create sample data (optional):
```bash
python manage.py create_sample_data
```

6. Run the development server:
```bash
python manage.py runserver
```

## Test Accounts

After running `create_sample_data`:

| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Superuser |
| manager | manager123 | Manager |
| alice | alice123 | Executor |
| bob | bob123 | Executor |
| charlie | charlie123 | Executor |

## URLs

### Web Interface
- `/` - Task list (home)
- `/login/` - Login page
- `/logout/` - Logout
- `/tasks/` - Task list
- `/tasks/create/` - Create task
- `/tasks/<id>/` - Task detail
- `/tasks/<id>/edit/` - Edit task
- `/tasks/<id>/delete/` - Delete task
- `/executors/` - Executor list
- `/executors/create/` - Create executor
- `/executors/<id>/` - Executor detail
- `/admin/` - Django Admin

### REST API
- `GET/POST /api/tasks/` - List/Create tasks
- `GET/PUT/DELETE /api/tasks/<id>/` - Task detail
- `POST /api/tasks/<id>/add_comment/` - Add comment to task
- `GET/POST /api/executors/` - List/Create executors
- `GET/PUT/DELETE /api/executors/<id>/` - Executor detail
- `GET/POST /api/comments/` - List/Create comments
- `GET/PUT/DELETE /api/comments/<id>/` - Comment detail
- `GET /api/users/` - List users

## Permissions

### Managers
- Create, edit, delete all tasks
- Create, edit, delete executors
- Delete any comments

### Executors
- View only assigned tasks
- Edit assigned tasks (change status)
- Add/delete own comments

### All Users
- View tasks (based on role)
- Add comments to tasks

