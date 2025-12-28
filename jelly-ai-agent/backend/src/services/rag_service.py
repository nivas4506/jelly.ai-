from typing import Any, Dict, List
from flask import jsonify
from backend.src.agent.rag_system import RagSystem

class RagService:
    def __init__(self):
        self.rag_system = RagSystem()

    def retrieve_information(self, query: str) -> Dict[str, Any]:
        """Retrieve relevant information based on the user's query."""
        results = self.rag_system.retrieve(query)
        return {"results": results}

    def augment_response(self, query: str) -> Dict[str, Any]:
        """Augment the response using the RAG system."""
        augmented_response = self.rag_system.augment(query)
        return {"augmented_response": augmented_response}

    def get_knowledge_base(self) -> List[str]:
        """Get the list of available knowledge base topics."""
        topics = self.rag_system.get_topics()
        return topics

    def add_custom_knowledge(self, document: str) -> Dict[str, str]:
        """Add custom knowledge to the knowledge base."""
        success = self.rag_system.add_document(document)
        return {"message": "Document added successfully."} if success else {"message": "Failed to add document."}