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

        cursor.execute("""
            INSERT INTO income_entries (user_id, amount, source)
            VALUES (%s, %s, %s)
        """, (user_id, amount, source))
        conn.commit()

    cursor.execute("""
        SELECT amount, source, created_at
        FROM income_entries
        WHERE user_id = %s
        ORDER BY id DESC
    """, (user_id,))

    incomes = cursor.fetchall()
    conn.close()

    return render_template("income.html", incomes=incomes)