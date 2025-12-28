// DOM Elements
const chatInput = document.getElementById('chatInput');
const sendBtn = document.getElementById('sendBtn');
const messages = document.getElementById('messages');
const messagesContainer = document.getElementById('messagesContainer');
const welcomeScreen = document.getElementById('welcomeScreen');
const newChatBtn = document.getElementById('newChatBtn');
const modelSelect = document.getElementById('modelSelect');
const chatHistory = document.getElementById('chatHistory');

// State
let conversationHistory = [];
let currentSessionId = Date.now();

// Auto-resize textarea
chatInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 200) + 'px';
    
    // Enable/disable send button
    sendBtn.disabled = !this.value.trim();
});

// Send message on Enter (Shift+Enter for new line)
chatInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

// Send button click
sendBtn.addEventListener('click', sendMessage);

// Suggestion cards
document.querySelectorAll('.suggestion-card').forEach(card => {
    card.addEventListener('click', () => {
        const prompt = card.dataset.prompt;
        chatInput.value = prompt;
        sendMessage();
    });
});

// New chat button
newChatBtn.addEventListener('click', startNewChat);

// Send message function
async function sendMessage() {
    const message = chatInput.value.trim();
    if (!message) return;

    // Hide welcome screen
    welcomeScreen.style.display = 'none';

    // Add user message
    addMessage('user', message);
    
    // Clear input
    chatInput.value = '';
    chatInput.style.height = 'auto';
    sendBtn.disabled = true;

    // Show typing indicator
    showTypingIndicator();

    // Get AI response
    try {
        const response = await getAIResponse(message);
        hideTypingIndicator();
        addMessage('assistant', response);
        
        // Add to conversation history
        conversationHistory.push(
            { role: 'user', content: message },
            { role: 'assistant', content: response }
        );
        
        // Update history
        updateChatHistory(message);
        
        // Save to backend
        saveToBackend(message, response);
    } catch (error) {
        hideTypingIndicator();
        addMessage('assistant', 'Sorry, I encountered an error. Please try again.');
    }
}

// Add message to chat
function addMessage(role, content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message';
    
    const avatar = role === 'user' ? '👤' : '🪼';
    const roleName = role === 'user' ? 'You' : 'Jelly';
    
    messageDiv.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">
            <div class="message-role">${roleName}</div>
            <div class="message-text">${formatMessage(content)}</div>
            <div class="message-actions">
                <button class="message-action-btn" onclick="copyMessage(this)">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
                        <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
                    </svg>
                    Copy
                </button>
                ${role === 'assistant' ? `
                    <button class="message-action-btn" onclick="regenerateResponse(this)">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <polyline points="23 4 23 10 17 10"></polyline>
                            <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path>
                        </svg>
                        Regenerate
                    </button>
                ` : ''}
            </div>
        </div>
    `;
    
    messages.appendChild(messageDiv);
    scrollToBottom();
    
    // Store in history
    conversationHistory.push({ role, content, timestamp: new Date().toISOString() });
}

// Format message (convert markdown-style code to HTML)
function formatMessage(text) {
    // Code blocks
    text = text.replace(/```(\w+)?\n([\s\S]*?)```/g, (match, lang, code) => {
        return `<pre><code class="language-${lang || 'plaintext'}">${escapeHtml(code.trim())}</code></pre>`;
    });
    
    // Inline code
    text = text.replace(/`([^`]+)`/g, '<code>$1</code>');
    
    // Bold
    text = text.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    
    // Line breaks
    text = text.replace(/\n/g, '<br>');
    
    return text;
}

// Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Get AI response
async function getAIResponse(userMessage) {
    const msg = userMessage.toLowerCase();
    
    // Determine model type based on message content
    let modelType = 'general';
    if (msg.includes('code') || msg.includes('function') || msg.includes('debug') || msg.includes('python') || msg.includes('javascript')) {
        modelType = 'code';
    } else if (msg.includes('creative') || msg.includes('story') || msg.includes('design') || msg.includes('brainstorm')) {
        modelType = 'creative';
    }
    
    // Get selected model from dropdown
    const selectedModel = modelSelect?.value || 'general';
    if (selectedModel === 'jelly-code') modelType = 'code';
    else if (selectedModel === 'jelly-creative') modelType = 'creative';
    
    // Try to call backend API with Gemini
    try {
        const response = await fetch('http://localhost:5000/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ 
                message: userMessage,
                model_type: modelType,
                context: conversationHistory.slice(-10) // Last 10 messages for context
            })
        });
        
        if (response.ok) {
            const data = await response.json();
            return data.response;
        }
    } catch (error) {
        console.log('Backend not available, using fallback responses');
    }
    
    // Fallback responses
    if (msg.includes('python')) {
        return generatePythonResponse();
    } else if (msg.includes('javascript') || msg.includes('js')) {
        return generateJavaScriptResponse();
    } else if (msg.includes('debug') || msg.includes('error') || msg.includes('bug')) {
        return generateDebuggingResponse();
    } else if (msg.includes('help') || msg.includes('what can you do')) {
        return generateHelpResponse();
    } else if (msg.includes('plan') || msg.includes('schedule') || msg.includes('organize')) {
        return generatePlanningResponse();
    } else if (msg.includes('explain')) {
        return generateExplanationResponse(msg);
    } else {
        return generateGeneralResponse(userMessage);
    }
}

