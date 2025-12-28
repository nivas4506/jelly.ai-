from flask import Flask
from flask_cors import CORS
from api.routes.chat import chat_bp
from api.routes.code import code_bp
from api.routes.knowledge import knowledge_bp

def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS for all routes

    # Register Blueprints
    app.register_blueprint(chat_bp, url_prefix='/api/chat')
    app.register_blueprint(code_bp, url_prefix='/api/code')
    app.register_blueprint(knowledge_bp, url_prefix='/api/knowledge')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)