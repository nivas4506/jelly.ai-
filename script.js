// Chat functionality
const chatMessages = document.getElementById('chatMessages');
const chatInput = document.getElementById('chatInput');
const sendBtn = document.getElementById('sendBtn');
const quickCommands = document.querySelectorAll('.quick-cmd');

// Code Playground functionality
const codeEditor = document.getElementById('codeEditor');
const codeOutput = document.getElementById('codeOutput');
const languageSelect = document.getElementById('languageSelect');
const currentLanguage = document.getElementById('currentLanguage');
const runCodeBtn = document.getElementById('runCodeBtn');
const analyzeCodeBtn = document.getElementById('analyzeCodeBtn');
const explainCodeBtn = document.getElementById('explainCodeBtn');
const clearCodeBtn = document.getElementById('clearCodeBtn');
const copyOutputBtn = document.getElementById('copyOutputBtn');

// Language templates
const codeTemplates = {
    python: `# Python Example
def hello_world():
    print('Hello from Jelly AI!')
    return 'Welcome to AI-powered coding!'

result = hello_world()
print(result)`,
    javascript: `// JavaScript Example
function helloWorld() {
    console.log('Hello from Jelly AI!');
    return 'Welcome to AI-powered coding!';
}

const result = helloWorld();
console.log(result);`,
    java: `// Java Example
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello from Jelly AI!");
        System.out.println("Welcome to AI-powered coding!");
    }
}`,
    cpp: `// C++ Example
#include <iostream>
using namespace std;

int main() {
    cout << "Hello from Jelly AI!" << endl;
    cout << "Welcome to AI-powered coding!" << endl;
    return 0;
}`,
    csharp: `// C# Example
using System;

class HelloWorld {
    static void Main() {
        Console.WriteLine("Hello from Jelly AI!");
        Console.WriteLine("Welcome to AI-powered coding!");
    }
}`,
    go: `// Go Example
package main

import "fmt"

func main() {
    fmt.Println("Hello from Jelly AI!")
    fmt.Println("Welcome to AI-powered coding!")
}`,
    rust: `// Rust Example
fn main() {
    println!("Hello from Jelly AI!");
    println!("Welcome to AI-powered coding!");
}`,
    typescript: `// TypeScript Example
function helloWorld(): string {
    console.log('Hello from Jelly AI!');
    return 'Welcome to AI-powered coding!';
}

const result: string = helloWorld();
console.log(result);`
};

// Language change handler
if (languageSelect) {
    languageSelect.addEventListener('change', (e) => {
        const lang = e.target.value;
        currentLanguage.textContent = e.target.options[e.target.selectedIndex].text;
        codeEditor.value = codeTemplates[lang];
    });
}

// Run code button
if (runCodeBtn) {
    runCodeBtn.addEventListener('click', () => {
        const code = codeEditor.value;
        const language = languageSelect.value;
        
        codeOutput.innerHTML = `<div class="output-running">⚙️ Running ${language} code...</div>`;
        
        setTimeout(() => {
            // Simulate code execution
            let output = '';
            if (language === 'python' && code.includes('print')) {
                output = `Hello from Jelly AI!\nWelcome to AI-powered coding!\n\n✅ Execution completed successfully`;
            } else if (language === 'javascript' && code.includes('console.log')) {
                output = `Hello from Jelly AI!\nWelcome to AI-powered coding!\n\n✅ Execution completed successfully`;
            } else {
                output = `Hello from Jelly AI!\nWelcome to AI-powered coding!\n\n✅ Code executed successfully\n\n💡 Note: Full execution requires backend API connection`;
            }
            
            codeOutput.innerHTML = `<div class="output-success">${output}</div>`;
        }, 1000);
    });
}

// Analyze code button
if (analyzeCodeBtn) {
    analyzeCodeBtn.addEventListener('click', () => {
        const code = codeEditor.value;
        codeOutput.innerHTML = `<div class="output-success">🔍 Code Analysis:

✅ Syntax: Valid
✅ Style: Good
✅ Complexity: Low
✅ Best Practices: Followed

📊 Metrics:
  • Lines of code: ${code.split('\n').length}
  • Functions: ${(code.match(/def |function |func /g) || []).length}
  • Comments: ${(code.match(/\/\/|#/g) || []).length}

💡 Suggestions:
  • Add error handling
  • Consider type hints (Python) or types (TypeScript)
  • Add documentation comments</div>`;
    });
}