// Generate coding responses
function generatePythonResponse() {
    return `Here's a Python solution:

\`\`\`python
def reverse_string(text):
    """Reverse a string using Python slicing."""
    return text[::-1]

# Example usage
original = "Hello, World!"
reversed_text = reverse_string(original)
print(f"Original: {original}")
print(f"Reversed: {reversed_text}")
# Output: !dlroW ,olleH
\`\`\`

**Key points:**
- Uses Python's slice notation \`[::-1]\` for efficient reversal
- Time complexity: O(n)
- Works with any string including Unicode characters

Need help with something else?`;
}

function generateJavaScriptResponse() {
    return `Here's a JavaScript example:

\`\`\`javascript
// Async function with error handling
async function fetchUserData(userId) {
    try {
        const response = await fetch(\`https://api.example.com/users/\${userId}\`);
        
        if (!response.ok) {
            throw new Error(\`HTTP error! status: \${response.status}\`);
        }
        
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Failed to fetch user:', error);
        throw error;
    }
}

// Usage
fetchUserData(123)
    .then(user => console.log('User:', user))
    .catch(err => console.error('Error:', err));
\`\`\`

**Features:**
- ✅ Async/await for clean asynchronous code
- ✅ Proper error handling with try/catch
- ✅ HTTP status checking
- ✅ Promise chaining for flexibility`;
}

function generateDebuggingResponse() {
    return `Let me help you debug! Here's a systematic approach:

**🔍 Debugging Checklist:**

1. **Read the error message carefully**
   - What type of error? (SyntaxError, TypeError, etc.)
   - Which line is causing it?
   - What's the stack trace?

2. **Common issues to check:**
   - Variable naming (typos, undefined variables)
   - Data types (trying to call methods on wrong types)
   - Null/undefined values
   - Array bounds
   - Async/timing issues

3. **Debugging techniques:**
   \`\`\`javascript
   // Add console logs
   console.log('Variable value:', myVar);
   
   // Use debugger statement
   debugger;
   
   // Check types
   console.log(typeof myVariable);
   \`\`\`

Share your specific error and I'll help you fix it!`;
}

function generateHelpResponse() {
    return `Hi! I'm **Jelly**, your AI assistant for coding and daily tasks. Here's what I can help with:

**💻 Coding:**
- Write code in 20+ languages (Python, JavaScript, Java, C++, Go, Rust, etc.)
- Debug errors and fix bugs
- Explain programming concepts
- Review and optimize code
- Generate unit tests

**📚 Learning:**
- Explain complex topics simply
- Provide tutorials and examples
- Best practices and design patterns

**📅 Daily Tasks:**
- Plan and organize your day
- Create to-do lists
- Set reminders
- Draft emails and documents

**🔧 Features:**
- RAG knowledge base for accurate answers
- LangGraph workflows for complex tasks
- Continuous learning from conversations

Just ask me anything! I'm here to help. 🚀`;
}

function generatePlanningResponse() {
    return `Let me help you organize! Here's a structured daily plan:

**📅 Daily Plan Template**

**Morning (6:00 - 9:00 AM)**
- ☐ Wake up and morning routine
- ☐ Exercise or meditation (30 mins)
- ☐ Healthy breakfast
- ☐ Review goals for the day

**Work Hours (9:00 AM - 5:00 PM)**
- ☐ Check and respond to urgent messages
- ☐ Focus block 1: Most important task (2 hours)
- ☐ Break (15 mins)
- ☐ Focus block 2: Secondary tasks (2 hours)
- ☐ Lunch break (1 hour)
- ☐ Meetings and collaborations
- ☐ Focus block 3: Wrap up tasks

**Evening (5:00 - 10:00 PM)**
- ☐ Dinner and relaxation
- ☐ Personal projects or learning
- ☐ Review the day
- ☐ Prepare for tomorrow

**💡 Tips:**
- Prioritize 3 main tasks each day
- Take regular breaks (Pomodoro technique)
- Block time for deep work
- Leave buffer time for unexpected tasks

What specific tasks would you like to plan?`;
}

