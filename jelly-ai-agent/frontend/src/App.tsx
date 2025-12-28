import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import Home from './pages/Home';
import Features from './pages/Features';
import ChatInterface from './pages/ChatInterface';
import Documentation from './pages/Documentation';
import Navbar from './components/Navigation/Navbar';
import Sidebar from './components/Navigation/Sidebar';
import './styles/globals.css';

const App = () => {
    return (
        <Router>
            <div className="app-container">
                <Navbar />
                <div className="main-content">
                    <Sidebar />
                    <Switch>
                        <Route path="/" exact component={Home} />
                        <Route path="/features" component={Features} />
                        <Route path="/chat" component={ChatInterface} />
                        <Route path="/docs" component={Documentation} />
                    </Switch>
                </div>
            </div>
        </Router>
    );
};

export default App;