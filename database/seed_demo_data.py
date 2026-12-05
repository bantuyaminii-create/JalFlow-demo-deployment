import os
from datetime import date, timedelta
from pathlib import Path

import psycopg
from werkzeug.security import generate_password_hash


# Find the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_URL = os.environ.get("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL environment variable is not configured."
    )


# Public demonstration credentials.
# These accounts must contain fictional data only.
DEMO_PASSWORD = "JalFlowDemo2026!"

with psycopg.connect(DATABASE_URL) as connection:

    # Only seed an empty database.
    existing_users = connection.execute(
        "SELECT EXISTS (SELECT 1 FROM users)"
    ).fetchone()[0]

    if existing_users:
        raise RuntimeError(
            "The users table is not empty. "
            "Demo seeding was stopped to protect existing data."
        )

    # Create demo users.
    users = {}

    demo_accounts = [
        ("Demo Manager", "manager@jalflow.demo", "manager"),
        ("Demo Operator", "operator@jalflow.demo", "operator"),
        ("Demo Maintenance", "maintenance@jalflow.demo", "maintenance"),
        ("Demo Resident", "resident@jalflow.demo", "resident"),
    ]

    for name, email, role in demo_accounts:
        row = connection.execute(
            """
            INSERT INTO users (name, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
            RETURNING id
            """,
            (
                name,
                email,
                generate_password_hash(DEMO_PASSWORD),
                role,
            ),
        ).fetchone()

        users[role] = row[0]

    manager_id = users["manager"]
    operator_id = users["operator"]
    maintenance_id = users["maintenance"]
    resident_id = users["resident"]

    # Create sample zones.
    zone_ids = {}

    for name, description in [
        (
            "North Zone",
            "Residential water distribution area in the northern sector.",
        ),
        (
            "South Zone",
            "Residential water distribution area in the southern sector.",
        ),
    ]:
        row = connection.execute(
            """
            INSERT INTO zones (name, description, created_by)
            VALUES (%s, %s, %s)
            RETURNING id
            """,
            (name, description, manager_id),
        ).fetchone()

        zone_ids[name] = row[0]

    north_zone = zone_ids["North Zone"]
    south_zone = zone_ids["South Zone"]

    # Create sample valves.
    valve_ids = {}

    sample_valves = [
        (
            north_zone,
            "NZ-V001",
            "North Main Junction",
            "Main",
            "Primary distribution valve.",
        ),
        (
            north_zone,
            "NZ-V002",
            "North Residential Block",
            "Branch",
            "Supplies the residential block.",
        ),
        (
            south_zone,
            "SZ-V001",
            "South Main Junction",
            "Main",
            "Primary distribution valve.",
        ),
    ]

    for zone_id, code, location, valve_type, notes in sample_valves:
        row = connection.execute(
            """
            INSERT INTO valves (
                zone_id, valve_code, location, valve_type, notes
            )
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id
            """,
            (zone_id, code, location, valve_type, notes),
        ).fetchone()

        valve_ids[code] = row[0]

    # Create one completed and one upcoming schedule.
    yesterday = date.today() - timedelta(days=1)
    tomorrow = date.today() + timedelta(days=1)

    completed_schedule = connection.execute(
        """
        INSERT INTO schedules (
            zone_id, assigned_operator_id,
            scheduled_date, start_time, end_time,
            status, notes, actual_start_at, actual_completed_at
        )
        VALUES (
            %s, %s, %s, %s, %s,
            'completed', %s, %s, %s
        )
        RETURNING id
        """,
        (
            north_zone,
            operator_id,
            yesterday,
            "08:00",
            "10:00",
            "Completed routine morning water supply.",
            "2026-12-04 08:00:00",
            "2026-12-04 10:00:00",
        ),
    ).fetchone()[0]

    upcoming_schedule = connection.execute(
        """
        INSERT INTO schedules (
            zone_id, assigned_operator_id,
            scheduled_date, start_time, end_time,
            status, notes
        )
        VALUES (%s, %s, %s, %s, %s, 'planned', %s)
        RETURNING id
        """,
        (
            south_zone,
            operator_id,
            tomorrow,
            "07:00",
            "09:00",
            "Scheduled morning water supply.",
        ),
    ).fetchone()[0]

    # Add operation history.
    connection.execute(
        """
        INSERT INTO operation_logs (
            schedule_id, valve_id, operator_id, action, notes
        )
        VALUES
            (%s, %s, %s, 'valve_opened', %s),
            (%s, %s, %s, 'inspection', %s),
            (%s, %s, %s, 'valve_closed', %s)
        """,
        (
            completed_schedule,
            valve_ids["NZ-V001"],
            operator_id,
            "Main valve opened for scheduled supply.",
            completed_schedule,
            valve_ids["NZ-V002"],
            operator_id,
            "Secondary valve inspected.",
            completed_schedule,
            valve_ids["NZ-V001"],
            operator_id,
            "Main valve closed after scheduled supply.",
        ),
    )

    # Create a resident-reported incident.
    incident_id = connection.execute(
        """
        INSERT INTO incidents (
            zone_id, valve_id, reported_by,
            incident_type, description, severity, status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id
        """,
        (
            north_zone,
            valve_ids["NZ-V002"],
            resident_id,
            "Low water pressure",
            "Residents reported lower-than-usual water pressure.",
            "medium",
            "assigned",
        ),
    ).fetchone()[0]

    # Assign the incident to the maintenance user.
    connection.execute(
        """
        INSERT INTO maintenance_tasks (
            incident_id, assigned_to, assigned_by,
            status, inspection_notes
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            incident_id,
            maintenance_id,
            manager_id,
            "assigned",
            "Inspect the affected valve and check the supply line.",
        ),
    )

    # Create the resident profile.
    connection.execute(
        """
        INSERT INTO resident_profiles (
            user_id, zone_id, address, verification_status,
            verified_by, verified_at
        )
        VALUES (%s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
        """,
        (
            resident_id,
            north_zone,
            "Demo House 12, North Zone",
            "active",
            manager_id,
        ),
    )

    # Add sample activity history.
    activity_entries = [
        (
            manager_id,
            "Created demonstration zones",
            "zone",
            north_zone,
            "North Zone created for demonstration.",
        ),
        (
            operator_id,
            "Completed a supply schedule",
            "schedule",
            completed_schedule,
            "Completed the North Zone morning supply.",
        ),
        (
            resident_id,
            "Reported a water supply incident",
            "incident",
            incident_id,
            "Reported low water pressure in North Zone.",
        ),
        (
            manager_id,
            "Assigned a maintenance task",
            "maintenance_task",
            incident_id,
            "Assigned the reported incident to maintenance.",
        ),
    ]

    for actor_id, action, entity_type, entity_id, details in activity_entries:
        connection.execute(
            """
            INSERT INTO activity_logs (
                actor_user_id, action, entity_type, entity_id, details
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (actor_id, action, entity_type, entity_id, details),
        )


print("JalFlow demonstration data created successfully!")
print("\nDemo accounts:")
for name, email, role in demo_accounts:
    print(f"- {role.title()}: {email}")

print("\nShared demonstration password:", DEMO_PASSWORD)
print("\nCreated:")
print("- 4 demonstration users")
print("- 2 zones")
print("- 3 valves")
print("- 2 supply schedules")
print("- 3 operation logs")
print("- 1 incident")
print("- 1 maintenance task")
print("- 1 resident profile")
print("- 4 activity log entries")