import React from 'react';
import { Link } from 'react-router-dom';
import './Navbar.css';

const Navbar: React.FC = () => {
    return (
        <nav className="navbar">
            <div className="nav-container">
                <div className="logo">
                    <span className="logo-icon">🪼</span>
                    <span className="logo-text">Jelly AI</span>
                </div>
                <ul className="nav-menu">
                    <li><Link to="/">Home</Link></li>
                    <li><Link to="/features">Features</Link></li>
                    <li><Link to="/chat">Chat</Link></li>
                    <li><Link to="/documentation">Documentation</Link></li>
                </ul>
                <button className="connect-wallet-btn">
                    <span className="wallet-icon">💼</span>
                    Connect Wallet
                </button>
            </div>
        </nav>
    );
};

export default Navbar;