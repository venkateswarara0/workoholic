from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from database.db import get_connection
from utils.decorators import login_required
import os
from werkzeug.utils import secure_filename

uploads_bp = Blueprint("uploads", __name__, url_prefix="/uploads")

UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "pdf", "mp4", "mp3", "txt"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@uploads_bp.route("/", methods=["GET", "POST"])
@login_required
def uploads():
    conn = get_connection()
    cursor = conn.cursor()
    user_id = session["user_id"]

    if request.method == "POST":
        title = request.form["title"]
        domain = request.form["domain"]
        description = request.form["description"]

        file = request.files.get("file")
        filename = None

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)

            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            file_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(file_path)

        cursor.execute("""
            INSERT INTO uploads (user_id, title, domain, description, file_name)
            VALUES (%s, %s, %s, %s, %s)
        """, (user_id, title, domain, description, filename))

        conn.commit()
        flash("Upload successful", "success")
        return redirect(url_for("uploads.uploads"))

    cursor.execute("""
        SELECT id, title, domain, description, file_name
        FROM uploads
        WHERE user_id = %s
        ORDER BY id DESC
    """, (user_id,))

    uploads = cursor.fetchall()
    conn.close()

    return render_template("uploads.html", uploads=uploads)