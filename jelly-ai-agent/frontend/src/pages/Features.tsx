import React from 'react';

const Features: React.FC = () => {
    return (
        <div className="features-page">
            <h2 className="features-title">Core Features of Jelly AI</h2>
            <p className="features-description">
                Jelly AI is equipped with a range of powerful features designed to enhance your coding and interaction experience.
            </p>
            <div className="features-list">
                <div className="feature-item">
                    <h3>Graph-Based Workflows</h3>
                    <p>Utilizes LangGraph for sophisticated state management and conditional routing through complex task flows.</p>
                </div>
                <div className="feature-item">
                    <h3>Multi-Language Support</h3>
                    <p>Expertise in 20+ programming languages including Python, JavaScript, Rust, and more.</p>
                </div>
                <div className="feature-item">
                    <h3>Utility Tools</h3>
                    <p>Includes file operations, system information retrieval, text processing, and advanced calculations.</p>
                </div>
                <div className="feature-item">
                    <h3>Continuous Learning</h3>
                    <p>Adapts and learns from user interactions, storing custom commands and preferences automatically.</p>
                </div>
                <div className="feature-item">
                    <h3>Web3 Ready</h3>
                    <p>Designed for the decentralized future with blockchain-compatible architecture and wallet integration.</p>
                </div>
            </div>
        </div>
    );
};

export default Features;