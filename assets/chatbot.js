const chatMessages = document.getElementById('chat-messages');
const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const resetBtn = document.getElementById('reset-btn');
const imageInput = document.getElementById('image-input');
const imagePreview = document.getElementById('image-preview');

// Unique session ID for the backend
let sessionId = Math.random().toString(36).substring(7);
let attachedImageDataUrl = null;
let attachedImageName = null;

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
        session_id: sessionId,
        image: attachedImageDataUrl,
        image_name: attachedImageName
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

  let contentHtml = '';
  if (text) {
    contentHtml += `<div class="message-text">${text}</div>`;
  }
  if (role === 'user' && attachedImageDataUrl) {
    contentHtml += `<img class="message-image" src="${attachedImageDataUrl}" alt="Uploaded image">`;
  }

  messageDiv.innerHTML = `<div class="message-content">${contentHtml}</div>`;

  chatMessages.appendChild(messageDiv);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

chatForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const text = userInput.value.trim();
  if (!text && !attachedImageDataUrl) return;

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

  clearImageAttachment();
});

function setImagePreview(dataUrl, fileName) {
  if (!imagePreview) return;
  imagePreview.classList.add('active');
  imagePreview.innerHTML = `
    <img src="${dataUrl}" alt="Selected image">
    <button type="button" class="remove-image">Remove</button>
    <span class="image-name">${fileName || 'image'}</span>
  `;

  const removeBtn = imagePreview.querySelector('.remove-image');
  if (removeBtn) {
    removeBtn.addEventListener('click', () => {
      clearImageAttachment();
    });
  }
}

function clearImageAttachment() {
  attachedImageDataUrl = null;
  attachedImageName = null;
  if (imageInput) imageInput.value = '';
  if (imagePreview) {
    imagePreview.classList.remove('active');
    imagePreview.innerHTML = '';
  }
}

if (imageInput) {
  imageInput.addEventListener('change', () => {
    const file = imageInput.files && imageInput.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = () => {
      attachedImageDataUrl = reader.result;
      attachedImageName = file.name;
      setImagePreview(attachedImageDataUrl, attachedImageName);
    };
    reader.readAsDataURL(file);
  });
}

// Width control buttons logic
const wPlusBtn = document.getElementById('w-plus-btn');
const wMinusBtn = document.getElementById('w-minus-btn');

if (wPlusBtn) {
  wPlusBtn.addEventListener('click', () => {
    window.parent.postMessage({ type: 'resize-chatbot', action: 'increase' }, '*');
  });
}

if (wMinusBtn) {
  wMinusBtn.addEventListener('click', () => {
    window.parent.postMessage({ type: 'resize-chatbot', action: 'decrease' }, '*');
  });
}

// Voice Integration
const micBtn = document.getElementById('mic-btn');
let recognition;

if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  recognition = new SpeechRecognition();
  recognition.continuous = false;
  recognition.interimResults = false;
  recognition.lang = 'en-US';

  // Toggle recording state
  let isRecording = false;

  micBtn.addEventListener('click', () => {
    if (isRecording) {
      recognition.stop();
    } else {
      try {
        recognition.start();
      } catch (err) {
        console.error("Speech Recognition Error:", err);
      }
    }
  });

  recognition.onstart = () => {
    isRecording = true;
    micBtn.classList.add('recording');
    userInput.placeholder = "Listening...";
  };

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    userInput.value += (userInput.value ? ' ' : '') + transcript;
  };

  recognition.onend = () => {
    isRecording = false;
    micBtn.classList.remove('recording');
    userInput.placeholder = "Type your message...";
    
    // Optionally auto-submit if there's text
    if (userInput.value.trim() !== '') {
      chatForm.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
    }
  };

  recognition.onerror = (event) => {
    console.error('Speech recognition error detected: ' + event.error);
    isRecording = false;
    micBtn.classList.remove('recording');
    userInput.placeholder = "Type your message...";
  };
} else {
  // Hide mic button if Speech API is not supported in the browser
  if (micBtn) {
    micBtn.style.display = 'none';
  }
}
