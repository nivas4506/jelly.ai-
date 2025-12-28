import React from 'react';
import MessageList from './MessageList';
import ChatInput from './ChatInput';
import { Message } from '../../types';

interface ChatBoxProps {
    messages: Message[];
    onSendMessage: (message: string) => void;
}

const ChatBox: React.FC<ChatBoxProps> = ({ messages, onSendMessage }) => {
    return (
        <div className="chat-box">
            <MessageList messages={messages} />
            <ChatInput onSendMessage={onSendMessage} />
        </div>
    );
};

export default ChatBox;