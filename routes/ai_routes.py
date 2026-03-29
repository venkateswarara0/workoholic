from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from database.db import get_connection
from utils.decorators import login_required
from services.groq_service import ask_groq
from services.ai_review_service import generate_ai_review

ai_bp = Blueprint("ai", __name__, url_prefix="/ai")


def format_ai_output(text):
    if not text:
        return []

    sections = []
    current_title = "AI Suggestion"
    current_points = []

    for raw_line in text.splitlines():
        line = raw_line.strip()

        if not line:
            continue

        if line.startswith("###"):
            if current_points:
                sections.append({
                    "title": current_title,
                    "points": current_points
                })
            current_title = line.replace("###", "").strip()
            current_points = []
        else:
            current_points.append(line)

    if current_points:
        sections.append({
            "title": current_title,
            "points": current_points
        })

    return sections


def extract_tasks_from_sections(ai_sections):
    tasks = []

    for section in ai_sections:
        section_title = section["title"]

        for point in section["points"]:
            clean_point = point.strip()

            if not clean_point:
                continue

            if clean_point.startswith("- "):
                clean_point = clean_point[2:]
            elif clean_point.startswith("* "):
                clean_point = clean_point[2:]

            if len(clean_point) > 3 and clean_point[0].isdigit() and clean_point[1:3] == ". ":
                clean_point = clean_point[3:]

            tasks.append({
                "title": clean_point,
                "domain": f"AI Plan - {section_title}"
            })

    return tasks


@ai_bp.route("/", methods=["GET", "POST"])
@login_required
def ai_dashboard():
    ai_output = None
    ai_sections = []

    if request.method == "POST":
        action = request.form.get("action")

        if action == "generate_plan":
            prompt = """
Suggest a powerful daily plan for a student/freelancer who wants to:
- improve skills
- track productivity
- gain weight from 45 kg to 60 kg
- increase daily income

Format the response like this:
### Morning Routine
- task 1
- task 2

### Productivity and Work
- task 1
- task 2

### Health and Weight Gain
- task 1
- task 2

### Income Growth
- task 1
- task 2

### Evening Review
- task 1
- task 2

### Extra Suggestions
- task 1
- task 2

Keep every task short, practical, and actionable.
"""
            ai_output = ask_groq(prompt)
            ai_sections = format_ai_output(ai_output)
            session["last_ai_output"] = ai_output

        elif action == "motivation":
            prompt = """
Give a short powerful motivation message for someone working on:
- skills
- productivity
- income growth
- health improvement

Keep it practical and motivating.
"""
            ai_output = ask_groq(prompt)
            ai_sections = format_ai_output(ai_output)
            session["last_ai_output"] = ai_output

        elif action == "goal_suggestions":
            prompt = """
Suggest practical goals for someone who wants to:
- improve productivity
- increase daily income
- gain weight from 45kg to 60kg
- improve freelancing and coding skills

Use headings and short bullet-style suggestions.
"""
            ai_output = ask_groq(prompt)
            ai_sections = format_ai_output(ai_output)
            session["last_ai_output"] = ai_output

        elif action == "save_tasks":
            stored_output = session.get("last_ai_output")

            if not stored_output:
                flash("Generate an AI plan first.", "danger")
                return redirect(url_for("ai.ai_dashboard"))

            ai_sections = format_ai_output(stored_output)
            tasks = extract_tasks_from_sections(ai_sections)

            if not tasks:
                flash("No tasks found in AI output.", "danger")
                return redirect(url_for("ai.ai_dashboard"))

            conn = get_connection()
            cursor = conn.cursor()
            user_id = session["user_id"]

            for task in tasks:
                cursor.execute("""
                    INSERT INTO tasks (user_id, title, domain, status)
                    VALUES (%s, %s, %s, %s)
                """, (user_id, task["title"], task["domain"], "pending"))

            conn.commit()
            conn.close()

            flash(f"{len(tasks)} AI tasks added to your tracker.", "success")
            return redirect(url_for("tracker.tracker"))

    if not ai_output and session.get("last_ai_output"):
        ai_output = session.get("last_ai_output")
        ai_sections = format_ai_output(ai_output)

    return render_template("ai.html", ai_output=ai_output, ai_sections=ai_sections)


@ai_bp.route("/review/<int:upload_id>")
@login_required
def ai_review(upload_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT title, domain, description
        FROM uploads
        WHERE id = %s
    """, (upload_id,))
    row = cursor.fetchone()

    if not row:
        conn.close()
        flash("Upload not found.", "danger")
        return redirect(url_for("uploads.uploads"))

    title = row[0]
    domain = row[1]
    description = row[2] if row[2] else ""

    ai_text = generate_ai_review(title, domain, description)

    cursor.execute("""
        INSERT INTO reviews (upload_id, review_text, review_status)
        VALUES (%s, %s, %s)
    """, (upload_id, ai_text, "ai-reviewed"))

    conn.commit()
    conn.close()

    flash("AI review added successfully.", "success")
    return redirect(url_for("review.review"))