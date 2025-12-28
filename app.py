"""
Flask backend for Jelly AI Agent Web Interface
This provides API endpoints for the web frontend to interact with the agent.
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

# Import the agent modules
try:
    from langgraph_agent import LangGraphAgent
    USE_LANGGRAPH = True
except ImportError:
    from agent import AIAgent
    USE_LANGGRAPH = False

from learning_system import LearningSystem
from rag_system import rag_system, search_knowledge, add_knowledge, get_rag_stats, list_knowledge
from gemini_service import gemini_service

app = Flask(__name__, static_folder='.')
CORS(app)  # Enable CORS for all routes

# Initialize the agent
if USE_LANGGRAPH:
    agent = LangGraphAgent()
    print("✓ Using LangGraph agent")
else:
    agent = AIAgent()
    print("✓ Using standard agent")

learning_system = LearningSystem()

@app.route('/')
def index():
    """Serve the main webpage"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (CSS, JS)"""
    return send_from_directory('.', path)

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat messages from the web interface
    
    Expected JSON payload:
    {
        "message": "user message here",
        "model_type": "general" | "code" | "creative" (optional),
        "context": [] (optional conversation history)
    }
    
    Returns:
    {
        "response": "agent response",
        "status": "success",
        "metadata": {...}
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({
                'error': 'No message provided',
                'status': 'error'
            }), 400
        
        user_message = data['message']
        model_type = data.get('model_type', 'general')  # general, code, or creative
        context = data.get('context', [])
        
        # Generate response using Gemini AI
        response = gemini_service.generate_response(
            message=user_message,
            model_type=model_type,
            context=context
        )
        
        # Optionally use LangGraph agent for tool execution (if command detected)
        tool_results = None
        if USE_LANGGRAPH and any(keyword in user_message.lower() for keyword in ['calculate', 'time', 'search', 'note']):
            try:
                result = agent.process(user_message)
                tool_results = result.get('tool_results')
                # If tool execution was successful, use that response
                if tool_results:
                    response = result.get('agent_response', response)
            except Exception as tool_error:
                print(f"Tool execution error: {tool_error}")
        
        # Record interaction for learning
        learning_system.record_interaction(user_message, response)
        
        metadata = {
            'model_type': model_type,
            'tool_results': tool_results,
            'ai_service': 'gemini'
        }
        
        return jsonify({
            'response': response,
            'status': 'success',
            'metadata': metadata
        })
    
    except Exception as e:
        print(f"Error processing chat: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """
    Get learning statistics and agent metrics
    
    Returns:
    {
        "learning_stats": {...},
        "agent_info": {...},
        "status": "success"
    }
    """
    try:
        learning_stats = learning_system.get_learning_stats()
        
        agent_info = {
            'agent_type': 'LangGraph' if USE_LANGGRAPH else 'Standard',
            'name': 'Jelly',
            'capabilities': [
                'Programming language knowledge (20+ languages)',
                'File operations',
                'Calculations',
                'System information',
                'Learning and adaptation',
                'Custom commands'
            ]
        }
        
        return jsonify({
            'learning_stats': learning_stats,
            'agent_info': agent_info,
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error getting stats: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    gemini_status = gemini_service.check_api_status()
    return jsonify({
        'status': 'healthy',
        'gemini_api': gemini_status,
        'agent': 'Jelly AI',
        'version': '1.0.0',
        'graph_enabled': USE_LANGGRAPH
    })

@app.route('/commands', methods=['GET'])
def get_commands():
    """
    Get list of available commands
    
    Returns:
    {
        "commands": [...],
        "custom_commands": [...],
        "status": "success"
    }
    """
    try:
        if USE_LANGGRAPH:
            commands = [
                {'name': 'help', 'description': 'Show available commands'},
                {'name': 'time', 'description': 'Get current time'},
                {'name': 'calculate [expr]', 'description': 'Perform calculations'},
                {'name': 'search [term]', 'description': 'Search knowledge base'},
                {'name': 'note [text]', 'description': 'Create a note'},
                {'name': 'list files', 'description': 'List directory files'},
                {'name': 'system info', 'description': 'Get system information'},
                {'name': 'learning stats', 'description': 'View learning metrics'}
            ]
        else:
            commands = agent.get_help().split('\n')
            commands = [{'name': cmd.strip(), 'description': ''} for cmd in commands if cmd.strip()]
        
        custom_commands = learning_system.get_custom_commands()
        
        return jsonify({
            'commands': commands,
            'custom_commands': custom_commands,
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error getting commands: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/learn', methods=['POST'])
def learn_command():
    """
    Teach the agent a new custom command
    
    Expected JSON payload:
    {
        "command": "command_name",
        "response": "response_template"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'command' not in data or 'response' not in data:
            return jsonify({
                'error': 'Invalid request. Provide "command" and "response"',
                'status': 'error'
            }), 400
        
        command = data['command']
        response = data['response']
        
        learning_system.learn_custom_command(command, response)
        
        return jsonify({
            'message': f'Successfully learned new command: {command}',
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error learning command: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/preferences', methods=['GET', 'POST'])
def preferences():
    """
    Get or set user preferences
    
    GET: Returns current preferences
    POST: Sets a new preference
        Expected JSON: {"key": "value"}
    """
    try:
        if request.method == 'GET':
            prefs = learning_system.get_preferences()
            return jsonify({
                'preferences': prefs,
                'status': 'success'
            })
        
        elif request.method == 'POST':
            data = request.get_json()
            
            for key, value in data.items():
                learning_system.set_preference(key, value)
            
            return jsonify({
                'message': 'Preferences updated successfully',
                'status': 'success'
            })
    
    except Exception as e:
        print(f"Error with preferences: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/rag/search', methods=['POST'])
def rag_search():
    """
    Search RAG knowledge base
    
    Expected JSON payload:
    {
        "query": "search query here"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'query' not in data:
            return jsonify({
                'error': 'No query provided',
                'status': 'error'
            }), 400
        
        query = data['query']
        response = search_knowledge(query)
        
        return jsonify({
            'response': response,
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error searching knowledge: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/rag/add', methods=['POST'])
def rag_add():
    """
    Add knowledge to RAG system
    
    Expected JSON payload:
    {
        "content": "content to add",
        "metadata": {"category": "...", "type": "..."}
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'content' not in data:
            return jsonify({
                'error': 'No content provided',
                'status': 'error'
            }), 400
        
        content = data['content']
        metadata = data.get('metadata', {})
        
        result = add_knowledge(content, metadata)
        
        return jsonify({
            'message': result,
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error adding knowledge: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/rag/stats', methods=['GET'])
def rag_stats_endpoint():
    """Get RAG system statistics"""
    try:
        stats = get_rag_stats()
        
        return jsonify({
            'stats': stats,
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error getting RAG stats: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

@app.route('/rag/list', methods=['GET'])
def rag_list():
    """List all documents in knowledge base"""
    try:
        docs = list_knowledge()
        
        return jsonify({
            'documents': docs,
            'status': 'success'
        })
    
    except Exception as e:
        print(f"Error listing knowledge: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🤖 Jelly AI Agent Web Server")
    print("="*50)
    print(f"Agent Type: {'LangGraph' if USE_LANGGRAPH else 'Standard'}")
    print(f"Server: http://localhost:5000")
    print(f"API Endpoints:")
    print(f"  POST /chat          - Send messages to the agent")
    print(f"  GET  /stats         - Get learning statistics")
    print(f"  GET  /commands      - List available commands")
    print(f"  POST /learn         - Teach custom commands")
    print(f"  GET  /preferences   - Get user preferences")
    print(f"  POST /preferences   - Set user preferences")
    print(f"  POST /rag/search    - Search RAG knowledge base")
    print(f"  POST /rag/add       - Add knowledge to RAG")
    print(f"  GET  /rag/stats     - Get RAG statistics")
    print(f"  GET  /rag/list      - List all knowledge documents")
    print(f"  GET  /health        - Health check")
    print("="*50 + "\n")
    
    # Run the server
    app.run(debug=True, host='0.0.0.0', port=5000)
