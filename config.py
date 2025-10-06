import os

class Config:
    """Application configuration with security vulnerabilities"""
    
    # VULNERABILITY: Hardcoded secret key
    SECRET_KEY = 'super-secret-key-12345'
    
    # VULNERABILITY: Hardcoded database credentials
    DATABASE_URI = 'sqlite:///app.db'
    DATABASE_USER = 'admin'
    DATABASE_PASSWORD = 'admin_password_123'
    
    # VULNERABILITY: Hardcoded API keys
    API_KEY = 'sk-1234567890abcdef'
    EXTERNAL_API_KEY = 'ext-api-key-abcdefghijklmnop'
    AWS_ACCESS_KEY = 'AKIAIOSFODNN7EXAMPLE'
    AWS_SECRET_KEY = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
    
    # VULNERABILITY: Debug mode enabled
    DEBUG = True
    TESTING = False
    
    # VULNERABILITY: Insecure session configuration
    SESSION_COOKIE_SECURE = False
    SESSION_COOKIE_HTTPONLY = False
    SESSION_COOKIE_SAMESITE = None
    
    # VULNERABILITY: Weak CORS configuration
    CORS_ORIGINS = '*'
    
    # VULNERABILITY: Exposed internal paths
    UPLOAD_FOLDER = '/tmp/uploads'
    LOG_FOLDER = '/var/log/myapp'
    
    # VULNERABILITY: Weak password requirements
    MIN_PASSWORD_LENGTH = 4
    REQUIRE_SPECIAL_CHARS = False
    
    # VULNERABILITY: Insecure allowed extensions
    ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'exe', 'sh', 'py'}
    
    # VULNERABILITY: Overly permissive file size
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB
    
    # VULNERABILITY: JWT configuration with weak secret
    JWT_SECRET_KEY = 'jwt-secret-123'
    JWT_ALGORITHM = 'HS256'
    JWT_EXPIRATION_DELTA = 86400 * 365  # 1 year - too long
    
    # VULNERABILITY: Database connection string with credentials
    SQLALCHEMY_DATABASE_URI = 'postgresql://admin:password123@localhost:5432/myapp'
    
    # VULNERABILITY: Redis with no password
    REDIS_URL = 'redis://localhost:6379/0'
    
    # VULNERABILITY: SMTP credentials
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USERNAME = 'admin@example.com'
    MAIL_PASSWORD = 'email_password_123'
    MAIL_USE_TLS = False  # Should be True
    
    # VULNERABILITY: Third-party service credentials
    STRIPE_SECRET_KEY = 'sk_test_51234567890abcdef'
    STRIPE_PUBLIC_KEY = 'pk_test_abcdefghijklmnop'
    TWILIO_ACCOUNT_SID = 'ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
    TWILIO_AUTH_TOKEN = 'auth_token_1234567890'
    
    # VULNERABILITY: Insecure default admin credentials
    DEFAULT_ADMIN_USERNAME = 'admin'
    DEFAULT_ADMIN_PASSWORD = 'admin'
    DEFAULT_ADMIN_EMAIL = 'admin@example.com'
    
    # VULNERABILITY: Exposed encryption key
    ENCRYPTION_KEY = b'sixteen byte key'
    
    # VULNERABILITY: Insecure OAuth configuration
    OAUTH_CLIENT_ID = 'client-id-12345'
    OAUTH_CLIENT_SECRET = 'client-secret-67890'
    
    @staticmethod
    def init_app(app):
        pass

class DevelopmentConfig(Config):
    """Development configuration - even more insecure"""
    DEBUG = True
    SQLALCHEMY_ECHO = True  # VULNERABILITY: Logs all SQL queries
    
class ProductionConfig(Config):
    """VULNERABILITY: Production config is same as development"""
    DEBUG = True  # Should be False in production

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
