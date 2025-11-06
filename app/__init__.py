from flask import Flask, Blueprint

def create_app():
    app = Flask(__name__)
    
    from .routes import api as api_blueprint
    
    app.register_blueprint(api_blueprint, url_prefix='/api')
    
    return app