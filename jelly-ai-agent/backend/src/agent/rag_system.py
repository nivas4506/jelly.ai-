from typing import List, Dict, Any

class RAGSystem:
    def __init__(self, knowledge_base: List[Dict[str, Any]]):
        self.knowledge_base = knowledge_base

    def retrieve(self, query: str) -> List[Dict[str, Any]]:
        relevant_documents = []
        for document in self.knowledge_base:
            if self._is_relevant(document, query):
                relevant_documents.append(document)
        return relevant_documents

    def _is_relevant(self, document: Dict[str, Any], query: str) -> bool:
        # Simple keyword matching for relevance
        return any(keyword in document['content'] for keyword in query.split())

    def augment(self, query: str) -> str:
        retrieved_docs = self.retrieve(query)
        augmented_response = self._generate_response(retrieved_docs, query)
        return augmented_response

    def _generate_response(self, retrieved_docs: List[Dict[str, Any]], query: str) -> str:
        if not retrieved_docs:
            return "No relevant information found."
        
        # Combine retrieved documents to form a response
        response_parts = [doc['content'] for doc in retrieved_docs]
        return f"Based on your query '{query}', here is what I found:\n" + "\n".join(response_parts)

# Example usage
if __name__ == "__main__":
    knowledge_base = [
        {"content": "Python is a programming language."},
        {"content": "JavaScript is used for web development."},
        {"content": "Rust is known for its performance and safety."}
    ]
    
    rag_system = RAGSystem(knowledge_base)
    query = "programming language"
    response = rag_system.augment(query)
    print(response)