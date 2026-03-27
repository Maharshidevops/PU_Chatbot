const chatMessages = document.getElementById('chat-messages');
const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const resetBtn = document.getElementById('reset-btn');

// Unique session ID for the backend
let sessionId = Math.random().toString(36).substring(7);

resetBtn.addEventListener('click', () => {
  if (confirm('Are you sure you want to reset the conversation?')) {
    sessionId = Math.random().toString(36).substring(7);
    chatMessages.innerHTML = `
            <div class="message bot-message animate-in">
                <div class="message-content">
                Conversation reset. Welcome back to <strong>Parul Uni Guide</strong>!
                </div>
            </div>
            <div class="message bot-message animate-in" style="animation-delay: 0.2s">
                <div class="message-content">
                To get started, please tell me:
                <ul>
                    <li>Are you in <strong>10th</strong> or <strong>12th</strong>?</li>
                    <li>What is your <strong>Stream</strong> (Science / Commerce / Arts)?</li>
                    <li>What is your <strong>Total Percentage</strong>?</li>
                </ul>
                <em>Example: 12th Science 78%</em>
                </div>
            </div>
        `;
  }
});


async function getChatResponse(message) {
  try {
    const response = await fetch('http://127.0.0.1:5000/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: message,
        session_id: sessionId
      })
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      return `⚠️ ${errorData.error || `Server error: ${response.status}`}${errorData.details ? `\n\n${errorData.details}` : ''}`;
    }

    const data = await response.json();
    return data.response;
  } catch (error) {
    console.error("API Error:", error);
    if (error.message.includes('Failed to fetch')) {
      return "I couldn't connect to the Python backend. Please make sure the server is running on port 5000.";
    }
    return `⚠️ ${error.message}`;
  }
}

function appendMessage(role, text) {
  const messageDiv = document.createElement('div');
  messageDiv.className = `message ${role}-message animate-in`;

  // Convert basic markdown format for tables to something cleaner if needed
  // But the model is instructed to provide HTML tables directly
  messageDiv.innerHTML = `<div class="message-content">${text}</div>`;

  chatMessages.appendChild(messageDiv);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

chatForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const text = userInput.value.trim();
  if (!text) return;

  userInput.value = '';
  appendMessage('user', text);

  // Show loading state with a pulsed animation
  const loadingDiv = document.createElement('div');
  loadingDiv.className = 'message bot-message animate-in loading-dots';
  loadingDiv.innerHTML = '<div class="message-content"><span class="pulse"></span> Guidance in progress...</div>';
  chatMessages.appendChild(loadingDiv);
  chatMessages.scrollTop = chatMessages.scrollHeight;

  const response = await getChatResponse(text);

  // Remove loading state and show actual response
  chatMessages.removeChild(loadingDiv);
  appendMessage('bot', response);
});
