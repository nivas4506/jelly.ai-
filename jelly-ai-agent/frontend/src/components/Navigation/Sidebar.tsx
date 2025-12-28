import React from 'react';
import { Link } from 'react-router-dom';
import './Sidebar.css';

const Sidebar = () => {
    return (
        <div className="sidebar">
            <h2 className="sidebar-title">Jelly AI Navigation</h2>
            <ul className="sidebar-menu">
                <li>
                    <Link to="/">Home</Link>
                </li>
                <li>
                    <Link to="/features">Features</Link>
                </li>
                <li>
                    <Link to="/chat">Chat Interface</Link>
                </li>
                <li>
                    <Link to="/documentation">Documentation</Link>
                </li>
            </ul>
        </div>
    );
};

export default Sidebar;