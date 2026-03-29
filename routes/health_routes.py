from flask import Blueprint, render_template, request, session
from database.db import get_connection
from utils.decorators import login_required

health_bp = Blueprint("health", __name__, url_prefix="/health")


@health_bp.route("/", methods=["GET", "POST"])
@login_required
def health():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        weight = request.form["weight"]

        cursor.execute("""
            INSERT INTO weight_logs (user_id, weight)
            VALUES (%s, %s)
        """, (user_id, weight))
        conn.commit()

    cursor.execute("""
        SELECT weight, created_at
        FROM weight_logs
        WHERE user_id = %s
        ORDER BY id DESC
    """, (user_id,))

    logs = cursor.fetchall()
    conn.close()

    return render_template("health.html", logs=logs)