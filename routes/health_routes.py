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
        notes = request.form["notes"]

        cursor.execute("""
            INSERT INTO weight_logs (user_id, weight, notes)
            VALUES (?, ?, ?)
        """, (user_id, weight, notes))
        conn.commit()

    cursor.execute("""
        SELECT id, weight, log_date, notes
        FROM weight_logs
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    weights = cursor.fetchall()

    conn.close()
    return render_template("health.html", weights=weights, target_weight=60)