import React from 'react';

interface OutputPanelProps {
    output: string;
    error: string | null;
}

const OutputPanel: React.FC<OutputPanelProps> = ({ output, error }) => {
    return (
        <div className="output-panel">
            <h3>Output</h3>
            <div className="output-content">
                {error ? (
                    <div className="error-message">
                        <strong>Error:</strong> {error}
                    </div>
                ) : (
                    <pre>{output}</pre>
                )}
            </div>
        </div>
    );
};

export default OutputPanel;