from flask import Blueprint, render_template, request, redirect, url_for, session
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
        target_date = request.form["target_date"]

        cursor.execute("""
            INSERT INTO goals (user_id, title, target_date)
            VALUES (?, ?, ?)
        """, (user_id, title, target_date))
        conn.commit()

    cursor.execute("""
        SELECT id, title, target_date, status
        FROM goals
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    goals_list = cursor.fetchall()
    conn.close()

    return render_template("goals.html", goals=goals_list)