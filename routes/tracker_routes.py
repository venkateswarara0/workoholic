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
            VALUES (?, ?, ?, ?)
        """, (user_id, title, domain, "pending"))
        conn.commit()
        flash("Task added successfully.", "success")

    cursor.execute("""
        SELECT id, title, domain, status
        FROM tasks
        WHERE user_id = ?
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
        SELECT status
        FROM tasks
        WHERE id = ? AND user_id = ?
    """, (task_id, user_id))
    row = cursor.fetchone()

    if not row:
        conn.close()
        flash("Task not found.", "danger")
        return redirect(url_for("tracker.tracker"))

    new_status = "completed" if row.status != "completed" else "pending"

    cursor.execute("""
        UPDATE tasks
        SET status = ?
        WHERE id = ? AND user_id = ?
    """, (new_status, task_id, user_id))
    conn.commit()
    conn.close()

    flash(f"Task marked as {new_status}.", "success")
    return redirect(url_for("tracker.tracker"))