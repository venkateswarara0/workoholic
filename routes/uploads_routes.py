import os
from flask import Blueprint, render_template, request, session, current_app, redirect, url_for, flash
from werkzeug.utils import secure_filename
from database.db import get_connection
from utils.decorators import login_required

uploads_bp = Blueprint("uploads", __name__, url_prefix="/uploads")

ALLOWED_EXTENSIONS = {"pdf", "doc", "docx", "txt", "jpg", "jpeg", "png", "zip", "mp4"}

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

        if not file or file.filename == "":
            flash("Please choose a file.", "danger")
            return redirect(url_for("uploads.uploads"))

        if not allowed_file(file.filename):
            flash("Invalid file type.", "danger")
            return redirect(url_for("uploads.uploads"))

        filename = secure_filename(file.filename)
        upload_folder = current_app.config["UPLOAD_FOLDER"]

        os.makedirs(upload_folder, exist_ok=True)
        file.save(os.path.join(upload_folder, filename))

        cursor.execute("""
            INSERT INTO uploads (user_id, title, domain, description, file_name)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, title, domain, description, filename))
        conn.commit()
        flash("Work uploaded successfully.", "success")

    cursor.execute("""
        SELECT id, title, domain, description, file_name, uploaded_at
        FROM uploads
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    uploads_list = cursor.fetchall()

    conn.close()
    return render_template("uploads.html", uploads=uploads_list)