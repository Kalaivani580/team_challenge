# app.py
from flask import Flask
from flask_cors import CORS

# Import route blueprints
from routes.dashboard import dashboard_bp
from routes.project_details import project_details_bp
from routes.task_manager import task_manager_bp
from routes.reports import reports_bp
from routes.settings import settings_bp

app = Flask(__name__)
CORS(app)

# Register Blueprints
app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
app.register_blueprint(project_details_bp, url_prefix='/api/projects')
app.register_blueprint(task_manager_bp, url_prefix='/api/tasks')
app.register_blueprint(reports_bp, url_prefix='/api/reports')
app.register_blueprint(settings_bp, url_prefix='/api/settings')

@app.route('/')
def index():
    return {"message": "Welcome to Smart Actionable Roadmap Backend"}

if __name__ == '__main__':
    app.run(debug=True)