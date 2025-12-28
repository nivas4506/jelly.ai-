"""
RAG (Retrieval-Augmented Generation) System for Jelly AI
Enables the agent to retrieve and use external knowledge from documents
"""

import os
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib


class DocumentStore:
    """Store and manage documents for RAG"""
    
    def __init__(self, storage_path: str = "rag_documents.json"):
        self.storage_path = storage_path
        self.documents: List[Dict[str, Any]] = []
        self.load_documents()
    
    def load_documents(self):
        """Load documents from storage"""
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    self.documents = json.load(f)
            except Exception as e:
                print(f"Error loading documents: {e}")
                self.documents = []
    
    def save_documents(self):
        """Save documents to storage"""
        try:
            with open(self.storage_path, 'w', encoding='utf-8') as f:
                json.dump(self.documents, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving documents: {e}")
    
    def add_document(self, content: str, metadata: Optional[Dict] = None) -> str:
        """Add a new document to the store"""
        doc_id = hashlib.md5(content.encode()).hexdigest()
        
        document = {
            "id": doc_id,
            "content": content,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat(),
            "chunks": self._chunk_document(content)
        }
        
        # Check if document already exists
        existing_ids = [doc["id"] for doc in self.documents]
        if doc_id not in existing_ids:
            self.documents.append(document)
            self.save_documents()
        
        return doc_id
    
    def _chunk_document(self, content: str, chunk_size: int = 500) -> List[str]:
        """Split document into chunks for better retrieval"""
        words = content.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size):
            chunk = ' '.join(words[i:i + chunk_size])
            chunks.append(chunk)
        
        return chunks
    
    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Search documents using simple keyword matching"""
        query_lower = query.lower()
        query_words = set(query_lower.split())
        
        results = []
        
        for doc in self.documents:
            content_lower = doc["content"].lower()
            
            # Calculate relevance score
            score = 0
            for word in query_words:
                score += content_lower.count(word)
            
            if score > 0:
                results.append({
                    "document": doc,
                    "score": score,
                    "preview": doc["content"][:200] + "..."
                })
        
        # Sort by score and return top_k
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_k]


class RAGSystem:
    """Main RAG system for retrieval-augmented generation"""
    
    def __init__(self):
        self.doc_store = DocumentStore()
        self.initialize_default_documents()
    
    def initialize_default_documents(self):
        """Add default knowledge documents"""
        default_docs = [
            {
                "content": """
                Python is a high-level, interpreted programming language known for its simplicity and readability.
                Key features: dynamic typing, garbage collection, extensive standard library.
                Popular frameworks: Django, Flask, FastAPI, Pandas, NumPy, TensorFlow.
                Use cases: web development, data science, machine learning, automation, scripting.
                """,
                "metadata": {"category": "programming", "language": "python", "type": "overview"}
            },
            {
                "content": """
                JavaScript is the programming language of the web, running in browsers and on servers via Node.js.
                Key features: event-driven, asynchronous, prototype-based inheritance.
                Popular frameworks: React, Vue, Angular, Express, Next.js, Nest.js.
                Use cases: web applications, mobile apps (React Native), server-side development, game development.
                """,
                "metadata": {"category": "programming", "language": "javascript", "type": "overview"}
            },
            {
                "content": """
                Machine Learning is a subset of AI that enables systems to learn from data without explicit programming.
                Types: Supervised (labeled data), Unsupervised (unlabeled data), Reinforcement (reward-based).
                Common algorithms: Linear Regression, Decision Trees, Neural Networks, SVM, K-Means.
                Tools: scikit-learn, TensorFlow, PyTorch, Keras, XGBoost.
                Applications: image recognition, natural language processing, recommendation systems, predictive analytics.
                """,
                "metadata": {"category": "ai", "topic": "machine-learning", "type": "overview"}
            },
            {
                "content": """
                Web3 represents the decentralized internet built on blockchain technology.
                Core concepts: decentralization, cryptocurrency, smart contracts, NFTs, DAOs.
                Technologies: Ethereum, Solidity, IPFS, MetaMask, Web3.js, ethers.js.
                Use cases: DeFi (decentralized finance), decentralized applications (dApps), digital ownership.
                Advantages: trustless transactions, censorship resistance, user ownership of data.
                """,
                "metadata": {"category": "web3", "topic": "blockchain", "type": "overview"}
            },
            {
                "content": """
                LangGraph is a framework for building stateful, multi-actor applications with LLMs.
                Key features: graph-based workflows, state management, conditional routing, cyclic flows.
                Components: StateGraph, nodes (functions), edges (transitions), conditional edges.
                Use cases: complex AI agents, multi-step reasoning, tool-calling workflows, conversational AI.
                Benefits: explainable AI logic, debugging capabilities, flexible control flow.
                """,
                "metadata": {"category": "ai", "framework": "langgraph", "type": "overview"}
            },
            {
                "content": """
                RAG (Retrieval-Augmented Generation) combines information retrieval with text generation.
                How it works: Query → Retrieve relevant documents → Augment prompt → Generate response.
                Components: Document store, embeddings, vector database, retriever, generator (LLM).
                Benefits: up-to-date information, reduced hallucinations, source attribution, domain-specific knowledge.
                Popular tools: LangChain, LlamaIndex, Pinecone, Weaviate, ChromaDB.
                """,
                "metadata": {"category": "ai", "topic": "rag", "type": "overview"}
            }
        ]
        
        for doc in default_docs:
            self.doc_store.add_document(doc["content"], doc["metadata"])
    
    def add_knowledge(self, content: str, metadata: Optional[Dict] = None) -> str:
        """Add new knowledge to the RAG system"""
        doc_id = self.doc_store.add_document(content, metadata)
        return f"✅ Knowledge added successfully! Document ID: {doc_id[:8]}"
    
    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Retrieve relevant documents for a query"""
        return self.doc_store.search(query, top_k)
    
    def generate_response(self, query: str, use_rag: bool = True) -> str:
        """Generate a response using RAG"""
        if not use_rag:
            return "RAG is disabled. Please enable it to use knowledge retrieval."
        
        # Retrieve relevant documents
        results = self.retrieve(query, top_k=3)
        
        if not results:
            return f"No relevant information found for: {query}\nTry asking about programming, AI, Web3, or other technical topics."
        
        # Build context from retrieved documents
        context_parts = []
        for i, result in enumerate(results):
            content = result['document']['content'].strip()
            context_parts.append(f"[Source {i+1}] {content}")
        
        context = "\n\n".join(context_parts)
        
        # Generate response (simplified - in production, use an LLM here)
        response = f"""🧠 Based on the knowledge base:

{context[:800]}...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Relevant sources found: {len(results)}
🔍 Query: "{query}"
💡 This response is retrieved from {len(results)} relevant document(s) in the knowledge base.
"""
        
        return response
    
    def get_stats(self) -> Dict[str, Any]:
        """Get RAG system statistics"""
        return {
            "total_documents": len(self.doc_store.documents),
            "total_chunks": sum(len(doc.get("chunks", [])) for doc in self.doc_store.documents),
            "categories": list(set(
                doc["metadata"].get("category", "unknown") 
                for doc in self.doc_store.documents
            )),
            "storage_path": self.doc_store.storage_path
        }
    
    def list_documents(self) -> str:
        """List all documents in the knowledge base"""
        if not self.doc_store.documents:
            return "No documents in the knowledge base."
        
        doc_list = "📚 Knowledge Base Documents:\n" + "="*50 + "\n\n"
        
        for i, doc in enumerate(self.doc_store.documents, 1):
            metadata = doc.get("metadata", {})
            preview = doc["content"][:100].replace("\n", " ").strip()
            
            doc_list += f"{i}. ID: {doc['id'][:8]}\n"
            doc_list += f"   Category: {metadata.get('category', 'N/A')}\n"
            doc_list += f"   Preview: {preview}...\n"
            doc_list += f"   Chunks: {len(doc.get('chunks', []))}\n\n"
        
        return doc_list


