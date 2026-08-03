import os
from flask import Flask, render_template
from config import config_map
from extensions import db, login_manager


def create_app(config_name='default'):
    """Application factory pattern."""
    app = Flask(__name__)
    app.config.from_object(config_map.get(config_name, config_map['default']))

    # Ensure required directories exist
    database_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database")
    os.makedirs(database_folder, exist_ok=True)

    for folder in [app.config['UPLOAD_FOLDER'], app.config['REPORT_FOLDER']]:
        os.makedirs(folder, exist_ok=True)
        os.makedirs(os.path.join(folder, "pdf"), exist_ok=True)
        os.makedirs(os.path.join(folder, "docx"), exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Register blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.upload import upload_bp
    from routes.analysis import analysis_bp
    from routes.report import report_bp
    from routes.profile import profile_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(analysis_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(profile_bp)

    # Create database tables
    with app.app_context():
        db.create_all()

    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('error.html', error_code=404,
                               error_message='Page not found'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('error.html', error_code=500,
                               error_message='Internal server error'), 500

    @app.errorhandler(413)
    def too_large_error(error):
        return render_template('error.html', error_code=413,
                               error_message='File too large. Maximum size is 16MB.'), 413

    return app


app = create_app(os.getenv('FLASK_ENV', 'development'))


@login_manager.user_loader
def load_user(user_id):
    from models.user import User
    return User.query.get(int(user_id))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)