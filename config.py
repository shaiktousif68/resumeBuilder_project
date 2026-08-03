import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.path.join(BASE_DIR, "database", "resumeai.db")

print("SQLite Database Path:", DATABASE_PATH)


class Config:
    """Base configuration class."""

    SECRET_KEY = os.getenv(
        'SECRET_KEY',
        'dev-secret-key-change-in-production'
    )

    # Force SQLite database (ignore DATABASE_URL)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + DATABASE_PATH

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')

    REPORT_FOLDER = os.path.join(BASE_DIR, 'reports')

    ALLOWED_EXTENSIONS = {'pdf', 'docx'}

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload

    SESSION_COOKIE_SECURE = os.getenv(
        'SESSION_COOKIE_SECURE',
        'False'
    ).lower() == 'true'

    SESSION_COOKIE_HTTPONLY = True

    SESSION_COOKIE_SAMESITE = 'Lax'

    PERMANENT_SESSION_LIFETIME = 60 * 60 * 24 * 7  # 7 days


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    SESSION_COOKIE_SECURE = True


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


config_map = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}