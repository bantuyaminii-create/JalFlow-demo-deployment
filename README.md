# JalFlow – Water Distribution Management System

**Smart Water. Better Operations.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Visit%20JalFlow-2ea44f?style=for-the-badge)](https://jalflow-demo.onrender.com)

## Live Demo

**Application:** https://jalflow-demo.onrender.com

JalFlow is publicly accessible. You can explore its features using the demonstration accounts below.

### Demo Credentials

All four accounts use the same password.

| Role | Email |
|---|---|
| Manager | manager@jalflow.demo |
| Operator | operator@jalflow.demo |
| Maintenance Employee | maintenance@jalflow.demo |
| Resident | resident@jalflow.demo |

**Shared Password:** `JalFlowDemo2026!`

> **Important:** These are shared demonstration accounts. Please do not enter personal, confidential, or sensitive information.

**Hosting note:** The application uses Render's free web service, which may sleep after inactivity. The first request after inactivity can take approximately 50 seconds or longer.

## Video Demonstration

[Watch the JalFlow Project Demo](https://youtu.be/1N7fBNIiXcE)

## About the Project

JalFlow is a web-based Water Distribution Management System developed using Python and Flask. It provides a centralized platform for managing water distribution operations, monitoring infrastructure, handling resident complaints, coordinating maintenance activities, and tracking operational progress.

The project was initially developed as part of CS50x and subsequently adapted for public deployment using PostgreSQL.

It provides role-based functionality for four types of users:

- Manager
- Operator
- Maintenance Employee
- Resident

## Features

### Resident
- Register and log in.
- Browse available water distribution zones.
- Submit complaints about water supply problems.
- Associate complaints with specific valves.
- View submitted complaints.
- Track complaint progress.

### Manager
- Create, edit, and manage distribution zones.
- Create and manage valves.
- Review and verify resident complaints.
- Assign complaints to employees.
- Create and manage water supply schedules.
- Manage employee accounts and account status.
- View application activity logs.

### Operator
- View assigned water supply schedules.
- Access schedule details.
- Start and complete scheduled operations according to scheduling restrictions.
- Record actual start and completion times.
- Report unsuccessful supply operations.
- View operation logs.

### Maintenance Employee
- View assigned maintenance tasks.
- Start inspection activities.
- Record inspection information.
- Update maintenance progress.
- Add repair notes.
- Track task completion.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend application logic |
| Flask | Web application framework |
| PostgreSQL | Production database |
| SQLite | Original academic project database |
| Psycopg | PostgreSQL connectivity |
| HTML5 | Web page structure |
| CSS3 | Styling and layout |
| Bootstrap 5 | Responsive interface components |
| Werkzeug | Password hashing and verification |
| Flask-WTF | CSRF protection |
| Gunicorn | Production WSGI server |
| Render | Application hosting |
| Neon | Managed PostgreSQL hosting |
| Git and GitHub | Version control |

## Application Architecture

- **Frontend:** HTML templates, CSS, and Bootstrap.
- **Backend:** Python and Flask.
- **Database:** PostgreSQL for the deployed application.
- **Authentication:** Session-based authentication with hashed passwords.
- **Authorization:** Role-based access control.
- **Deployment:** Gunicorn running on Render.
- **Database hosting:** Neon PostgreSQL.

The production application connects to PostgreSQL through the `DATABASE_URL` environment variable.

## Database Design

The PostgreSQL database contains nine main tables:

1. `users` – User accounts, roles, and account status.
2. `zones` – Water distribution zones.
3. `valves` – Valve information and status.
4. `schedules` – Planned water supply schedules.
5. `operation_logs` – Records of water distribution operations.
6. `incidents` – Resident complaints and reported incidents.
7. `maintenance_tasks` – Maintenance assignments and progress.
8. `activity_logs` – Important application activities.
9. `resident_profiles` – Resident-specific information.

Foreign key relationships maintain consistency between related records. Parameterized database queries help protect against SQL injection.

## Security

JalFlow incorporates several application security measures:

- Password hashing using Werkzeug.
- Role-based access control.
- Session-based authentication.
- Environment-based secret key configuration.
- Secure session cookie settings in production.
- CSRF protection for form submissions.
- Parameterized database queries.
- Database constraints and foreign key relationships.

## Project Structure

```text
JalFlow/
├── app.py
├── README.md
├── requirements.txt
├── render.yaml
├── schema.sql
├── schema_postgresql.sql
├── database/
│   ├── create_manager.py
│   ├── init_db.py
│   ├── init_postgresql.py
│   ├── seed_demo_data.py
│   └── migration scripts
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── activity_logs.html
    ├── cancelled_schedules.html
    ├── complaint.html
    ├── dashboard.html
    ├── index.html
    ├── login.html
    ├── maintenance_tasks.html
    ├── manager_complaints.html
    ├── manager_employees.html
    ├── my_complaints.html
    ├── operator_operation_logs.html
    ├── operator_schedules.html
    ├── register.html
    ├── schedules.html
    ├── valve_edit.html
    ├── valves.html
    ├── zone_edit.html
    └── zones.html
