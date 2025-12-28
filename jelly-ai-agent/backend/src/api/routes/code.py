from flask import Blueprint, request, jsonify
from backend.src.services.code_executor import execute_code

code_bp = Blueprint('code', __name__)

@code_bp.route('/execute', methods=['POST'])
def execute():
    data = request.get_json()
    code = data.get('code')
    language = data.get('language')

    if not code or not language:
        return jsonify({'error': 'Code and language are required'}), 400

    try:
        output = execute_code(code, language)
        return jsonify({'output': output}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500