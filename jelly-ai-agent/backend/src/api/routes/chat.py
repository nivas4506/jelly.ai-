from flask import Blueprint, request, jsonify
from backend.src.services.rag_service import RAGService

chat_bp = Blueprint('chat', __name__)
rag_service = RAGService()

@chat_bp.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400

    response = rag_service.get_response(user_input)
    return jsonify({'response': response}), 200

@chat_bp.route('/chat/history', methods=['GET'])
def chat_history():
    history = rag_service.get_chat_history()
    return jsonify({'history': history}), 200

@chat_bp.route('/chat/clear', methods=['POST'])
def clear_chat():
    rag_service.clear_chat_history()
    return jsonify({'message': 'Chat history cleared'}), 200