export interface Message {
    id?: string;
    text: string;
    sender: 'user' | 'agent' | 'assistant';
    timestamp?: Date | string;
}

export interface ChatState {
    messages: Message[];
    isLoading: boolean;
}

export interface CodeExecutionResult {
    output: string;
    error: string | null;
}

export interface LanguageOption {
    value: string;
    label: string;
}

export interface CodeSnippet {
    language: string;
    code: string;
    description: string;
}