import React, { useState, useEffect } from 'react';
import ChatBox from '../components/Chat/ChatBox';
import CodePlayground from '../components/CodeEditor/CodePlayground';
import { fetchChatHistory, sendMessage, Message } from '../services/api';

const ChatInterface: React.FC = () => {
    const [messages, setMessages] = useState<Message[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const loadChatHistory = async () => {
            const chatHistory = await fetchChatHistory();
            setMessages(chatHistory);
            setLoading(false);
        };

        loadChatHistory();
    }, []);

    const handleSendMessage = async (message: string) => {
        const newMessage: Message = { text: message, sender: 'user' };
        setMessages((prevMessages: Message[]) => [...prevMessages, newMessage]);

        const response = await sendMessage(message);
        setMessages((prevMessages: Message[]) => [...prevMessages, response]);
    };

    return (
        <div className="chat-interface">
            <h2>Chat with Jelly AI</h2>
            {loading ? (
                <p>Loading chat history...</p>
            ) : (
                <ChatBox messages={messages} onSendMessage={handleSendMessage} />
            )}
            <CodePlayground />
        </div>
    );
};

export default ChatInterface;