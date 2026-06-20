import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'deepfake-detector-secret-key-1928'
    
    # Path configuration
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'app', 'static', 'uploads')
    
    # Upload limits: 50 MB
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024
    
    # Allowed formats
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'mp4'}
    
    # Model settings
    MODEL_PATH = os.path.join(BASE_DIR, 'models', 'xception_deepfake_model.h5')
