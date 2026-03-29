from flask import Blueprint, render_template, session
from database.db import get_connection
from utils.decorators import login_required

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")

@dashboard_bp.route("/")
@login_required
def dashboard():
    conn = get_connection()
    cursor = conn.cursor()

    user_id = session["user_id"]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ?", (user_id,))
    total_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ? AND status = 'completed'", (user_id,))
    completed_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM goals WHERE user_id = ?", (user_id,))
    total_goals = cursor.fetchone()[0]

    cursor.execute("SELECT ISNULL(SUM(amount), 0) FROM income_entries WHERE user_id = ?", (user_id,))
    total_income = cursor.fetchone()[0]

    cursor.execute("""
        SELECT TOP 1 weight
        FROM weight_logs
        WHERE user_id = ?
        ORDER BY log_date DESC, id DESC
    """, (user_id,))
    row = cursor.fetchone()
    current_weight = row[0] if row else 45

    conn.close()

    return render_template(
        "dashboard.html",
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        total_goals=total_goals,
        total_income=total_income,
        current_weight=current_weight
    )