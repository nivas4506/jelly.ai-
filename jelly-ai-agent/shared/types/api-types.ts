// This file defines shared TypeScript types for API responses and requests.

export interface ApiResponse<T> {
    success: boolean;
    data?: T;
    error?: string;
}

export interface ChatMessage {
    id: string;
    sender: 'user' | 'agent';
    content: string;
    timestamp: string;
}

export interface CodeExecutionRequest {
    language: string;
    code: string;
}

export interface CodeExecutionResponse {
    output: string;
    error?: string;
}

export interface KnowledgeQuery {
    query: string;
}

export interface KnowledgeResponse {
    results: string[];
}