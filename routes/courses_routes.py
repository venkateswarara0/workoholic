from flask import Blueprint, render_template
from database.db import get_connection
from utils.decorators import login_required

courses_bp = Blueprint("courses", __name__, url_prefix="/courses")

@courses_bp.route("/")
@login_required
def courses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, course_name, category, description
        FROM courses
        ORDER BY id ASC
    """)
    courses_data = cursor.fetchall()

    conn.close()
    return render_template("courses.html", courses=courses_data)