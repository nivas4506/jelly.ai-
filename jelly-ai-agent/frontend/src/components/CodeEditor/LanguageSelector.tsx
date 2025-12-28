import React from 'react';

interface LanguageSelectorProps {
    languages: string[];
    selectedLanguage: string;
    onLanguageChange: (language: string) => void;
}

const LanguageSelector: React.FC<LanguageSelectorProps> = ({ languages, selectedLanguage, onLanguageChange }) => {
    return (
        <div className="language-selector">
            <label htmlFor="languageSelect">Language:</label>
            <select
                id="languageSelect"
                value={selectedLanguage}
                onChange={(e) => onLanguageChange(e.target.value)}
            >
                {languages.map((language) => (
                    <option key={language} value={language}>
                        {language}
                    </option>
                ))}
            </select>
        </div>
    );
};

export default LanguageSelector;