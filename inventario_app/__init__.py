from flask import Flask


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'tu_clave_secreta'
    
    
    from routes import web, api_bp 
    
    app.register_blueprint(web)
    
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app