import axios from 'axios';

const API_URL = 'http://localhost:5000/api/code'; // Adjust the URL as necessary

export const executeCode = async (language: string, code: string) => {
    try {
        const response = await axios.post(`${API_URL}/execute`, {
            language,
            code,
        });
        return response.data;
    } catch (error) {
        console.error('Error executing code:', error);
        throw error;
    }
};

export const getSupportedLanguages = async () => {
    try {
        const response = await axios.get(`${API_URL}/languages`);
        return response.data;
    } catch (error) {
        console.error('Error fetching supported languages:', error);
        throw error;
    }
};