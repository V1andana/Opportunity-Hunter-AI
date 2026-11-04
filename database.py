import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "opportunities.db"


def get_connection():

    return sqlite3.connect(DB_PATH)


def initialize_database():

    with get_connection() as conn:

        # Student profile table

        conn.execute("""
            CREATE TABLE IF NOT EXISTS student_profiles (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                name TEXT NOT NULL,

                degree TEXT NOT NULL,

                year TEXT NOT NULL,

                skills TEXT NOT NULL,

                interests TEXT NOT NULL,

                location TEXT

            )
        """)

        # Opportunities table

        conn.execute("""
            CREATE TABLE IF NOT EXISTS opportunities (

                id TEXT PRIMARY KEY,

                title TEXT,

                category TEXT,

                description TEXT,

                skills TEXT,

                eligibility TEXT,

                location TEXT,

                deadline TEXT,

                url TEXT,

                source TEXT

            )
        """)

        # Application tracker table

        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                opportunity_id TEXT UNIQUE,

                title TEXT,

                deadline TEXT,

                url TEXT,

                status TEXT DEFAULT 'Saved'

            )
        """)


def save_profile(profile):

    with get_connection() as conn:

        existing = conn.execute(
            "SELECT id FROM student_profiles LIMIT 1"
        ).fetchone()

        values = (
            profile["name"],
            profile["degree"],
            profile["year"],
            profile["skills"],
            ", ".join(profile["interests"]),
            profile["location"]
        )

        if existing:

            conn.execute("""
                UPDATE student_profiles

                SET name=?,
                    degree=?,
                    year=?,
                    skills=?,
                    interests=?,
                    location=?

                WHERE id=?
            """, values + (existing[0],))

        else:

            conn.execute("""
                INSERT INTO student_profiles
                (name, degree, year, skills, interests, location)

                VALUES (?, ?, ?, ?, ?, ?)
            """, values)


def load_profile():

    with get_connection() as conn:

        row = conn.execute("""
            SELECT name, degree, year, skills, interests, location

            FROM student_profiles

            ORDER BY id DESC

            LIMIT 1
        """).fetchone()

    if not row:
        return None

    return {

        "name": row[0],

        "degree": row[1],

        "year": row[2],

        "skills": row[3],

        "interests": [
            item.strip()
            for item in row[4].split(",")
            if item.strip()
        ],

        "location": row[5] or ""

    }


def save_opportunities(opportunities):

    with get_connection() as conn:

        for item in opportunities:

            conn.execute("""
                INSERT OR REPLACE INTO opportunities

                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

            """, (

                str(item["id"]),

                item["title"],

                item["category"],

                item["description"],

                ", ".join(item.get("skills", [])),

                item.get("eligibility", "Not specified"),

                item.get("location", "Not specified"),

                item.get("deadline", ""),

                item["url"],

                item.get("source", "Unknown")

            ))


def load_opportunities():

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT * FROM opportunities
        """).fetchall()

    results = []

    for row in rows:

        results.append({

            "id": row[0],

            "title": row[1],

            "category": row[2],

            "description": row[3],

            "skills": [
                x.strip()
                for x in row[4].split(",")
                if x.strip()
            ],

            "eligibility": row[5],

            "location": row[6],

            "deadline": row[7],

            "url": row[8],

            "source": row[9]

        })

    return results


def save_application(opportunity):
    with get_connection() as conn:

        conn.execute("""
            INSERT INTO applications
            (opportunity_id, title, deadline, url, status)

            VALUES (?, ?, ?, ?, 'Saved')

            ON CONFLICT(opportunity_id) DO NOTHING

        """, (

            str(opportunity["id"]),

            opportunity.get("title", "Untitled Opportunity"),

            opportunity.get("deadline", ""),

            opportunity.get("url", "")

        ))


def load_applications():

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT opportunity_id, title, deadline, url, status

            FROM applications

            ORDER BY
                CASE
                    WHEN deadline IS NULL OR deadline = '' THEN 1
                    ELSE 0
                END,
                deadline
        """).fetchall()

    applications = []

    for row in rows:

        applications.append({

            "opportunity_id": row[0],

            "title": row[1],

            "deadline": row[2] or "",

            "url": row[3] or "",

            "status": row[4] or "Saved"

        })

    return applications


def update_application_status(opportunity_id, status):

    with get_connection() as conn:

        conn.execute("""
            UPDATE applications

            SET status = ?

            WHERE opportunity_id = ?

        """, (status, str(opportunity_id)))


#     with get_connection() as conn:

#         conn.execute("""
#             INSERT INTO applications

#             (opportunity_id, title, deadline, url, status)

#             VALUES (?, ?, ?, ?, 'Saved')

#             ON CONFLICT(opportunity_id) DO NOTHING

#         """, (

#             str(opportunity["id"]),

#             opportunity["title"],

#             opportunity["deadline"],

#             opportunity["url"]

#         ))


# def load_applications():

#     with get_connection() as conn:

#         rows = conn.execute("""
#             SELECT opportunity_id, title, deadline, url, status

#             FROM applications

#             ORDER BY deadline
#         """).fetchall()

#     return [

#         {

#             "id": row[0],

#             "title": row[1],

#             "deadline": row[2],

#             "url": row[3],

#             "status": row[4]

#         }

#         for row in rows

#     ]


# def update_application_status(opportunity_id, status):

#     with get_connection() as conn:

#         conn.execute("""

#             UPDATE applications

#             SET status=?

#             WHERE opportunity_id=?

#         """, (status, str(opportunity_id)))