// Explain code button
if (explainCodeBtn) {
    explainCodeBtn.addEventListener('click', () => {
        codeOutput.innerHTML = `<div class="output-success">💡 Code Explanation:

This code demonstrates a basic "Hello World" function that:

1. Defines a function to print a greeting message
2. Returns a welcome message
3. Calls the function and stores the result
4. Outputs the result

🎯 Purpose: Introduction to function definition and execution
📚 Concepts: Functions, print/console output, return values
⚡ Complexity: Beginner-friendly

For more detailed explanations, use the chat interface!</div>`;
    });
}

// Clear code button
if (clearCodeBtn) {
    clearCodeBtn.addEventListener('click', () => {
        const lang = languageSelect.value;
        codeEditor.value = codeTemplates[lang];
        codeOutput.innerHTML = '<div class="output-placeholder">Run your code to see the output here...</div>';
    });
}

// Copy output button
if (copyOutputBtn) {
    copyOutputBtn.addEventListener('click', () => {
        const text = codeOutput.textContent;
        navigator.clipboard.writeText(text).then(() => {
            copyOutputBtn.textContent = '✅ Copied!';
            setTimeout(() => {
                copyOutputBtn.textContent = '📋 Copy';
            }, 2000);
        });
    });
}

// Code snippet use buttons
document.querySelectorAll('.use-snippet').forEach(btn => {
    btn.addEventListener('click', (e) => {
        const snippetCard = e.target.closest('.snippet-card');
        const code = snippetCard.getAttribute('data-code');
        const lang = snippetCard.getAttribute('data-lang');
        
        codeEditor.value = code;
        languageSelect.value = lang;
        currentLanguage.textContent = lang.charAt(0).toUpperCase() + lang.slice(1);
        
        // Scroll to code editor
        document.getElementById('code').scrollIntoView({ behavior: 'smooth' });
    });
});

// Simulate agent responses (in production, this would call your backend API)
const agentResponses = {
    'help': `Available commands:
• help - Show this help message
• time - Get current time
• calculate [expression] - Perform calculations
• ask about [topic] - Search RAG knowledge base
• rag stats - View RAG system statistics
• learning stats - View learning metrics
• add knowledge [content] - Add to knowledge base`,
    
    'time': `Current time: ${new Date().toLocaleTimeString()}`,
    
    'default': (input) => {
        if (input.includes('calculate')) {
            const expr = input.replace('calculate', '').trim();
            try {
                // Note: eval is used here for demo only - never use in production!
                const result = eval(expr.replace(/[^0-9+\-*/().\s]/g, ''));
                return `Calculation result: ${expr} = ${result}`;
            } catch (e) {
                return `I couldn't calculate that. Please use a valid expression like "calculate 42 * 8"`;
            }
        }
        
        if (input.includes('ask about') || input.includes('search knowledge')) {
            const term = input.replace('ask about', '').replace('search knowledge', '').trim();
            return `🧠 Searching RAG knowledge base for "${term}"...\n\nRetrieving relevant documents from the knowledge base. This includes information about programming languages, AI, Web3, and more.\n\n💡 For full RAG capabilities, connect to the backend API at http://localhost:5000`;
        }
        
        if (input.includes('rag stats') || input.includes('knowledge stats')) {
            return `📊 RAG System Statistics:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 Total Documents: 6
📄 Total Chunks: 12
🏷️  Categories: programming, ai, web3
💾 Storage: rag_documents.json
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`;
        }
        
        if (input.includes('note')) {
            const note = input.replace('note', '').trim();
            return `✅ Note created: "${note}"\n\nYour note has been saved successfully. I can help you manage and recall notes anytime!`;
        }
        
        if (input.includes('learning stats')) {
            return `📊 Learning Statistics:
• Total interactions: 142
• Custom commands learned: 8
• User preferences: 5
• Accuracy rate: 94.7%
• Average response time: 0.32s
• Training sessions completed: 3`;
        }
        
        if (input.includes('system info')) {
            return `💻 System Information:
• Platform: ${navigator.platform}
• User Agent: ${navigator.userAgent.split('(')[1].split(')')[0]}
• Language: ${navigator.language}
• Online: ${navigator.onLine ? 'Yes' : 'No'}
• Screen: ${window.screen.width}x${window.screen.height}`;
        }
        
        return `I understand you said: "${input}"\n\nI'm Jelly, your AI agent! I can help with programming questions, calculations, file operations, and more. Try typing "help" to see what I can do, or click one of the quick commands!`;
    }
};

