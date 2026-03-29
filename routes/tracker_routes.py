from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from database.db import get_connection
from utils.decorators import login_required

tracker_bp = Blueprint("tracker", __name__, url_prefix="/tracker")


@tracker_bp.route("/", methods=["GET", "POST"])
@login_required
def tracker():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        title = request.form["title"]
        domain = request.form["domain"]

        cursor.execute("""
            INSERT INTO tasks (user_id, title, domain, status)
            VALUES (%s, %s, %s, %s)
        """, (user_id, title, domain, "pending"))
        conn.commit()
        flash("Task added", "success")

    cursor.execute("""
        SELECT id, title, domain, status
        FROM tasks
        WHERE user_id = %s
        ORDER BY id DESC
    """, (user_id,))

    tasks = cursor.fetchall()
    conn.close()

    return render_template("tracker.html", tasks=tasks)


@tracker_bp.route("/toggle/<int:task_id>", methods=["POST"])
@login_required
def toggle_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    cursor.execute("""
        SELECT status FROM tasks
        WHERE id = %s AND user_id = %s
    """, (task_id, user_id))

    row = cursor.fetchone()

    if not row:
        conn.close()
        flash("Task not found", "danger")
        return redirect(url_for("tracker.tracker"))

    new_status = "completed" if row[0] != "completed" else "pending"

    cursor.execute("""
        UPDATE tasks
        SET status = %s
        WHERE id = %s AND user_id = %s
    """, (new_status, task_id, user_id))

    conn.commit()
    conn.close()

    flash("Task updated", "success")
    return redirect(url_for("tracker.tracker"))