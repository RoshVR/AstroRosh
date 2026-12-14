// Chat Widget Implementation
const chatWidget = document.getElementById('ai-chat-widget');
chatWidget.innerHTML = `
    <div id="chat-container" class="hidden fixed bottom-24 right-6 w-96 bg-stone-900 border border-purple-500 rounded-lg shadow-2xl flex flex-col" style="height: 500px; max-height: 80vh;">
        <div class="p-4 bg-purple-600 rounded-t-lg flex justify-between items-center">
            <h3 class="font-bold text-white flex items-center gap-2">
                <i class="fa-solid fa-crystal-ball"></i>
                Chat Místico
            </h3>
            <button id="chat-close" class="text-white hover:text-stone-300">
                <i class="fa-solid fa-times"></i>
            </button>
        </div>
        <div id="chat-messages" class="flex-1 overflow-y-auto p-4 space-y-3">
            <div class="flex gap-2">
                <div class="w-8 h-8 rounded-full bg-purple-600 flex items-center justify-center flex-shrink-0">
                    <i class="fa-solid fa-sparkles text-sm"></i>
                </div>
                <div class="bg-stone-800 rounded-lg p-3 max-w-xs">
                    <p class="text-stone-300 text-sm">¡Saludos, buscador de luz! 🌙✨ Soy tu guía espiritual en AstroRosh. Estoy aquí para iluminar tus preguntas sobre el tarot, la astrología y los misterios del cosmos. ¿Qué deseas explorar hoy?</p>
                </div>
            </div>
        </div>
        <div class="p-4 border-t border-stone-700">
            <form id="chat-form" class="flex gap-2">
                <input 
                    type="text" 
                    id="chat-input" 
                    placeholder="Escribe tu pregunta..." 
                    class="flex-1 bg-stone-800 text-white border border-stone-700 rounded-lg px-4 py-2 focus:outline-none focus:border-purple-500"
                    autocomplete="off"
                />
                <button 
                    type="submit" 
                    class="bg-purple-600 text-white px-4 py-2 rounded-lg hover:bg-purple-700 transition-colors disabled:bg-stone-700 disabled:cursor-not-allowed"
                    id="chat-send-btn"
                >
                    <i class="fa-solid fa-paper-plane"></i>
                </button>
            </form>
        </div>
    </div>
    <button id="chat-toggle" class="bg-purple-600 text-white w-16 h-16 rounded-full flex items-center justify-center shadow-lg hover:bg-purple-700 transition-transform hover:scale-110">
        <i class="fa-solid fa-robot text-2xl"></i>
    </button>
`;

document.querySelector('footer').innerHTML = `<div class="container mx-auto py-6 px-4 sm:px-6 lg:px-8 text-center text-stone-400"><p>&copy; 2025 AstroRosh. Todos los derechos reservados.</p><p class="text-xs mt-2">La astrología y el tarot son herramientas de autoconocimiento.</p></div>`;

document.addEventListener('DOMContentLoaded', () => {
    // Lógica de navegación principal
    const mainSections = document.querySelectorAll('.main-section');
    const navLinks = document.querySelectorAll('.nav-link');
    const mobileMenu = document.getElementById('mobile-menu');
    const mobileMenuButton = document.getElementById('mobile-menu-button');

    const showSection = (targetId) => { 
        if (targetId) {
            mainSections.forEach(s => s.classList.toggle('hidden', s.id !== targetId)); 
            if (mobileMenu) {
                mobileMenu.classList.add('hidden'); 
            }
            window.scrollTo(0, 0);
            
            // Cambiar fondo según la sección
            document.querySelectorAll('.animated-bg').forEach(bg => bg.style.opacity = '0');
            const targetBg = document.getElementById(`${targetId.replace('-section', '-bg')}`);
            if (targetBg) {
                targetBg.style.opacity = '1';
            }
        }
    };

    navLinks.forEach(link => {
        if(link.dataset.target) {
            link.addEventListener('click', (e) => { 
                e.preventDefault(); 
                showSection(link.dataset.target); 
            });
        }
    });

    if (mobileMenuButton) {
        mobileMenuButton.addEventListener('click', () => mobileMenu.classList.toggle('hidden'));
    }
    
    // --- CHAT WIDGET LOGIC ---
    const chatToggle = document.getElementById('chat-toggle');
    const chatClose = document.getElementById('chat-close');
    const chatContainer = document.getElementById('chat-container');
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const chatMessages = document.getElementById('chat-messages');
    const chatSendBtn = document.getElementById('chat-send-btn');

    function toggleChat() {
        chatContainer.classList.toggle('hidden');
        if (!chatContainer.classList.contains('hidden')) {
            chatInput.focus();
        }
    }

    function addMessage(content, isUser = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `flex gap-2 ${isUser ? 'justify-end' : ''}`;

        if (isUser) {
            messageDiv.innerHTML = `
                <div class="bg-purple-600 rounded-lg p-3 max-w-xs">
                    <p class="text-white text-sm">${content}</p>
                </div>
            `;
        } else {
            messageDiv.innerHTML = `
                <div class="w-8 h-8 rounded-full bg-purple-600 flex items-center justify-center flex-shrink-0">
                    <i class="fa-solid fa-sparkles text-sm"></i>
                </div>
                <div class="bg-stone-800 rounded-lg p-3 max-w-xs">
                    <p class="text-stone-300 text-sm">${content}</p>
                </div>
            `;
        }

        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'flex gap-2';
        typingDiv.innerHTML = `
            <div class="w-8 h-8 rounded-full bg-purple-600 flex items-center justify-center flex-shrink-0">
                <i class="fa-solid fa-sparkles text-sm"></i>
            </div>
            <div class="bg-stone-800 rounded-lg p-3">
                <div class="flex gap-1">
                    <div class="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style="animation-delay: 0ms"></div>
                    <div class="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style="animation-delay: 150ms"></div>
                    <div class="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style="animation-delay: 300ms"></div>
                </div>
            </div>
        `;
        chatMessages.appendChild(typingDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function removeTypingIndicator() {
        const indicator = document.getElementById('typing-indicator');
        if (indicator) {
            indicator.remove();
        }
    }

    async function sendMessage(message) {
        if (!message.trim()) return;

        // Agregar mensaje del usuario
        addMessage(message, true);
        chatInput.value = '';
        chatInput.disabled = true;
        chatSendBtn.disabled = true;

        // Mostrar indicador de escritura
        showTypingIndicator();

        try {
            const response = await ChatAPI.enviarMensaje(message);
            removeTypingIndicator();
            
            // El backend devuelve 'message' no 'respuesta'
            if (response.message) {
                addMessage(response.message);
            } else {
                addMessage('Lo siento, no pude procesar tu pregunta. Por favor intenta de nuevo.');
            }
        } catch (error) {
            console.error('Error en el chat:', error);
            removeTypingIndicator();
            addMessage('Disculpa, ocurrió un error al procesar tu mensaje. Por favor intenta nuevamente.');
        } finally {
            chatInput.disabled = false;
            chatSendBtn.disabled = false;
            chatInput.focus();
        }
    }

    if (chatToggle) {
        chatToggle.addEventListener('click', toggleChat);
    }

    if (chatClose) {
        chatClose.addEventListener('click', toggleChat);
    }

    if (chatForm) {
        chatForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const message = chatInput.value;
            sendMessage(message);
        });
    }
    
    // La lógica de las pestañas ahora está en los archivos de cada sección (ej. astrologia.js)
});
