import React, { useState } from 'react';
import ChatBox from '../components/Chat/ChatBox';
import CodePlayground from '../components/CodeEditor/CodePlayground';
import Navbar from '../components/Navigation/Navbar';
import Sidebar from '../components/Navigation/Sidebar';
import { Message } from '../types';
import { sendMessage } from '../services/api';

const Home: React.FC = () => {
    const [messages, setMessages] = useState<Message[]>([]);

    const handleSendMessage = async (message: string) => {
        const userMessage: Message = { text: message, sender: 'user' };
        setMessages((prev) => [...prev, userMessage]);

        try {
            const response = await sendMessage(message);
            setMessages((prev) => [...prev, response]);
        } catch (error) {
            console.error('Failed to send message:', error);
        }
    };

    return (
        <div className="home-page">
            <Navbar />
            <div className="main-content">
                <Sidebar />
                <div className="content-area">
                    <h1>Welcome to Jelly AI</h1>
                    <p>Your Web3 AI agent for coding and conversation.</p>
                    <ChatBox messages={messages} onSendMessage={handleSendMessage} />
                    <CodePlayground />
                </div>
            </div>
        </div>
    );
};

export default Home;