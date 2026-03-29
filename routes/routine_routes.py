from flask import Blueprint, render_template, request, session
from database.db import get_connection
from utils.decorators import login_required

routine_bp = Blueprint("routine", __name__, url_prefix="/routine")


@routine_bp.route("/", methods=["GET", "POST"])
@login_required
def routine():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        title = request.form["title"]

        cursor.execute("""
            INSERT INTO tasks (user_id, title, domain, status)
            VALUES (%s, %s, %s, %s)
        """, (user_id, title, "Routine", "pending"))
        conn.commit()

    cursor.execute("""
        SELECT id, title, status
        FROM tasks
        WHERE user_id = %s AND domain = %s
        ORDER BY id DESC
    """, (user_id, "Routine"))

    routines = cursor.fetchall()
    conn.close()

    return render_template("routine.html", routines=routines)