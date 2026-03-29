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
        time_slot = request.form["time_slot"]

        cursor.execute("""
            INSERT INTO daily_routines (user_id, title, time_slot)
            VALUES (?, ?, ?)
        """, (user_id, title, time_slot))
        conn.commit()

    cursor.execute("""
        SELECT id, title, time_slot, status
        FROM daily_routines
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    routines = cursor.fetchall()

    conn.close()
    return render_template("routine.html", routines=routines)