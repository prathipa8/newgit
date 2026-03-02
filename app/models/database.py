import json
import sqlite3
from datetime import datetime

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    app.teardown_appcontext(close_db)

    with app.app_context():
        db = get_db()
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                education_level TEXT NOT NULL,
                cgpa REAL NOT NULL,
                preferred_domain TEXT,
                skills TEXT NOT NULL,
                project_interest TEXT,
                cluster_name TEXT NOT NULL,
                alignment_score REAL NOT NULL,
                skill_gaps TEXT NOT NULL,
                recommendations TEXT NOT NULL,
                roadmap TEXT NOT NULL,
                internship_domains TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        db.commit()


def save_student_profile(payload, insights):
    db = get_db()
    db.execute(
        """
        INSERT INTO student_profiles (
            name, email, education_level, cgpa, preferred_domain, skills,
            project_interest, cluster_name, alignment_score, skill_gaps,
            recommendations, roadmap, internship_domains, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            payload["name"],
            payload["email"],
            payload["education_level"],
            float(payload["cgpa"]),
            payload.get("preferred_domain", ""),
            json.dumps(payload["skills"]),
            payload.get("project_interest", ""),
            insights["cluster_name"],
            insights["alignment_score"],
            json.dumps(insights["skill_gaps"]),
            json.dumps(insights["recommendations"]),
            json.dumps(insights["roadmap"]),
            json.dumps(insights["internship_domains"]),
            datetime.utcnow().isoformat(timespec="seconds"),
        ),
    )
    db.commit()


def fetch_all_profiles():
    rows = get_db().execute(
        "SELECT * FROM student_profiles ORDER BY datetime(created_at) DESC"
    ).fetchall()

    profiles = []
    for row in rows:
        profiles.append(
            {
                "id": row["id"],
                "name": row["name"],
                "email": row["email"],
                "education_level": row["education_level"],
                "cgpa": row["cgpa"],
                "preferred_domain": row["preferred_domain"],
                "skills": json.loads(row["skills"]),
                "project_interest": row["project_interest"],
                "cluster_name": row["cluster_name"],
                "alignment_score": row["alignment_score"],
                "skill_gaps": json.loads(row["skill_gaps"]),
                "recommendations": json.loads(row["recommendations"]),
                "roadmap": json.loads(row["roadmap"]),
                "internship_domains": json.loads(row["internship_domains"]),
                "created_at": row["created_at"],
            }
        )
    return profiles
