from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database.db import get_connection
from utils.decorators import login_required

review_bp = Blueprint("review", __name__, url_prefix="/review")

@review_bp.route("/", methods=["GET", "POST"])
@login_required
def review():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        upload_id = request.form["upload_id"]
        review_text = request.form["review_text"]
        review_status = request.form["review_status"]

        cursor.execute("""
            INSERT INTO reviews (upload_id, review_text, review_status)
            VALUES (%s, %s, %s)
        """, (upload_id, review_text, review_status))
        conn.commit()
        flash("Review added successfully.", "success")
        return redirect(url_for("review.review"))

    cursor.execute("""
        SELECT
            u.id,
            u.title,
            u.domain,
            u.description,
            u.file_name,
            u.uploaded_at,
            r.review_text,
            r.review_status
        FROM uploads u
        LEFT JOIN reviews r ON u.id = r.upload_id
        WHERE u.user_id = %s
        ORDER BY u.id DESC
    """, (user_id,))
    review_data = cursor.fetchall()

    conn.close()
    return render_template("review.html", reviews=review_data)