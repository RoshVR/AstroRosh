document.addEventListener('DOMContentLoaded', () => {
    // --- LÓGICA DE LA SECCIÓN DE MEDITACIÓN ---
    const meditationSection = document.getElementById('meditacion-section');
    if (!meditationSection) return;

    // --- ELEMENTOS DEL DOM ---
    const setupContainer = document.getElementById('meditation-setup-container');
    const overlay = document.getElementById('meditation-overlay');
    const activeView = document.getElementById('meditation-active-view');
    const finishedView = document.getElementById('meditation-finished-view');
    
    const meditationSteps = setupContainer.querySelectorAll('.meditation-step');
    const startMeditationBtn = document.getElementById('start-meditation');
    const backToWelcomeBtn = document.getElementById('back-to-welcome');
    const nextToBreathingBtn = document.getElementById('next-to-breathing');
    const backToMusicBtn = document.getElementById('back-to-music');
    const nextToDurationBtn = document.getElementById('next-to-duration');
    const backToBreathingBtn = document.getElementById('back-to-breathing');
    const startMeditationSessionBtn = document.getElementById('start-meditation-session');

    const audioOptions = setupContainer.querySelectorAll('.audio-option[data-audio]');
    const breathingOptions = setupContainer.querySelectorAll('.audio-option[data-breathing]');
    const durationOptions = setupContainer.querySelectorAll('.audio-option[data-duration]');

    const playBtn = document.getElementById('play-meditation'); // This is now the "Resume" button
    const pauseBtn = document.getElementById('pause-meditation');
    const stopBtn = document.getElementById('stop-meditation');
    const breathingCircle = overlay.querySelector('.breathing-circle');
    const progressBar = document.getElementById('meditation-progress');
    const timeDisplay = document.getElementById('meditation-time');

    const meditateAgainBtn = document.getElementById('meditate-again-btn');
    const closeMeditationBtn = document.getElementById('close-meditation-btn');

    // --- ELEMENTOS DE AUDIO ---
    const bellSound = document.getElementById('bell-sound');
    const metronomeSound = document.getElementById('metronome-sound');
    const audioMap = {
        nature: document.getElementById('nature-sound'),
        ocean: document.getElementById('ocean-sound'),
        'singing-bowl': document.getElementById('singing-bowl-sound'),
        binaural: document.getElementById('binaural-sound'),
    };

    // --- ESTADO DE LA APLICACIÓN ---
    let selectedAudio, selectedBreathing, selectedDuration;
    let meditationInterval, breathingInterval, metronomeInterval;
    let timeRemaining = 0;
    let totalTime = 0;
    let isPaused = false;
    let currentTransform = '';
    let activeSound = null;

    // --- NAVEGACIÓN Y CONFIGURACIÓN ---
    function showStep(targetStepId) {
        meditationSteps.forEach(step => step.classList.remove('active'));
        const stepToShow = document.getElementById(targetStepId);
        if (stepToShow) stepToShow.classList.add('active');
    }

    startMeditationBtn?.addEventListener('click', () => {
        showStep('meditacion-music');
    });

    backToWelcomeBtn?.addEventListener('click', () => showStep('meditacion-welcome'));
    nextToBreathingBtn?.addEventListener('click', () => document.querySelector('.audio-option[data-audio].active') ? showStep('meditacion-breathing') : alert('Por favor selecciona un ambiente sonoro.'));
    backToMusicBtn?.addEventListener('click', () => showStep('meditacion-music'));
    nextToDurationBtn?.addEventListener('click', () => document.querySelector('.audio-option[data-breathing].active') ? showStep('meditacion-duration') : alert('Por favor selecciona un patrón de respiración.'));
    backToBreathingBtn?.addEventListener('click', () => showStep('meditacion-breathing'));

    audioOptions.forEach(option => option.addEventListener('click', () => {
        audioOptions.forEach(opt => opt.classList.remove('active'));
        option.classList.add('active');
        selectedAudio = option.dataset.audio;
        updateBackground();
    }));

    breathingOptions.forEach(option => option.addEventListener('click', () => {
        breathingOptions.forEach(opt => opt.classList.remove('active'));
        option.classList.add('active');
        selectedBreathing = option.dataset.breathing;
    }));

    durationOptions.forEach(option => option.addEventListener('click', () => {
        durationOptions.forEach(opt => opt.classList.remove('active'));
        option.classList.add('active');
        selectedDuration = parseInt(option.dataset.duration);
        totalTime = selectedDuration * 60;
        timeRemaining = totalTime;
        updateTimeDisplay();
    }));
    
    startMeditationSessionBtn?.addEventListener('click', () => {
        if (!document.querySelector('.audio-option[data-duration].active')) {
            alert('Por favor selecciona una duración.');
            return;
        }
        prepareSession();
        overlay.classList.remove('hidden');
        setupContainer.classList.add('hidden');
        // The screen darkens and the animation begins immediately.
        startMeditation();
    });

    // --- LÓGICA DE SONIDO Y FONDOS ---
    function playBell() {
        bellSound.currentTime = 0;
        bellSound.play().catch(e => console.error("Error playing bell sound:", e));
    }

    function playBackgroundSound() {
        if (activeSound) activeSound.pause();
        activeSound = audioMap[selectedAudio];
        if (activeSound) {
            activeSound.currentTime = 0;
            activeSound.play().catch(e => console.error("Error playing background sound:", e));
        }
    }

    function pauseBackgroundSound() {
        if (activeSound) activeSound.pause();
    }

    function stopBackgroundSound() {
        if (activeSound) {
            activeSound.pause();
            activeSound.currentTime = 0;
        }
        document.body.className = document.body.className.replace(/meditation-.*/g, '');
    }

    function updateBackground() {
        document.body.className = document.body.className.replace(/meditation-.*/g, '');
        if (selectedAudio) {
            document.body.classList.add(`meditation-${selectedAudio}`);
        }
    }

    // --- LÓGICA DE LA SESIÓN DE MEDITACIÓN ---
    function prepareSession() {
        isPaused = false;
        timeRemaining = totalTime;
        updateTimeDisplay();
        activeView.classList.remove('hidden');
        finishedView.classList.add('hidden');
        
        // Set up buttons for a new session
        playBtn.classList.add('hidden'); // Hide Resume button
        pauseBtn.classList.remove('hidden'); // Show Pause button
        playBtn.disabled = true;
        pauseBtn.disabled = true; // Will be enabled in startMeditation
        stopBtn.disabled = true;  // Will be enabled in startMeditation

        breathingCircle.style.transition = 'none';
        breathingCircle.style.transform = 'scale(1)';
    }

    function updateTimeDisplay() {
        const minutes = Math.floor(timeRemaining / 60);
        const seconds = timeRemaining % 60;
        const totalMinutes = Math.floor(totalTime / 60);
        timeDisplay.textContent = `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')} / ${totalMinutes.toString().padStart(2, '0')}:00`;
        progressBar.style.width = `${((totalTime - timeRemaining) / totalTime) * 100}%`;
    }

    function startMeditation() {
        if (!isPaused) { // Starting for the first time
            playBell();
            timeRemaining = totalTime;
            if (selectedBreathing !== 'metronome') {
                playBackgroundSound();
            }
        } else { // Resuming from pause
            isPaused = false;
            if (selectedBreathing !== 'metronome') {
                if(activeSound) activeSound.play();
            }
        }
        
        playBtn.classList.add('hidden');
        playBtn.disabled = true;
        pauseBtn.classList.remove('hidden');
        pauseBtn.disabled = false;
        stopBtn.disabled = false;

        meditationInterval = setInterval(() => {
            timeRemaining--;
            updateTimeDisplay();
            if (timeRemaining <= 0) {
                finishMeditation();
            }
        }, 1000);

        startBreathingGuide();
    }

    function pauseMeditation() {
        isPaused = true;
        clearInterval(meditationInterval);
        clearTimeout(breathingInterval);
        clearTimeout(metronomeInterval); // Stop metronome ticks
        if (selectedBreathing !== 'metronome') {
            pauseBackgroundSound();
        }
        
        currentTransform = window.getComputedStyle(breathingCircle).transform;
        breathingCircle.style.transition = 'none';
        breathingCircle.style.transform = currentTransform;

        playBtn.classList.remove('hidden');
        playBtn.disabled = false;
        pauseBtn.classList.add('hidden');
        pauseBtn.disabled = true;
    }

    function finishMeditation() {
        playBell();
        isPaused = false;
        clearInterval(meditationInterval);
        clearTimeout(breathingInterval);
        clearTimeout(metronomeInterval); // Stop metronome ticks

        if (selectedBreathing === 'metronome') {
            metronomeSound.pause();
            metronomeSound.currentTime = 0;
        } else {
            stopBackgroundSound();
        }
        breathingCircle.style.transition = 'none';
        breathingCircle.style.transform = 'scale(1)';
        activeView.classList.add('hidden');
        finishedView.classList.remove('hidden');
    }

    function startBreathingGuide() {
        // Always show the circle and reset transform if needed
        breathingCircle.style.display = 'block';
        if (isPaused) { // This will be false when called from startMeditation
            breathingCircle.style.transform = currentTransform;
        }

        // Stop any previous animations/sounds
        clearTimeout(breathingInterval);
        clearTimeout(metronomeInterval);

        // Metronome sound logic
        if (selectedBreathing === 'metronome') {
            function playTick() {
                if (isPaused || timeRemaining <= 0) {
                    return; // Stop ticking
                }
                metronomeSound.currentTime = 0;
                metronomeSound.play().catch(e => console.error("Error playing metronome sound:", e));
                metronomeInterval = setTimeout(playTick, 1000); // Every second
            }
            playTick();
        }

        // Breathing animation logic
        let pattern;
        if (selectedBreathing && selectedBreathing !== 'none' && selectedBreathing !== 'metronome') {
            pattern = selectedBreathing.split('-').map(Number);
        } else { // 'none' or 'metronome' uses 4-2-4-2
            pattern = [4, 2, 4, 2];
        }
        
        let phase = 0;
        const totalPatternPhases = pattern.length;

        function updateBreathingPhase() {
            if (isPaused || timeRemaining <= 0) {
                return; // Stop animation
            }

            const duration = pattern[phase % totalPatternPhases];
            const phaseType = phase % totalPatternPhases; 

            // For a 4-phase pattern [inhale, hold, exhale, hold]
            if (totalPatternPhases === 4) {
                 breathingCircle.style.transition = `transform ${duration}s linear`;
                if (phaseType === 0) { // Inhale
                    breathingCircle.style.transform = 'scale(1.5)';
                } else if (phaseType === 2) { // Exhale
                    breathingCircle.style.transform = 'scale(1)';
                }
                // On hold phases (1 and 3), do nothing, just wait.
            } 
            // For a 3-phase pattern [inhale, hold, exhale]
            else if (totalPatternPhases === 3) {
                const isHolding = (phaseType === 1);
                if (!isHolding) {
                    breathingCircle.style.transition = `transform ${duration}s ease-in-out`;
                    const isExhaling = (phaseType === 2);
                    breathingCircle.style.transform = isExhaling ? 'scale(1)' : 'scale(1.5)';
                }
            }
            // For any other pattern length (e.g. 2-phase inhale/exhale)
            else {
                breathingCircle.style.transition = `transform ${duration}s ease-in-out`;
                const isExhaling = (phaseType % 2 !== 0);
                breathingCircle.style.transform = isExhaling ? 'scale(1)' : 'scale(1.5)';
            }
            
            phase++;
            breathingInterval = setTimeout(updateBreathingPhase, duration * 1000);
        }

        updateBreathingPhase();
    }

    // --- EVENT LISTENERS PARA CONTROLES ---
    playBtn?.addEventListener('click', startMeditation); // This now resumes
    pauseBtn?.addEventListener('click', pauseMeditation);
    stopBtn?.addEventListener('click', finishMeditation);

    meditateAgainBtn?.addEventListener('click', () => {
        overlay.classList.add('hidden');
        setupContainer.classList.remove('hidden');
        showStep('meditacion-welcome');
    });

    closeMeditationBtn?.addEventListener('click', () => {
        isPaused = false;
        clearInterval(meditationInterval);
        clearTimeout(breathingInterval);
        stopBackgroundSound();
        overlay.classList.add('hidden');
        setupContainer.classList.remove('hidden');
        showStep('meditacion-welcome');
    });
});

// Función para manejar la visibilidad de la sección de meditación
function showMeditationSection() {
    const meditationSection = document.getElementById('meditacion-section');
    if (meditationSection) {
        meditationSection.classList.remove('hidden');
    }
}