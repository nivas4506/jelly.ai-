from flask import Blueprint, request, jsonify
from backend.src.agent.rag_system import RAGSystem

knowledge_bp = Blueprint('knowledge', __name__)
rag_system = RAGSystem()

@knowledge_bp.route('/knowledge/retrieve', methods=['POST'])
def retrieve_knowledge():
    data = request.json
    query = data.get('query', '')

    if not query:
        return jsonify({'error': 'Query is required'}), 400

    response = rag_system.retrieve(query)
    return jsonify(response), 200

@knowledge_bp.route('/knowledge/add', methods=['POST'])
def add_knowledge():
    data = request.json
    document = data.get('document', '')

    if not document:
        return jsonify({'error': 'Document is required'}), 400

    rag_system.add_document(document)
    return jsonify({'message': 'Document added successfully'}), 201

@knowledge_bp.route('/knowledge/stats', methods=['GET'])
def get_knowledge_stats():
    stats = rag_system.get_stats()
    return jsonify(stats), 200