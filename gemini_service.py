"""
Google Gemini AI Service
Handles interactions with Google's Gemini API
"""

import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class GeminiService:
    def __init__(self):
        """Initialize the Gemini AI service"""
        self.api_key = os.getenv('GOOGLE_API_KEY')
        self.backup_api_key = os.getenv('GOOGLE_API_KEY_BACKUP')
        
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        # Initialize client
        self.client = genai.Client(api_key=self.api_key)
        
        # Model names
        self.model_name = 'gemini-2.0-flash-exp'  # Latest model
        
        # System prompts for different modes
        self.system_prompts = {
            'general': """You are Jelly, a helpful AI assistant with expertise in coding, daily tasks, and general knowledge. 
            You provide clear, concise, and accurate responses. You can help with:
            - Programming and software development
            - Daily planning and productivity
            - General questions and explanations
            - Technical documentation and debugging
            Be friendly, professional, and helpful.""",
            
            'code': """You are Jelly, an expert programming assistant specialized in software development. 
            You excel at:
            - Writing clean, efficient code in multiple languages
            - Debugging and code optimization
            - Explaining complex programming concepts
            - Providing best practices and design patterns
            - Code reviews and suggestions
            Format code with proper syntax highlighting using markdown code blocks.""",
            
            'creative': """You are Jelly, a creative AI assistant that helps with:
            - Brainstorming and ideation
            - Creative writing and content generation
            - Problem-solving from unique angles
            - Innovation and design thinking
            Be imaginative, inspiring, and supportive."""
        }
        
        print("✓ Gemini AI service initialized")
    
    def generate_response(self, message: str, model_type: str = 'general', context: list = None) -> str:
        """
        Generate a response using Gemini AI
        
        Args:
            message: User's message
            model_type: Type of model to use ('general', 'code', 'creative')
            context: Optional conversation context (list of previous messages)
        
        Returns:
            Generated response string
        """
        try:
            system_prompt = self.system_prompts.get(model_type, self.system_prompts['general'])
            
            # Build the full prompt with context
            if context and len(context) > 0:
                # Include last 5 messages for context
                recent_context = context[-5:] if len(context) > 5 else context
                context_str = "\n".join([
                    f"{'User' if msg.get('role') == 'user' else 'Assistant'}: {msg.get('content', '')}"
                    for msg in recent_context
                ])
                full_prompt = f"{system_prompt}\n\nConversation History:\n{context_str}\n\nUser: {message}\n\nAssistant:"
            else:
                full_prompt = f"{system_prompt}\n\nUser: {message}\n\nAssistant:"
            
            # Generate response using new API
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=full_prompt
            )
            
            return response.text
            
        except Exception as e:
            print(f"Error generating response: {e}")
            # Try backup API key if available
            if self.backup_api_key and self.api_key != self.backup_api_key:
                try:
                    self.client = genai.Client(api_key=self.backup_api_key)
                    self.api_key = self.backup_api_key
                    response = self.client.models.generate_content(
                        model=self.model_name,
                        contents=full_prompt
                    )
                    return response.text
                except Exception as backup_error:
                    print(f"Backup API key also failed: {backup_error}")
            
            return f"I apologize, but I encountered an error: {str(e)}"
    
    def generate_code_response(self, message: str, language: str = None, context: list = None) -> str:
        """
        Generate a code-specific response
        
        Args:
            message: User's coding question/request
            language: Programming language (optional)
            context: Conversation context
        
        Returns:
            Code response with explanations
        """
        code_prompt = f"Programming question"
        if language:
            code_prompt += f" about {language}"
        code_prompt += f": {message}"
        
        return self.generate_response(code_prompt, model_type='code', context=context)
    
    def check_api_status(self) -> dict:
        """Check if the API is working"""
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents="Say 'API is working' if you can read this."
            )
            return {
                'status': 'operational',
                'message': 'Gemini API is working correctly',
                'api_response': response.text
            }
        except Exception as e:
            return {
                'status': 'error',
                'message': f'API error: {str(e)}'
            }

# Create a global instance
gemini_service = GeminiService()