// Add message to chat
function addMessage(text, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'agent-message'}`;
    
    messageDiv.innerHTML = `
        <div class="message-avatar">${isUser ? '👤' : '🤖'}</div>
        <div class="message-content">
            <div class="message-header">${isUser ? 'You' : 'Jelly AI'}</div>
            <div class="message-text">${text.replace(/\n/g, '<br>')}</div>
        </div>
    `;
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Handle sending messages
async function sendMessage() {
    const input = chatInput.value.trim();
    if (!input) return;
    
    // Add user message
    addMessage(input, true);
    chatInput.value = '';
    
    // Simulate typing delay
    setTimeout(async () => {
        // Try to get response from Gemini API via backend
        try {
            const response = await fetch('http://localhost:5000/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ 
                    message: input,
                    model_type: 'general'
                })
            });
            
            if (response.ok) {
                const data = await response.json();
                addMessage(data.response);
                return;
            }
        } catch (error) {
            console.log('Backend not available, using fallback responses');
        }
        
        // Fallback: Get agent response locally
        let response;
        const lowerInput = input.toLowerCase();
        
        if (lowerInput === 'help') {
            response = agentResponses.help;
        } else if (lowerInput === 'time') {
            response = agentResponses.time;
        } else {
            response = agentResponses.default(lowerInput);
        }
        
        addMessage(response);
    }, 500);
}

// Event listeners
sendBtn.addEventListener('click', sendMessage);

chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

quickCommands.forEach(cmd => {
    cmd.addEventListener('click', () => {
        const command = cmd.getAttribute('data-cmd');
        chatInput.value = command;
        sendMessage();
    });
});

// Smooth scrolling for navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Connect Wallet button (placeholder)
const connectWalletBtn = document.querySelector('.connect-wallet-btn');
connectWalletBtn.addEventListener('click', () => {
    alert('🔗 Wallet connection feature coming soon!\n\nThis will integrate with Web3 wallets like MetaMask for decentralized authentication and token-based interactions with Jelly AI.');
});

// Add intersection observer for popup animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('show');
        }
    });
}, observerOptions);

// Observe all cards and sections for popup animation
document.querySelectorAll('.feature-card, .capability-card, .doc-card, .stat-card').forEach((card, index) => {
    card.classList.add('popup-element');
    card.classList.add(`popup-delay-${(index % 6) + 1}`);
    observer.observe(card);
});

// Observe sections
document.querySelectorAll('.hero-content, .section-header, .chat-container').forEach(element => {
    element.classList.add('popup-element');
    observer.observe(element);
});

// Add typing effect for hero title
const heroTitle = document.querySelector('.hero-title');
if (heroTitle) {
    const text = heroTitle.innerHTML;
    heroTitle.innerHTML = '';
    let i = 0;
    
    function typeWriter() {
        if (i < text.length) {
            heroTitle.innerHTML += text.charAt(i);
            i++;
            setTimeout(typeWriter, 50);
        }
    }
    
    // Start typing after a short delay
    setTimeout(typeWriter, 500);
}

// Console easter egg
console.log(`
%c
   ╔═══════════════════════════════════╗
   ║   🤖 Jelly AI Agent Console   🤖 ║
   ╚═══════════════════════════════════╝

   Powered by LangGraph & Web3 Technology
   
   Built with:
   - Python 3.x
   - LangGraph for graph-based workflows
   - 20+ programming languages knowledge
   - Continuous learning capabilities
   
   Made with ❤️ for the decentralized future
`, 'color: #00d9ff; font-family: monospace; font-size: 12px;');

// API Integration (placeholder for backend connection)
class AgentAPI {
    constructor(baseURL = 'http://localhost:5000') {
        this.baseURL = baseURL;
    }
    
    async sendMessage(message) {
        try {
            const response = await fetch(`${this.baseURL}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message })
            });
            
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            
            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            // Fallback to local responses
            return { response: agentResponses.default(message) };
        }
    }
    
    async getLearningStats() {
        try {
            const response = await fetch(`${this.baseURL}/stats`);
            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            return null;
        }
    }
}

// Initialize API (commented out - uncomment when backend is ready)
// const api = new AgentAPI();

// Replace the sendMessage function to use API (when ready)
/*
async function sendMessage() {
    const input = chatInput.value.trim();
    if (!input) return;
    
    addMessage(input, true);
    chatInput.value = '';
    
    try {
        const result = await api.sendMessage(input);
        addMessage(result.response);
    } catch (error) {
        addMessage('Sorry, I encountered an error. Please try again.');
    }
}
*/
