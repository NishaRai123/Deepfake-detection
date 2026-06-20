import os
from flask import Flask
from config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Ensure samples folders exist
    os.makedirs(os.path.join(app.config['BASE_DIR'], 'samples', 'images'), exist_ok=True)
    os.makedirs(os.path.join(app.config['BASE_DIR'], 'samples', 'videos'), exist_ok=True)
    
    # Register routes
    from app.routes import bp as main_bp
    app.register_blueprint(main_bp)
    
    # Register Jinja global functions
    app.jinja_env.globals.update(min=min, max=max)
    
    # Inject active page variable to templates
    @app.context_processor
    def inject_now():
        from flask import request
        return {'active_page': request.endpoint}
        
    return app
