import React from 'react';

const Documentation: React.FC = () => {
    return (
        <div className="documentation-container">
            <h2>Documentation</h2>
            <p>Welcome to the Jelly AI Agent documentation. Here you will find all the necessary information to get started and make the most out of your experience.</p>
            
            <h3>Quick Start</h3>
            <pre>
                <code>
                    # Install dependencies
                    pip install -r requirements.txt

                    # Run the agent
                    python agent.py

                    # Or use LangGraph version
                    python langgraph_agent.py
                </code>
            </pre>

            <h3>Available Commands</h3>
            <pre>
                <code>
                    help          - Show all commands
                    time          - Get current time
                    calculate X   - Perform calculations
                    search TERM   - Search knowledge base
                    note TEXT     - Create a note
                    list files    - List directory files
                    system info   - Get system information
                    learning stats - View learning metrics
                </code>
            </pre>

            <h3>Training the Agent</h3>
            <pre>
                <code>
                    # Train with examples
                    python train_agent.py

                    # The agent learns from:
                    # - User interactions
                    # - Custom commands
                    # - Preferences
                    # - Feedback loops
                </code>
            </pre>

            <h3>Configuration</h3>
            <pre>
                <code>
                    # Edit config.py
                    AGENT_NAME = "jelly"
                    MODEL = "gpt-4"
                    API_KEY = "your-key-here"

                    # Supports:
                    # - Custom personalities
                    # - API integrations
                    # - Tool configurations
                </code>
            </pre>
        </div>
    );
};

export default Documentation;