# Global RAG instance
rag_system = RAGSystem()


# Helper functions for easy integration
def add_knowledge(content: str, metadata: Optional[Dict] = None) -> str:
    """Add knowledge to RAG system"""
    return rag_system.add_knowledge(content, metadata)


def search_knowledge(query: str) -> str:
    """Search knowledge base"""
    return rag_system.generate_response(query)


def get_rag_stats() -> str:
    """Get RAG statistics"""
    stats = rag_system.get_stats()
    return f"""
RAG System Statistics:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 Total Documents: {stats['total_documents']}
📄 Total Chunks: {stats['total_chunks']}
🏷️  Categories: {', '.join(stats['categories'])}
💾 Storage: {stats['storage_path']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def list_knowledge() -> str:
    """List all knowledge base documents"""
    return rag_system.list_documents()


if __name__ == "__main__":
    # Test RAG system
    print("🧠 RAG System Test\n")
    
    # Test search
    print("Searching for 'python web frameworks'...")
    response = search_knowledge("python web frameworks")
    print(response)
    
    print("\n" + "="*60 + "\n")
    
    # Test stats
    print(get_rag_stats())
    
    print("\n" + "="*60 + "\n")
    
    # Test adding knowledge
    result = add_knowledge(
        "Rust is a systems programming language focused on safety and performance. "
        "It prevents memory errors through its ownership system without garbage collection.",
        {"category": "programming", "language": "rust"}
    )
    print(result)
