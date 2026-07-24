import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from config import Config
from models import db
from database import seed_database
from routes import (
    auth_bp, dashboard_bp, sos_bp, messaging_bp,
    ai_bp, maps_bp, admin_bp, rescue_bp,
    reports_bp, notifications_bp, resources_bp, volunteers_bp
)

from socket_instance import socketio

def create_app():
    static_folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
    app = Flask(__name__, static_folder=static_folder_path, static_url_path='')
    app.config.from_object(Config)

    # Enable CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize SQLAlchemy DB
    db.init_app(app)
    
    # Initialize SocketIO
    socketio.init_app(app, cors_allowed_origins="*")

    # Register Blueprints for all 12 modules
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(sos_bp)
    app.register_blueprint(messaging_bp)
    app.register_blueprint(ai_bp)
    app.register_blueprint(maps_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(rescue_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(resources_bp)
    app.register_blueprint(volunteers_bp)

    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({
            'status': 'HEALTHY',
            'service': 'AI-Enabled Offline Emergency Mesh Backend & Frontend Single Server',
            'database': 'SQLite Connected',
            'timestamp': '2026-07-21T18:30:00+05:30'
        })

    # Catch-all route to serve bundled React SPA for any non-API URL
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_frontend(path):
        if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
            return send_from_directory(app.static_folder, path)
        else:
            return send_from_directory(app.static_folder, 'index.html')

    with app.app_context():
        db.create_all()
        seed_database()

    return app

if __name__ == '__main__':
    app = create_app()
    print("Emergency Mesh Full-Stack Unified Server running on http://127.0.0.1:5000")
    socketio.run(app, host='0.0.0.0', port=5000, allow_unsafe_werkzeug=True)


