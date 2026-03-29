from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from database.db import get_connection
from utils.decorators import login_required

goals_bp = Blueprint("goals", __name__, url_prefix="/goals")


@goals_bp.route("/", methods=["GET", "POST"])
@login_required
def goals():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        title = request.form["title"]

        cursor.execute("""
            INSERT INTO goals (user_id, title, status)
            VALUES (%s, %s, %s)
        """, (user_id, title, "pending"))
        conn.commit()

    cursor.execute("""
        SELECT id, title, status
        FROM goals
        WHERE user_id = %s
        ORDER BY id DESC
    """, (user_id,))

    goals = cursor.fetchall()
    conn.close()

    return render_template("goals.html", goals=goals)