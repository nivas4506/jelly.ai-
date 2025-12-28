import axios from 'axios';
import { Message } from '../types';

const API_BASE_URL = 'http://localhost:5000/api'; // Adjust the base URL as needed

export type { Message };

// Function to fetch chat history
export const fetchChatHistory = async (): Promise<Message[]> => {
    try {
        const response = await axios.get(`${API_BASE_URL}/chat/history`);
        return response.data;
    } catch (error) {
        console.error('Error fetching chat history:', error);
        return [];
    }
};

// Function to send a message to the chat API
export const sendMessage = async (message: string): Promise<Message> => {
    try {
        const response = await axios.post(`${API_BASE_URL}/chat`, { message });
        return { text: response.data.response, sender: 'assistant' };
    } catch (error) {
        console.error('Error sending message:', error);
        throw error;
    }
};

// Function to execute code
export const executeCode = async (language: string, code: string): Promise<any> => {
    try {
        const response = await axios.post(`${API_BASE_URL}/code/execute`, { language, code });
        return response.data;
    } catch (error) {
        console.error('Error executing code:', error);
        throw error;
    }
};

// Function to retrieve knowledge from the API
export const getKnowledge = async (query: string): Promise<any> => {
    try {
        const response = await axios.get(`${API_BASE_URL}/knowledge`, { params: { query } });
        return response.data;
    } catch (error) {
        console.error('Error retrieving knowledge:', error);
        throw error;
    }
};