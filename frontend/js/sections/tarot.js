document.addEventListener('DOMContentLoaded', () => {
    // --- LÓGICA DE PESTAÑAS DE TAROT ---
    const tarotSection = document.getElementById('tarot-section');
    if (tarotSection) {
        const tabButtons = tarotSection.querySelectorAll('.tab-button');
        const tabContents = tarotSection.querySelectorAll('.tab-content');

        tabButtons.forEach(button => {
            button.addEventListener('click', () => {
                const targetTab = button.dataset.tab;

                // Desactivar todos los botones y activar el actual
                tabButtons.forEach(btn => {
                    btn.classList.remove('tab-active');
                    btn.classList.add('tab-inactive');
                });
                button.classList.remove('tab-inactive');
                button.classList.add('tab-active');

                // Ocultar todos los contenidos de las pestañas
                tabContents.forEach(content => {
                    content.classList.add('hidden');
                });

                // Mostrar el contenido de la pestaña seleccionada
                const targetContent = document.getElementById(`${targetTab}-content`);
                if (targetContent) {
                    targetContent.classList.remove('hidden');
                }
            });
        });
    }

    // --- LÓGICA DEL TAROT INTERACTIVO (ACTUALIZADA CON BACKEND) ---
    let tarotDeckData = []; // Se cargará del backend

    const deckContainer = document.getElementById('tarot-deck-interactive');
    const shuffleBtn = document.getElementById('shuffle-btn');
    const spreadBtn = document.getElementById('spread-btn');
    const resetBtn = document.getElementById('reset-btn');
    const instructionEl = document.getElementById('tarot-instruction');
    const resultContainer = document.getElementById('tarot-result-interactive');
    const cardNameEl = document.getElementById('card-name-interactive');
    const cardInterpretationEl = document.getElementById('card-interpretation-interactive');
    let tarotState = 'initial';
    let shuffledDeck = [];

    // Cargar todas las cartas del backend
    async function loadTarotDeck() {
        try {
            tarotDeckData = await TarotAPI.obtenerTodasLasCartas();
            initDeck();
        } catch (error) {
            console.error('Error al cargar cartas del tarot:', error);
            instructionEl.textContent = 'Error al cargar las cartas. Por favor recarga la página.';
        }
    }

    function createCard(cardData, index) {
        const cardContainer = document.createElement('div');
        cardContainer.className = 'interactive-card-container';
        cardContainer.style.zIndex = index;
        cardContainer.dataset.cardName = cardData.nombre;
        // Icono actualizado a fa-wand-sparkles
        cardContainer.innerHTML = `<div class="interactive-card card-back"><i class="fa-solid fa-wand-sparkles text-5xl text-purple-300"></i></div><div class="interactive-card card-front"><img src="images/Rider/${cardData.imagen_url}" alt="${cardData.nombre}" class="w-full h-full object-cover"></div>`;
        cardContainer.addEventListener('click', () => handleCardClick(cardContainer, cardData));
        return cardContainer;
    }

    function initDeck() {
        if (!deckContainer) return;
        deckContainer.innerHTML = '';
        shuffledDeck = [...tarotDeckData].sort(() => Math.random() - 0.5).slice(0, 22);
        shuffledDeck.forEach((cardData, i) => {
            const cardElement = createCard(cardData, i);
            deckContainer.appendChild(cardElement);
        });
        tarotState = 'initial';
        updateControls();
    }

    function updateControls() {
        if (!spreadBtn) return;
        spreadBtn.disabled = tarotState !== 'shuffled';
        spreadBtn.classList.toggle('cursor-not-allowed', tarotState !== 'shuffled');
        spreadBtn.classList.toggle('bg-stone-600', tarotState !== 'shuffled');
        spreadBtn.classList.toggle('bg-purple-600', tarotState === 'shuffled');
        if (resultContainer) {
            resultContainer.classList.add('opacity-0');
        }
    }

    function handleShuffle() {
        if (tarotState === 'spreading' || tarotState === 'revealed' || tarotState === 'shuffling') return;
        tarotState = 'shuffling';
        instructionEl.textContent = 'Barajando las cartas...';
        
        const cards = document.querySelectorAll('.interactive-card-container');
        if (typeof anime !== 'undefined') {
            anime.remove(cards);
        
            // Animación de barajeo con efecto de carta moviéndose al fondo
            let shuffleCount = 0;
            const maxShuffles = 5;
            
            function shuffleOneCard() {
                if (shuffleCount >= maxShuffles) {
                    tarotState = 'shuffled';
                    instructionEl.textContent = "El mazo está barajado. Ahora, haz clic en 'Extender'.";
                    updateControls();
                    return;
                }
                
                // Verificar que haya cartas
                if (cards.length === 0) {
                    console.error('No hay cartas disponibles para barajar');
                    return;
                }
                
                // Obtener la carta superior (la que tiene el z-index más alto)
                const topCard = Array.from(cards).reduce((prev, current) => 
                    (parseInt(prev.style.zIndex) > parseInt(current.style.zIndex)) ? prev : current
                );
                
                // Animar la carta hacia la derecha y hacia abajo
                anime({
                    targets: topCard,
                    translateX: 200,
                    translateY: 50,
                    rotate: 15,
                    duration: 300,
                    easing: 'easeOutQuad',
                    complete: () => {
                        // Mover la carta al fondo del mazo
                        anime({
                            targets: topCard,
                            translateX: 0,
                            translateY: 0,
                            rotate: 0,
                            duration: 300,
                            easing: 'easeInQuad',
                            complete: () => {
                                // Reordenar el z-index
                                cards.forEach(card => {
                                    const currentZ = parseInt(card.style.zIndex);
                                    if (currentZ > 0) {
                                        card.style.zIndex = currentZ - 1;
                                    }
                                });
                                topCard.style.zIndex = cards.length - 1;
                                
                                shuffleCount++;
                                setTimeout(shuffleOneCard, 200);
                            }
                        });
                    }
                });
            }
            
            shuffleOneCard();
        }
    }

    function handleSpread() {
        if (tarotState !== 'shuffled') return;
        tarotState = 'spreading';
        instructionEl.textContent = 'Concéntrate y elige una carta.';
        deckContainer.classList.remove('cursor-pointer');
        const cards = document.querySelectorAll('.interactive-card-container');
        
        if (typeof anime !== 'undefined') {
            // Extender las cartas en abanico
            cards.forEach((card, i) => {
                const x = (i - (cards.length - 1) / 2) * 45;
                const y = Math.sin(i / 4) * -20;
                const rotate = (i - (cards.length - 1) / 2) * 6;
                
                // Agregar clase para efecto hover
                card.classList.add('spread-card');
                
                anime({
                    targets: card,
                    translateX: x,
                    translateY: y,
                    rotate: rotate,
                    duration: 1000,
                    easing: 'easeInOutExpo',
                    delay: i * 40,
                    complete: () => {
                        if (i === cards.length - 1) {
                            tarotState = 'spread';
                        }
                    }
                });
            });
        }
    }

    function handleCardClick(cardElement, cardData) {
        if (tarotState === 'initial' || tarotState === 'shuffled') {
            handleShuffle();
            return;
        }
        if (tarotState !== 'spread') return;
        tarotState = 'revealed';
        instructionEl.textContent = 'Tu mensaje ha sido revelado.';
        const cards = document.querySelectorAll('.interactive-card-container');
        if (typeof anime !== 'undefined') {
            cards.forEach(c => {
                if (c !== cardElement) anime({ targets: c, opacity: 0, duration: 500, easing: 'linear', pointerEvents: 'none' });
            });
            cardElement.classList.remove('spread-card');
            cardElement.classList.add('selected');
            cardElement.style.zIndex = 200;
            anime({ targets: cardElement, translateX: 0, translateY: -40, rotateY: '180deg', scale: 1.1, duration: 800 });
        }
        setTimeout(() => {
            cardNameEl.textContent = cardData.nombre;
            cardInterpretationEl.textContent = cardData.significado_general || cardData.energia_dia;
            resultContainer.classList.remove('opacity-0');
        }, 300);
    }
    
    function handleReset() {
        instructionEl.textContent = "Haz clic en el mazo o en 'Barajar' para comenzar.";
        deckContainer.classList.add('cursor-pointer');
        initDeck();
    }

    if (shuffleBtn) {
        shuffleBtn.addEventListener('click', handleShuffle);
    }
    if (deckContainer) {
        deckContainer.addEventListener('click', (e) => {
            if (e.target.closest('.interactive-card-container')) return;
            if (tarotState === 'initial' || tarotState === 'shuffled') handleShuffle();
        });
    }
    if (spreadBtn) {
        spreadBtn.addEventListener('click', handleSpread);
    }
    if (resetBtn) {
        resetBtn.addEventListener('click', handleReset);
    }
    
    // --- LÓGICA DE LA BIBLIOTECA DE CARTAS ---
    const cardListContainer = document.getElementById('card-list-container');
    const cardFilter = document.getElementById('card-filter');
    const tarotModal = document.getElementById('card-modal');
    const tarotModalContent = document.querySelector('#card-modal #modal-content'); // More specific selector
    const tarotModalCloseBtn = document.querySelector('#card-modal #modal-close-btn'); // More specific selector
    const modalCardName = document.getElementById('modal-card-name');
    const modalCardImage = document.getElementById('modal-card-image');
    const modalCardMeanings = document.getElementById('modal-card-meanings');

    function openTarotModal(cardData) {
        if (!tarotModal) return;
        modalCardName.textContent = cardData.nombre;
        modalCardImage.src = `images/Rider/${cardData.imagen_url}`;
        
        // Convertir strings separados por coma a arrays
        const positivas = cardData.palabras_clave_positivas 
            ? cardData.palabras_clave_positivas.split(',').map(p => p.trim()) 
            : [];
        const negativas = cardData.palabras_clave_negativas 
            ? cardData.palabras_clave_negativas.split(',').map(n => n.trim()) 
            : [];
        
        modalCardMeanings.innerHTML = `
            <div class="mb-4">
                <p class="text-stone-300">${cardData.significado_general}</p>
            </div>
            <div class="mb-3">
                <p><strong class="text-green-400">Aspectos Positivos:</strong></p>
                <p class="text-stone-300 mt-1">${positivas.join(', ')}</p>
            </div>
            <div>
                <p><strong class="text-red-400">Aspectos Negativos:</strong></p>
                <p class="text-stone-300 mt-1">${negativas.join(', ')}</p>
            </div>
        `;
        tarotModal.classList.remove('opacity-0', 'pointer-events-none');
        if (tarotModalContent) {
            tarotModalContent.classList.remove('scale-95');
        }
    }

    function closeTarotModal() {
        if (!tarotModal) return;
        if (tarotModalContent) {
            tarotModalContent.classList.add('scale-95');
        }
        tarotModal.classList.add('opacity-0', 'pointer-events-none');
    }

    if (tarotModalCloseBtn) {
        tarotModalCloseBtn.addEventListener('click', closeTarotModal);
    }
    if (tarotModal) {
        tarotModal.addEventListener('click', (e) => {
            if (e.target === tarotModal) closeTarotModal();
        });
    }

    async function populateCardLibrary() {
        if (!cardListContainer || !cardFilter) return;
        cardListContainer.innerHTML = '<div class="col-span-full flex justify-center py-8"><div class="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-500"></div></div>';
        
        const filterValue = cardFilter.value;
        if (!filterValue) return;

        try {
            let filteredCards = [];
            
            if (filterValue === 'all') {
                filteredCards = await TarotAPI.obtenerTodasLasCartas();
            } else if (filterValue === 'mayores') {
                filteredCards = await TarotAPI.obtenerCartasPorTipo('arcano_mayor');
            } else if (filterValue === 'menores') {
                const copas = await TarotAPI.obtenerCartasPorTipo('copas');
                const bastos = await TarotAPI.obtenerCartasPorTipo('bastos');
                const espadas = await TarotAPI.obtenerCartasPorTipo('espadas');
                const oros = await TarotAPI.obtenerCartasPorTipo('oros');
                filteredCards = [...copas, ...bastos, ...espadas, ...oros];
            } else {
                filteredCards = await TarotAPI.obtenerCartasPorTipo(filterValue);
            }

            cardListContainer.innerHTML = '';
            
            filteredCards.forEach(card => {
                const cardEl = document.createElement('div');
                cardEl.className = 'text-center cursor-pointer library-card';
                cardEl.innerHTML = `<img src="images/Rider/${card.imagen_url}" alt="${card.nombre}" class="w-full h-auto rounded-lg border-2 border-purple-800 pointer-events-none"><p class="mt-2 font-semibold text-stone-300 pointer-events-none">${card.nombre}</p>`;
                cardEl.addEventListener('click', () => openTarotModal(card));
                cardListContainer.appendChild(cardEl);
            });
        } catch (error) {
            console.error('Error al cargar cartas:', error);
            cardListContainer.innerHTML = '<div class="col-span-full p-6 bg-rose-900/20 border border-rose-500 rounded-lg"><p class="text-rose-400">Error al cargar las cartas. Por favor intenta de nuevo.</p></div>';
        }
    }

    if (cardFilter) {
        cardFilter.addEventListener('change', populateCardLibrary);
    }
    
    // Inicializar
    loadTarotDeck();
});