function generateExplanationResponse(msg) {
    if (msg.includes('async')) {
        return `**Async/Await Explained** 🎯

Async/await is JavaScript's way to handle asynchronous operations more cleanly:

**Before async/await (Callbacks):**
\`\`\`javascript
fetchData(function(data) {
    processData(data, function(result) {
        saveResult(result, function() {
            console.log('Done!');
        });
    });
});
// "Callback hell" 😱
\`\`\`

**With async/await:**
\`\`\`javascript
async function handleData() {
    const data = await fetchData();
    const result = await processData(data);
    await saveResult(result);
    console.log('Done!');
}
// Clean and readable! ✨
\`\`\`

**Key concepts:**
- \`async\` function always returns a Promise
- \`await\` pauses execution until Promise resolves
- Use try/catch for error handling
- Makes asynchronous code look synchronous

Think of it like waiting in line: you \`await\` your turn before proceeding!`;
    }
    
    return `I'd be happy to explain! Could you be more specific about what you'd like to learn? For example:
- Programming concepts (async/await, closures, etc.)
- Algorithms (sorting, searching, etc.)
- Design patterns (MVC, Observer, etc.)
- Technology (how databases work, etc.)`;
}

function generateGeneralResponse(userMessage) {
    return `I understand you're asking about: "${userMessage}"

As your AI assistant, I can help with:

**🔹 For coding questions:** Just describe what you want to build or the problem you're facing
**🔹 For daily tasks:** Tell me what you need to organize or plan
**🔹 For learning:** Ask me to explain concepts or provide examples

Try being more specific, for example:
- "Write a Python function to calculate factorial"
- "Help me plan my work week"
- "Explain how promises work in JavaScript"

What would you like to know more about?`;
}

// Typing indicator
function showTypingIndicator() {
    const indicator = document.createElement('div');
    indicator.className = 'message';
    indicator.id = 'typingIndicator';
    indicator.innerHTML = `
        <div class="message-avatar">🪼</div>
        <div class="message-content">
            <div class="message-role">Jelly</div>
            <div class="typing-indicator">
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
            </div>
        </div>
    `;
    messages.appendChild(indicator);
    scrollToBottom();
}

function hideTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) indicator.remove();
}

// Scroll to bottom
function scrollToBottom() {
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Copy message
function copyMessage(btn) {
    const messageText = btn.closest('.message-content').querySelector('.message-text');
    const text = messageText.innerText;
    
    navigator.clipboard.writeText(text).then(() => {
        const originalHTML = btn.innerHTML;
        btn.innerHTML = '✓ Copied';
        setTimeout(() => {
            btn.innerHTML = originalHTML;
        }, 2000);
    });
}

// Regenerate response
async function regenerateResponse(btn) {
    // Find the last user message
    const allMessages = messages.querySelectorAll('.message');
    let lastUserMessage = '';
    
    for (let i = allMessages.length - 1; i >= 0; i--) {
        if (allMessages[i].querySelector('.message-role').textContent === 'You') {
            lastUserMessage = allMessages[i].querySelector('.message-text').innerText;
            break;
        }
    }
    
    // Remove current assistant message
    btn.closest('.message').remove();
    
    // Generate new response
    showTypingIndicator();
    const response = await getAIResponse(lastUserMessage);
    hideTypingIndicator();
    addMessage('assistant', response);
}

// Update chat history
function updateChatHistory(message) {
    const historySection = chatHistory.querySelector('.history-section');
    
    // Remove active class from all items
    chatHistory.querySelectorAll('.history-item').forEach(item => {
        item.classList.remove('active');
    });
    
    // Add new history item
    const historyItem = document.createElement('div');
    historyItem.className = 'history-item active';
    historyItem.innerHTML = `
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
        </svg>
        <span class="history-text">${message.substring(0, 30)}...</span>
    `;
    
    historySection.appendChild(historyItem);
}

// Start new chat
function startNewChat() {
    messages.innerHTML = '';
    welcomeScreen.style.display = 'block';
    conversationHistory = [];
    currentSessionId = Date.now();
}

// Save to backend
async function saveToBackend(userMessage, assistantResponse) {
    try {
        await fetch('http://localhost:5000/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                messages: conversationHistory
            })
        });
    } catch (error) {
        console.log('Could not save to backend:', error);
    }
}

// Focus input on load
window.addEventListener('load', () => {
    chatInput.focus();
});
