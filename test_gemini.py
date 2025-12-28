"""
Test script for Gemini API integration
"""
import requests
import json

def test_health():
    """Test health endpoint"""
    try:
        response = requests.get('http://localhost:5000/health')
        print("Health Check:")
        print(json.dumps(response.json(), indent=2))
        print()
    except Exception as e:
        print(f"Health check failed: {e}\n")

def test_chat(message, model_type='general'):
    """Test chat endpoint"""
    try:
        response = requests.post('http://localhost:5000/chat', json={
            'message': message,
            'model_type': model_type
        })
        result = response.json()
        print(f"Message: {message}")
        print(f"Model: {model_type}")
        print(f"Response: {result.get('response', 'No response')}")
        print(f"Status: {result.get('status')}")
        print()
        return result
    except Exception as e:
        print(f"Chat test failed: {e}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("Testing Jelly AI with Gemini Integration")
    print("=" * 60)
    print()
    
    # Test health
    test_health()
    
    # Test general conversation
    print("Test 1: General Conversation")
    print("-" * 60)
    test_chat("Hello! What can you help me with?", 'general')
    
    # Test coding
    print("Test 2: Code Generation")
    print("-" * 60)
    test_chat("Write a Python function to calculate fibonacci numbers", 'code')
    
    # Test creative
    print("Test 3: Creative Response")
    print("-" * 60)
    test_chat("Tell me a short story about an AI named Jelly", 'creative')
    
    print("=" * 60)
    print("Tests completed!")
    print("=" * 60)
