import React, { useState } from 'react';
import LanguageSelector from './LanguageSelector';
import OutputPanel from './OutputPanel';
import './CodePlayground.css';

const LANGUAGES = ['python', 'javascript', 'typescript', 'java', 'c', 'cpp'];

const CodePlayground: React.FC = () => {
    const [code, setCode] = useState<string>('');
    const [language, setLanguage] = useState<string>('python');
    const [output, setOutput] = useState<string>('');
    const [error, setError] = useState<string | null>(null);

    const handleRunCode = async () => {
        try {
            setError(null);
            const response = await fetch('/api/code/execute', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ code, language }),
            });
            const result = await response.json();
            setOutput(result.output);
            setError(result.error || null);
        } catch (err) {
            setOutput('');
            setError('Error executing code');
        }
    };

    const handleChangeLanguage = (lang: string) => {
        setLanguage(lang);
    };

    return (
        <div className="code-playground">
            <LanguageSelector
                languages={LANGUAGES}
                selectedLanguage={language}
                onLanguageChange={handleChangeLanguage}
            />
            <div className="code-editor-container">
                <textarea
                    value={code}
                    onChange={(e) => setCode(e.target.value)}
                    placeholder={`// Write your ${language} code here...`}
                    className="code-textarea"
                />
                <button onClick={handleRunCode} className="run-code-btn">Run Code</button>
            </div>
            <OutputPanel output={output} error={error} />
        </div>
    );
};

export default CodePlayground;