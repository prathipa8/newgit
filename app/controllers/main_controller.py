from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.models.database import fetch_all_profiles, save_student_profile
from app.services.career_engine import evaluate_student

main_bp = Blueprint("main", __name__)


@main_bp.route("/", methods=["GET", "POST"])
def index():
    insights = None
    payload = None

    if request.method == "POST":
        form = request.form
        skill_entries = [entry.strip() for entry in form.get("skills", "").split(",")]
        payload = {
            "name": form.get("name", "").strip(),
            "email": form.get("email", "").strip(),
            "education_level": form.get("education_level", "").strip(),
            "cgpa": form.get("cgpa", "0").strip(),
            "preferred_domain": form.get("preferred_domain", "").strip(),
            "skills": skill_entries,
            "project_interest": form.get("project_interest", "").strip(),
        }

        if not payload["name"] or not payload["email"] or not payload["education_level"]:
            flash("Please complete all required profile fields.", "danger")
            return render_template("index.html", insights=insights, payload=payload)

        if not payload["skills"] or not any(payload["skills"]):
            flash("Please enter at least one skill.", "danger")
            return render_template("index.html", insights=insights, payload=payload)

        try:
            cgpa = float(payload["cgpa"])
            if cgpa < 0 or cgpa > 10:
                raise ValueError
        except ValueError:
            flash("CGPA must be a valid number between 0 and 10.", "danger")
            return render_template("index.html", insights=insights, payload=payload)

        insights = evaluate_student(payload)
        save_student_profile(payload, insights)
        flash("Profile analyzed and saved successfully.", "success")

    return render_template("index.html", insights=insights, payload=payload)


@main_bp.route("/dashboard")
def dashboard():
    profiles = fetch_all_profiles()
    return render_template("dashboard.html", profiles=profiles)


@main_bp.route("/reset")
def reset():
    return redirect(url_for("main.index"))
