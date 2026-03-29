from flask import Blueprint, render_template, session
from database.db import get_connection
from utils.decorators import login_required

reports_bp = Blueprint("reports", __name__, url_prefix="/reports")

@reports_bp.route("/")
@login_required
def reports():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = %s", (user_id,))
    total_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM goals WHERE user_id = %s", (user_id,))
    total_goals = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM uploads WHERE user_id = %s", (user_id,))
    total_uploads = cursor.fetchone()[0]

    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM income_entries WHERE user_id = %s", (user_id,))
    total_income = cursor.fetchone()[0]

    cursor.execute("""
        SELECT weight
        FROM weight_logs
        WHERE user_id = %s
        ORDER BY created_at DESC, id DESC
        LIMIT 1
    """, (user_id,))
    row = cursor.fetchone()
    latest_weight = row[0] if row else 45

    cursor.execute("""
        SELECT app_name, category, duration_seconds
        FROM app_usage_logs
        WHERE user_id = %s
        ORDER BY id DESC
        LIMIT 5
    """, (user_id,))
    recent_usage = cursor.fetchall()

    conn.close()

    return render_template(
        "reports.html",
        total_tasks=total_tasks,
        total_goals=total_goals,
        total_uploads=total_uploads,
        total_income=total_income,
        latest_weight=latest_weight,
        recent_usage=recent_usage
    )