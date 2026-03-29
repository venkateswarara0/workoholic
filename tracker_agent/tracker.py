import time
import pygetwindow as gw
from database.db import get_connection
from services.productivity_service import classify_app
from tracker_agent.tracker_config import TRACKED_USER_ID, INTERVAL_SECONDS

def get_active_window_title():
    try:
        active_window = gw.getActiveWindow()
        if active_window:
            return active_window.title
    except Exception:
        pass
    return "Unknown Window"

def get_app_name(window_title):
    if not window_title:
        return "Unknown App"

    parts = window_title.split(" - ")
    return parts[-1].strip() if parts else window_title

def log_usage():
    last_title = None
    start_time = time.time()

    while True:
        current_title = get_active_window_title()

        if current_title != last_title and last_title is not None:
            duration = int(time.time() - start_time)
            app_name = get_app_name(last_title)
            category = classify_app(last_title)

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO app_usage_logs (user_id, app_name, window_title, category, duration_seconds)
                VALUES (?, ?, ?, ?, ?)
            """, (TRACKED_USER_ID, app_name, last_title, category, duration))
            conn.commit()
            conn.close()

            print(f"Logged: {app_name} | {category} | {duration}s")

            start_time = time.time()

        elif last_title is None:
            start_time = time.time()

        last_title = current_title
        time.sleep(INTERVAL_SECONDS)

if __name__ == "__main__":
    print("Tracker started...")
    log_usage()