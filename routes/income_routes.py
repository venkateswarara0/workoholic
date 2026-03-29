from flask import Blueprint, render_template, request, session
from database.db import get_connection
from utils.decorators import login_required

income_bp = Blueprint("income", __name__, url_prefix="/income")

@income_bp.route("/", methods=["GET", "POST"])
@login_required
def income():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        amount = request.form["amount"]
        source = request.form["source"]
        notes = request.form["notes"]

        cursor.execute("""
            INSERT INTO income_entries (user_id, amount, source, notes)
            VALUES (?, ?, ?, ?)
        """, (user_id, amount, source, notes))
        conn.commit()

    cursor.execute("""
        SELECT id, amount, source, entry_date, notes
        FROM income_entries
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    incomes = cursor.fetchall()

    conn.close()
    return render_template("income.html", incomes=incomes)