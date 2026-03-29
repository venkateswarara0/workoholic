from flask import Flask
from config import Config

from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.apps_routes import apps_bp
from routes.courses_routes import courses_bp
from routes.goals_routes import goals_bp
from routes.tracker_routes import tracker_bp
from routes.income_routes import income_bp
from routes.health_routes import health_bp
from routes.routine_routes import routine_bp
from routes.uploads_routes import uploads_bp
from routes.review_routes import review_bp
from routes.reports_routes import reports_bp
from routes.ai_routes import ai_bp

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(apps_bp)
app.register_blueprint(courses_bp)
app.register_blueprint(goals_bp)
app.register_blueprint(tracker_bp)
app.register_blueprint(income_bp)
app.register_blueprint(health_bp)
app.register_blueprint(routine_bp)
app.register_blueprint(uploads_bp)
app.register_blueprint(review_bp)
app.register_blueprint(reports_bp)
app.register_blueprint(ai_bp)

if __name__ == "__main__":
    app.run(debug=True)