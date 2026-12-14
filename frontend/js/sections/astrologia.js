document.addEventListener('DOMContentLoaded', () => {
    console.log('🔷 astrologia.js cargado - DOMContentLoaded ejecutado');
    
    // --- LÓGICA DE PESTAÑAS DE ASTROLOGÍA ---
    const astroSection = document.getElementById('astrologia-section');
    if (astroSection) {
        const tabButtons = astroSection.querySelectorAll('.tab-button');
        const tabContents = astroSection.querySelectorAll('.tab-content');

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

                // Ocultar el área de resultados al cambiar de pestaña
                const resultsArea = document.getElementById('results-area');
                if (resultsArea) {
                    resultsArea.classList.add('hidden');
                }
            });
        });
    }

    // --- LÓGICA DE ASTROLOGÍA (INTEGRADA) ---
    const natalForm = document.getElementById('natal-chart-form');
    const sinastriaForm = document.getElementById('sinastria-form');
    const revolucionForm = document.getElementById('revolucion-form');
    const transitosForm = document.getElementById('transitos-form');
    const resultsArea = document.getElementById('results-area');
    
    console.log('📋 Formularios encontrados:', {
        natalForm: !!natalForm,
        sinastriaForm: !!sinastriaForm,
        revolucionForm: !!revolucionForm,
        transitosForm: !!transitosForm,
        resultsArea: !!resultsArea
    });
    
    // Modo de renderizado para intentar igualar el PDF de referencia
    // Cambiar a `false` si se quiere el estilo interactivo estándar
    const PDF_RENDER_MODE = true;
    
    // --- Datos Astrológicos ---
    const astroData = {
        planets: { 'Sol': {glyph: '☉', sign: 'Virgo', pos: 263.81}, 'Luna': {glyph: '☽', sign: 'Piscis', pos: 338.30}, 'Mercurio': {glyph: '☿', sign: 'Libra', pos: 183.27}, 'Venus': {glyph: '♀', sign: 'Escorpio', pos: 217.80}, 'Marte': {glyph: '♂', sign: 'Acuario', pos: 319.36}, 'Júpiter': {glyph: '♃', sign: 'Piscis', pos: 347.05}, 'Saturno': {glyph: '♄', sign: 'Sagitario', pos: 244.38}, 'Urano': {glyph: '♅', sign: 'Sagitario', pos: 258.53}, 'Neptuno': {glyph: '♆', sign: 'Capricornio', pos: 273.04}, 'Plutón': {glyph: '♇', sign: 'Escorpio', pos: 215.63} },
        houses: [341.07, 18.26, 49.75, 76.33, 101.31, 128.31, 161.07, 198.26, 229.75, 256.33, 281.31, 308.31],
        aspects: [ { p1: 'Sol', p2: 'Júpiter', type: 'opposition' }, { p1: 'Sol', p2: 'Urano', type: 'square' }, { p1: 'Luna', p2: 'Plutón', type: 'trine' } ]
    };
    
    // Datos para la segunda persona en sinastría
    const astroData2 = {
        planets: { 'Sol': {glyph: '☉', sign: 'Tauro', pos: 59.32}, 'Luna': {glyph: '☽', sign: 'Cáncer', pos: 108.45}, 'Mercurio': {glyph: '☿', sign: 'Tauro', pos: 42.18}, 'Venus': {glyph: '♀', sign: 'Géminis', pos: 78.92}, 'Marte': {glyph: '♂', sign: 'Leo', pos: 132.76}, 'Júpiter': {glyph: '♃', sign: 'Cáncer', pos: 115.33}, 'Saturno': {glyph: '♄', sign: 'Escorpio', pos: 224.67}, 'Urano': {glyph: '♅', sign: 'Sagitario', pos: 251.44}, 'Neptuno': {glyph: '♆', sign: 'Capricornio', pos: 281.22}, 'Plutón': {glyph: '♇', sign: 'Escorpio', pos: 218.91} },
        houses: [85.42, 112.65, 143.78, 176.32, 211.45, 248.91, 285.42, 322.65, 353.78, 26.32, 61.45, 98.91],
        aspects: [ { p1: 'Sol', p2: 'Saturno', type: 'trine' }, { p1: 'Luna', p2: 'Júpiter', type: 'conjunction' }, { p1: 'Mercurio', p2: 'Venus', type: 'sextile' } ]
    };
    
    // Datos para revolución solar
    const revolucionData = {
        planets: { 'Sol': {glyph: '☉', sign: 'Virgo', pos: 173.22}, 'Luna': {glyph: '☽', sign: 'Acuario', pos: 318.45}, 'Mercurio': {glyph: '☿', sign: 'Leo', pos: 142.18}, 'Venus': {glyph: '♀', sign: 'Libra', pos: 188.92}, 'Marte': {glyph: '♂', sign: 'Escorpio', pos: 212.76}, 'Júpiter': {glyph: '♃', sign: 'Tauro', pos: 55.33}, 'Saturno': {glyph: '♄', sign: 'Piscis', pos: 354.67}, 'Urano': {glyph: '♅', sign: 'Aries', pos: 21.44}, 'Neptuno': {glyph: '♆', sign: 'Piscis', pos: 351.22}, 'Plutón': {glyph: '♇', sign: 'Acuario', pos: 338.91} },
        houses: [173.22, 200.65, 231.78, 264.32, 299.45, 336.91, 13.42, 50.65, 81.78, 114.32, 149.45, 186.91],
        aspects: [ { p1: 'Sol', p2: 'Neptuno', type: 'conjunction' }, { p1: 'Luna', p2: 'Plutón', type: 'conjunction' }, { p1: 'Mercurio', p2: 'Marte', type: 'square' } ]
    };
    
    // Datos para tránsitos
    const transitosData = {
        planets: { 'Sol': {glyph: '☉', sign: 'Géminis', pos: 74.22}, 'Luna': {glyph: '☽', sign: 'Leo', pos: 128.45}, 'Mercurio': {glyph: '☿', sign: 'Tauro', pos: 52.18}, 'Venus': {glyph: '♀', sign: 'Cáncer', pos: 98.92}, 'Marte': {glyph: '♂', sign: 'Leo', pos: 132.76}, 'Júpiter': {glyph: '♃', sign: 'Tauro', pos: 55.33}, 'Saturno': {glyph: '♄', sign: 'Piscis', pos: 354.67}, 'Urano': {glyph: '♅', sign: 'Aries', pos: 21.44}, 'Neptuno': {glyph: '♆', sign: 'Piscis', pos: 351.22}, 'Plutón': {glyph: '♇', sign: 'Acuario', pos: 338.91} },
        houses: [74.22, 101.65, 132.78, 165.32, 200.45, 237.91, 14.42, 51.65, 82.78, 115.32, 150.45, 187.91],
        aspects: [ { p1: 'Sol', p2: 'Saturno', type: 'square' }, { p1: 'Luna', p2: 'Júpiter', type: 'trine' }, { p1: 'Mercurio', p2: 'Venus', type: 'sextile' } ]
    };
    
    const signData = [ { name: 'Aries', glyph: '♈︎' }, { name: 'Tauro', glyph: '♉︎' }, { name: 'Géminis', glyph: '♊︎' }, { name: 'Cáncer', glyph: '♋︎' }, { name: 'Leo', glyph: '♌︎' }, { name: 'Virgo', glyph: '♍︎' }, { name: 'Libra', glyph: '♎︎' }, { name: 'Escorpio', glyph: '♏︎' }, { name: 'Sagitario', glyph: '♐︎' }, { name: 'Capricornio', glyph: '♑︎' }, { name: 'Acuario', glyph: '♒︎' }, { name: 'Piscis', glyph: '♓︎' } ];
    
    // Mapeo de símbolos de planetas
    const planetGlyphs = {
        'Sol': '☉',
        'Luna': '☽',
        'Mercurio': '☿',
        'Venus': '♀',
        'Marte': '♂',
        'Júpiter': '♃',
        'Saturno': '♄',
        'Urano': '♅',
        'Neptuno': '♆',
        'Plutón': '♇',
        'Quirón': '⚷'
    };

    // Traducción de planetas inglés -> español
    const planetNamesES = {
        'Sun': 'Sol', 'Moon': 'Luna', 'Mercury': 'Mercurio', 'Venus': 'Venus',
        'Mars': 'Marte', 'Jupiter': 'Júpiter', 'Saturn': 'Saturno',
        'Uranus': 'Urano', 'Neptune': 'Neptuno', 'Pluto': 'Plutón',
        'Chiron': 'Quirón'
    };

    // Traducción de signos inglés -> español
    const signNamesES = {
        'Aries': 'Aries', 'Taurus': 'Tauro', 'Gemini': 'Géminis', 'Cancer': 'Cáncer',
        'Leo': 'Leo', 'Virgo': 'Virgo', 'Libra': 'Libra', 'Scorpio': 'Escorpio',
        'Sagittarius': 'Sagitario', 'Capricorn': 'Capricornio', 'Aquarius': 'Acuario', 'Pisces': 'Piscis',
        // Abreviaciones que devuelve el backend
        'Ari': 'Aries', 'Tau': 'Tauro', 'Gem': 'Géminis', 'Can': 'Cáncer',
        'Leo': 'Leo', 'Vir': 'Virgo', 'Lib': 'Libra', 'Sco': 'Escorpio',
        'Sag': 'Sagitario', 'Cap': 'Capricornio', 'Aqu': 'Acuario', 'Pis': 'Piscis'
    };

    // Traducción de aspectos inglés -> español
    const aspectNamesES = {
        'conjunction': 'Conjunción', 'opposition': 'Oposición', 'trine': 'Trígono',
        'square': 'Cuadratura', 'sextile': 'Sextil', 'quincunx': 'Quincuncio',
        'semi-sextile': 'Semi-sextil', 'semi-square': 'Semi-cuadratura'
    };

    // Mapeo de signos a grados (por si es necesario convertir)
    const signToDegrees = {
        'Aries': 0, 'Tauro': 30, 'Géminis': 60, 'Cáncer': 90,
        'Leo': 120, 'Virgo': 150, 'Libra': 180, 'Escorpio': 210,
        'Sagitario': 240, 'Capricornio': 270, 'Acuario': 300, 'Piscis': 330
    };

    // Descripciones de signos
    const signDescriptions = {
        'Aries': { sol: 'Personalidad dinámica y enérgica. Eres un pionero natural con gran iniciativa y valentía.', luna: 'Emociones intensas e impulsivas. Reaccionas rápidamente ante las situaciones.', asc: 'Proyectas energía, confianza y determinación. Tu primera impresión es de alguien decidido y activo.' },
        'Tauro': { sol: 'Personalidad estable y perseverante. Valoras la seguridad, el confort y las cosas tangibles.', luna: 'Necesitas estabilidad emocional y seguridad. Eres leal y constante en tus afectos.', asc: 'Proyectas calma, confiabilidad y sensualidad. Das una impresión de persona sólida y práctica.' },
        'Géminis': { sol: 'Personalidad versátil y comunicativa. Tienes una mente ágil y curiosa por aprender.', luna: 'Necesitas variedad y estimulación mental. Tus emociones cambian con rapidez.', asc: 'Proyectas inteligencia, juventud y adaptabilidad. Pareces alguien curioso y sociable.' },
        'Cáncer': { sol: 'Personalidad sensible y protectora. Valoras profundamente la familia y el hogar.', luna: 'Muy sensible emocionalmente. Necesitas nutrición emocional y un espacio seguro.', asc: 'Proyectas calidez, sensibilidad y cuidado. Das una impresión maternal/paternal.' },
        'Leo': { sol: 'Personalidad creativa y generosa. Buscas brillar y ser reconocido por tus talentos.', luna: 'Necesitas expresar tus emociones de forma dramática. Requieres reconocimiento afectivo.', asc: 'Proyectas confianza, carisma y dignidad. Tu presencia es notable y magnética.' },
        'Virgo': { sol: 'Personalidad analítica y perfeccionista. Buscas mejorar y servir con dedicación.', luna: 'Necesitas orden y utilidad para sentirte tranquilo. Tiendes a analizar tus emociones.', asc: 'Proyectas eficiencia, modestia y atención al detalle. Pareces ordenado y práctico.' },
        'Libra': { sol: 'Personalidad diplomática y armoniosa. Buscas equilibrio y belleza en todo.', luna: 'Necesitas armonía y compañía. Tus emociones se equilibran en las relaciones.', asc: 'Proyectas encanto, elegancia y diplomacia. Das una impresión agradable y equilibrada.' },
        'Escorpio': { sol: 'Personalidad intensa y transformadora. Buscas profundidad y verdades ocultas.', luna: 'Emociones profundas e intensas. Necesitas intimidad emocional verdadera.', asc: 'Proyectas misterio, poder e intensidad. Tu mirada es penetrante y magnética.' },
        'Sagitario': { sol: 'Personalidad optimista y filosófica. Buscas expandir horizontes y conocimiento.', luna: 'Necesitas libertad emocional y aventura. Eres optimista por naturaleza.', asc: 'Proyectas entusiasmo, sabiduría y apertura. Pareces alguien aventurero y jovial.' },
        'Capricornio': { sol: 'Personalidad ambiciosa y disciplinada. Buscas logros duraderos y respeto.', luna: 'Necesitas estructura emocional. Tiendes a ser reservado con tus sentimientos.', asc: 'Proyectas seriedad, madurez y autoridad. Das una impresión profesional y responsable.' },
        'Acuario': { sol: 'Personalidad innovadora e independiente. Buscas originalidad y cambio social.', luna: 'Necesitas independencia emocional. Tus sentimientos son únicos y poco convencionales.', asc: 'Proyectas originalidad, amistad y distanciamiento. Pareces diferente y vanguardista.' },
        'Piscis': { sol: 'Personalidad compasiva e intuitiva. Buscas conexión espiritual y trascendencia.', luna: 'Muy sensible e intuitivo. Absorbes las emociones del entorno como una esponja.', asc: 'Proyectas sensibilidad, empatía y misticismo. Das una impresión etérea y soñadora.' }
    };

    // Función para convertir carta natal del backend al formato del visualizador
    function convertNatalChartData(backendData) {
        const chartData = {
            planets: {},
            houses: [],
            aspects: []
        };

        // Convertir planetas (viene como array del backend)
        if (backendData.planets && Array.isArray(backendData.planets)) {
            backendData.planets.forEach(planetInfo => {
                const planetNameRaw = planetInfo.name || planetInfo.planeta;
                // IMPORTANTE: Traducir al español para usar como clave
                const planetName = translatePlanet(planetNameRaw);
                const signRaw = planetInfo.sign || planetInfo.signo;
                const sign = translateSign(signRaw);
                // Preferir posición absoluta si el backend la proporciona
                const degree = planetInfo.degree || planetInfo.grado || 0;
                const absolutePosition = planetInfo.abs_pos !== undefined && planetInfo.abs_pos !== null
                    ? planetInfo.abs_pos
                    : (signToDegrees[sign] || 0) + degree;
                
                chartData.planets[planetName] = {
                    glyph: planetGlyphs[planetName] || '•',
                    sign: sign,
                    degree: degree,
                    pos: absolutePosition,  // CRÍTICO: posición para dibujar
                    house: planetInfo.house || planetInfo.casa || 1,
                    retrograde: planetInfo.retrograde || planetInfo.retrogrado || false
                };
            });
        }

        // Convertir casas
        if (backendData.houses && Array.isArray(backendData.houses)) {
            chartData.houses = backendData.houses.map(house => ({
                number: house.number || house.numero,
                sign: house.sign || house.signo,
                degree: house.degree || house.grado || 0,
                abs_pos: house.abs_pos || 0
            }));
        }

        // Convertir aspectos
        if (backendData.aspects && Array.isArray(backendData.aspects)) {
            chartData.aspects = backendData.aspects.map(aspect => {
                const p1Raw = aspect.planet1 || aspect.planeta1;
                const p2Raw = aspect.planet2 || aspect.planeta2;
                const p1 = translatePlanet(p1Raw);
                const p2 = translatePlanet(p2Raw);
                
                return {
                    p1: p1,
                    p2: p2,
                    type: aspect.aspect_type || aspect.tipo,
                    angle: aspect.angle || aspect.angulo || 0,
                    orb: aspect.orb || aspect.orbe || 0
                };
            });
        }
        
        return chartData;
    }
    
    function drawNatalChart(chartData, containerId) {
        const svg = document.getElementById(containerId || 'natal-chart-svg');
        if (!svg) return;
        const width = 600;
        const center = width / 2;
        
        // Encontrar el Ascendente (Casa 1) para rotar el gráfico correctamente
        const ascendantHouse = chartData.houses ? chartData.houses.find(h => h.number === 1) : null;
        const ascendantPos = ascendantHouse ? ascendantHouse.abs_pos : 0;

        const normalizeAngle = (angle) => ((angle % 360) + 360) % 360;
        const toSvgAngle = (absPos) => normalizeAngle(180 - normalizeAngle(absPos - ascendantPos));
        
        // Radios de los círculos concéntricos (de fuera hacia dentro)
        let outerRadius, signOuterRadius, signSymbolRadius, signInnerRadius, houseNumberRadius, houseLineRadius, aspectRadius;
        if (PDF_RENDER_MODE) {
            // Valores afinados para intentar coincidir con el PDF impreso
            outerRadius = center - 20;
            signOuterRadius = center - 26;
            signSymbolRadius = center - 46;
            signInnerRadius = center - 76;
            houseNumberRadius = center - 120;
            houseLineRadius = center - 160;
            aspectRadius = center - 200;
        } else {
            outerRadius = center - 25;        // Borde exterior absoluto
            signOuterRadius = center - 30;    // Borde exterior de signos
            signSymbolRadius = center - 50;   // Símbolos de signos
            signInnerRadius = center - 70;    // Borde interno de signos (donde van planetas)
            houseNumberRadius = center - 110; // Números de casas
            houseLineRadius = center - 150;   // Donde terminan líneas de casas
            aspectRadius = center - 180;      // Centro para aspectos
        }
        
        // Colores tradicionales de los signos
        const signColors = [
            '#FF4040', // Aries - Rojo
            '#40A040', // Tauro - Verde
            '#FFD040', // Géminis - Amarillo
            '#C0C0C0', // Cáncer - Plateado
            '#FF8C00', // Leo - Naranja dorado
            '#8B4513', // Virgo - Café
            '#FF69B4', // Libra - Rosa
            '#8B0000', // Escorpio - Rojo oscuro
            '#9370DB', // Sagitario - Púrpura
            '#2F4F4F', // Capricornio - Gris oscuro
            '#00BFFF', // Acuario - Azul cielo
            '#7FFFD4', // Piscis - Aguamarina
        ];
        
        // Ajustar atributos del SVG
        svg.setAttribute('width', width);
        svg.setAttribute('height', width);
        svg.setAttribute('viewBox', `0 0 ${width} ${width}`);
        
        svg.innerHTML = ''; // Limpiar SVG
        
        // Fondo del círculo oscuro
        svg.innerHTML += `<circle cx="${center}" cy="${center}" r="${outerRadius}" fill="#1e1b4b" stroke="none"/>`;
        
        // Círculos principales
        const centerCircleRadius = PDF_RENDER_MODE ? houseNumberRadius - 28 : houseNumberRadius - 24;
        const houseMarkerRadius = houseLineRadius;
        const planetGlyphRadius = houseNumberRadius - 14;

        svg.innerHTML += `<circle cx="${center}" cy="${center}" r="${centerCircleRadius}" fill="#0f172a" fill-opacity="0.65" stroke="#8b5cf6" stroke-width="1.5"/>`;
        svg.innerHTML += `<circle cx="${center}" cy="${center}" r="${signOuterRadius}" fill="none" stroke="#8b5cf6" stroke-width="2"/>`;
        svg.innerHTML += `<circle cx="${center}" cy="${center}" r="${signInnerRadius}" fill="none" stroke="#8b5cf6" stroke-width="2"/>`;
        svg.innerHTML += `<circle cx="${center}" cy="${center}" r="${houseMarkerRadius}" fill="none" stroke="#6366f1" stroke-opacity="0.3" stroke-width="1"/>`;
        
        // Tamaños de fuente adaptativos
        const signFontSize = PDF_RENDER_MODE ? 26 : 22;
        const planetFontSize = PDF_RENDER_MODE ? 24 : 20;
        const houseAngleFontSize = PDF_RENDER_MODE ? 12 : 10;

        // ===== RUEDA DE SIGNOS DEL ZODÍACO =====
        for (let i = 0; i < 12; i++) {
            const signStartAngle = toSvgAngle(i * 30);
            const signEndAngle = toSvgAngle((i + 1) * 30);
            
            // Sector de fondo con color del signo
            const largeArcFlag = 0;
            const x1 = center + signOuterRadius * Math.cos(signStartAngle * Math.PI / 180);
            const y1 = center + signOuterRadius * Math.sin(signStartAngle * Math.PI / 180);
            const x2 = center + signOuterRadius * Math.cos(signEndAngle * Math.PI / 180);
            const y2 = center + signOuterRadius * Math.sin(signEndAngle * Math.PI / 180);
            const x3 = center + signInnerRadius * Math.cos(signEndAngle * Math.PI / 180);
            const y3 = center + signInnerRadius * Math.sin(signEndAngle * Math.PI / 180);
            const x4 = center + signInnerRadius * Math.cos(signStartAngle * Math.PI / 180);
            const y4 = center + signInnerRadius * Math.sin(signStartAngle * Math.PI / 180);
            
            const pathData = `M ${x1} ${y1} A ${signOuterRadius} ${signOuterRadius} 0 ${largeArcFlag} 1 ${x2} ${y2} L ${x3} ${y3} A ${signInnerRadius} ${signInnerRadius} 0 ${largeArcFlag} 0 ${x4} ${y4} Z`;
            svg.innerHTML += `<path d="${pathData}" fill="${signColors[i]}" fill-opacity="0.2" stroke="none"/>`;
            
            // Línea divisoria principal del signo (cada 30°)
            const divX1 = center + signInnerRadius * Math.cos(signStartAngle * Math.PI / 180);
            const divY1 = center + signInnerRadius * Math.sin(signStartAngle * Math.PI / 180);
            const divX2 = center + signOuterRadius * Math.cos(signStartAngle * Math.PI / 180);
            const divY2 = center + signOuterRadius * Math.sin(signStartAngle * Math.PI / 180);
            svg.innerHTML += `<line x1="${divX1}" y1="${divY1}" x2="${divX2}" y2="${divY2}" stroke="#a8a29e" stroke-width="1.5" stroke-opacity="0.6"/>`;
            
            // Divisiones de grados dentro del signo (cada 2°)
            for (let deg = 2; deg < 30; deg += 2) {
                const degAngle = toSvgAngle((i * 30) + deg);
                const degX1 = center + signInnerRadius * Math.cos(degAngle * Math.PI / 180);
                const degY1 = center + signInnerRadius * Math.sin(degAngle * Math.PI / 180);
                
                // Líneas más largas cada 10° y más cortas cada 2°
                const isMajorDiv = (deg % 10 === 0);
                const degLength = isMajorDiv ? 8 : 4;
                const degWidth = isMajorDiv ? 0.8 : 0.4;
                const degColor = isMajorDiv ? "#a8a29e" : "#78716c";
                
                const degRadius = signInnerRadius + degLength;
                const degX2 = center + degRadius * Math.cos(degAngle * Math.PI / 180);
                const degY2 = center + degRadius * Math.sin(degAngle * Math.PI / 180);
                svg.innerHTML += `<line x1="${degX1}" y1="${degY1}" x2="${degX2}" y2="${degY2}" stroke="${degColor}" stroke-width="${degWidth}"/>`;
            }
            
            // Símbolo del signo en el centro del sector
            const signCenterAngle = signStartAngle + 15;
            const signX = center + signSymbolRadius * Math.cos(signCenterAngle * Math.PI / 180);
            const signY = center + signSymbolRadius * Math.sin(signCenterAngle * Math.PI / 180);
            svg.innerHTML += `<text x="${signX}" y="${signY}" text-anchor="middle" alignment-baseline="middle" font-size="${signFontSize}" fill="${signColors[i]}" font-weight="bold">${signData[i].glyph}</text>`;
        }
        
        // ===== CASAS ASTROLÓGICAS =====
        if (chartData.houses && chartData.houses.length === 12) {
            for (let i = 0; i < 12; i++) {
                const house = chartData.houses[i];
                const houseAngle = toSvgAngle(house.abs_pos);
                
                // Línea de cúspide de casa (desde el centro hasta el círculo interno de signos)
                const x1 = center;
                const y1 = center;
                // Línea de cúspide extiende hasta el anillo exterior de signos
                const x2 = center + signOuterRadius * Math.cos(houseAngle * Math.PI / 180);
                const y2 = center + signOuterRadius * Math.sin(houseAngle * Math.PI / 180);
                
                // Casas 1, 4, 7, 10 (ángulos: ASC, IC, DESC, MC) con línea más gruesa
                const isAngle = (i === 0 || i === 3 || i === 6 || i === 9);
                const strokeWidth = isAngle ? "2.5" : "1";
                const strokeColor = isAngle ? "#fbbf24" : "#78716c"; // Dorado para ángulos
                
                svg.innerHTML += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${strokeColor}" stroke-width="${strokeWidth}" stroke-opacity="0.8"/>`;
                
                // Número de casa en el círculo dedicado
                const nextHouse = chartData.houses[(i + 1) % 12];
                let nextHouseAngle = toSvgAngle(nextHouse.abs_pos);
                
                // Ajustar si cruza 360°
                if (nextHouseAngle < houseAngle) {
                    nextHouseAngle += 360;
                }
                
                const middleAngle = (houseAngle + nextHouseAngle) / 2;
                // Número de casa entre el círculo central y el anillo intermedio
                const numX = center + houseNumberRadius * Math.cos(middleAngle * Math.PI / 180);
                const numY = center + houseNumberRadius * Math.sin(middleAngle * Math.PI / 180);
                
                // Número de casa con estilo
                const fontSize = isAngle ? (PDF_RENDER_MODE ? "20" : "18") : (PDF_RENDER_MODE ? "18" : "16");
                const fontWeight = isAngle ? "bold" : "normal";
                const numColor = isAngle ? "#fbbf24" : "#94a3b8";
                
                svg.innerHTML += `<text x="${numX}" y="${numY}" text-anchor="middle" alignment-baseline="middle" font-size="${fontSize}" fill="${numColor}" font-weight="${fontWeight}">${i + 1}</text>`;
                
                // Etiquetas para los ángulos principales
                if (isAngle) {
                    const labels = ['ASC', 'IC', 'DESC', 'MC'];
                    const labelAngle = houseAngle;
                    const labelRadius = signInnerRadius + (PDF_RENDER_MODE ? 16 : 12);
                    const labelX = center + labelRadius * Math.cos(labelAngle * Math.PI / 180);
                    const labelY = center + labelRadius * Math.sin(labelAngle * Math.PI / 180);
                    svg.innerHTML += `<text x="${labelX}" y="${labelY}" text-anchor="middle" alignment-baseline="middle" font-size="${houseAngleFontSize}" fill="#fbbf24" font-weight="bold">${labels[i/3]}</text>`;
                }
            }
        }

        // ===== PLANETAS EN EL BORDE DEL ZODÍACO =====
        if (chartData.planets) {
            console.log('📍 Dibujando planetas:', chartData.planets);
            
            // Colores tradicionales de planetas
            const planetColors = {
                'Sol': '#FF6B00',      // Naranja dorado
                'Luna': '#C0C0C0',     // Plateado
                'Mercurio': '#FFD700', // Dorado
                'Venus': '#FF69B4',    // Rosa
                'Marte': '#DC2626',    // Rojo
                'Júpiter': '#9370DB',  // Púrpura
                'Saturno': '#4B5320',  // Verde oliva
                'Urano': '#00BFFF',    // Azul cielo
                'Neptuno': '#1E90FF',  // Azul
                'Plutón': '#8B0000',   // Rojo oscuro
                'Quirón': '#8B4513'    // Café
            };
            
            const planetArray = Object.entries(chartData.planets).map(([name, data]) => ({
                name,
                ...data
            }));
            
            // Ordenar por posición para detectar colisiones
            planetArray.sort((a, b) => a.pos - b.pos);
            
            const usedPositions = [];
            const minSeparation = 15; // Mínimo 15 grados de separación visual
            
            planetArray.forEach((p, idx) => {
                let angle = toSvgAngle(p.pos);
                let displayAngle = angle;
                let adjustmentLevel = 0; // 0 = en el borde, 1 = más adentro, -1 = más afuera
                
                // Anti-colisión mejorado: ajustar posición radial si hay colisión angular
                for (let used of usedPositions) {
                    const angleDiff = Math.abs(displayAngle - used.angle);
                    const normalizedDiff = Math.min(angleDiff, 360 - angleDiff);
                    
                    if (normalizedDiff < minSeparation) {
                        // Si están muy cerca angularmente, mover uno hacia adentro
                        adjustmentLevel = (idx % 3) - 1; // -1, 0, 1
                        displayAngle = used.angle + (idx % 2 === 0 ? minSeparation : -minSeparation);
                    }
                }
                usedPositions.push({ angle: displayAngle, level: adjustmentLevel });
                
                // Posición del planeta en el anillo interno donde conviven números y símbolos
                const planetRadiusAdjusted = planetGlyphRadius + (adjustmentLevel * 8);
                const x = center + planetRadiusAdjusted * Math.cos(displayAngle * Math.PI / 180);
                const y = center + planetRadiusAdjusted * Math.sin(displayAngle * Math.PI / 180);
                
                const planetColor = planetColors[p.name] || '#fbbf24';
            
                // Dibujar una marca en el anillo intermedio que indica la posición exacta del planeta (referencia de casa)
                const markerRadius = houseMarkerRadius;
                const markerAngle = toSvgAngle(p.pos);
                const markerX = center + markerRadius * Math.cos(markerAngle * Math.PI / 180);
                const markerY = center + markerRadius * Math.sin(markerAngle * Math.PI / 180);
                svg.innerHTML += `<circle cx="${markerX}" cy="${markerY}" r="3" fill="#f8fafc" stroke="#000000" stroke-width="0.4" fill-opacity="0.95"/>`;

                console.log(`Dibujando ${p.name} en (${x.toFixed(1)}, ${y.toFixed(1)}), marker: (${markerX.toFixed(1)}, ${markerY.toFixed(1)}), glyph: ${p.glyph}`);

                // Símbolo del planeta: usar color claro para mejor visibilidad sobre fondo oscuro
                svg.innerHTML += `<text x="${x}" y="${y}" text-anchor="middle" alignment-baseline="middle" font-size="${planetFontSize}" fill="#F8FAFC" font-weight="700" stroke="#0f172a" stroke-width="0.15">${p.glyph}</text>`;
                
                // Línea indicadora si el planeta fue ajustado radialmente
                if (adjustmentLevel !== 0) {
                    const realAngle = toSvgAngle(p.pos);
                    const realX = center + signInnerRadius * Math.cos(realAngle * Math.PI / 180);
                    const realY = center + signInnerRadius * Math.sin(realAngle * Math.PI / 180);
                    svg.innerHTML += `<line x1="${x}" y1="${y}" x2="${realX}" y2="${realY}" stroke="${planetColor}" stroke-width="0.5" stroke-dasharray="2,1" stroke-opacity="0.5"/>`;
                }
            });
        }
        
        // Aspectos
        if (chartData.aspects && chartData.planets) {
            chartData.aspects.forEach(a => {
                // Validar que ambos planetas existan en el diccionario
                if (!chartData.planets[a.p1] || !chartData.planets[a.p2]) {
                    return;
                }
                
                const p1Data = chartData.planets[a.p1];
                const p2Data = chartData.planets[a.p2];
                
                // Dibujar aspectos entre las marcas de posición de los planetas (anillo intermedio)
                const p1Angle = toSvgAngle(p1Data.pos);
                const p2Angle = toSvgAngle(p2Data.pos);
                const markerRadius = houseMarkerRadius;
                const x1 = center + markerRadius * Math.cos(p1Angle * Math.PI / 180);
                const y1 = center + markerRadius * Math.sin(p1Angle * Math.PI / 180);
                const x2 = center + markerRadius * Math.cos(p2Angle * Math.PI / 180);
                const y2 = center + markerRadius * Math.sin(p2Angle * Math.PI / 180);
                
                // Colores según tipo de aspecto (estándar astrológico)
                let color, opacity;
                switch(a.type) {
                    case 'conjunction':
                    case 'Conjunción':
                        color = '#059669';  // Verde (neutral)
                        opacity = 0.6;
                        break;
                    case 'opposition':
                    case 'Oposición':
                        color = '#dc2626';  // Rojo (tenso)
                        opacity = 0.7;
                        break;
                    case 'trine':
                    case 'Trígono':
                        color = '#2563eb';  // Azul (armónico)
                        opacity = 0.6;
                        break;
                    case 'square':
                    case 'Cuadratura':
                        color = '#dc2626';  // Rojo (tenso)
                        opacity = 0.7;
                        break;
                    case 'sextile':
                    case 'Sextil':
                        color = '#2563eb';  // Azul (armónico)
                        opacity = 0.5;
                        break;
                    default:
                        color = '#64748b';  // Gris (otros)
                        opacity = 0.3;
                }
                
                const aspectStroke = PDF_RENDER_MODE ? 1.2 : 1;
                svg.innerHTML += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${color}" stroke-width="${aspectStroke}" stroke-opacity="${opacity}"/>`;
            });
        }
    }

    // Función para traducir nombre de planeta
    function translatePlanet(planetName) {
        return planetNamesES[planetName] || planetName;
    }

    // Función para traducir nombre de signo
    function translateSign(signName) {
        return signNamesES[signName] || signName;
    }

    // Función para traducir nombre de aspecto
    function translateAspect(aspectName) {
        return aspectNamesES[aspectName] || aspectName;
    }

    // Función para mostrar resultados de carta natal (ACTUALIZADA)
    async function showNatalResults(name, backendData) {
        const resultsArea = document.getElementById('results-area');
        resultsArea.classList.remove('hidden');
        
        // Convertir datos del backend al formato del visualizador
        const chartData = convertNatalChartData(backendData);
        
        // Traducir signos principales
        const sunSignES = translateSign(backendData.sun_sign);
        const moonSignES = translateSign(backendData.moon_sign);
        const risingSignES = translateSign(backendData.rising_sign);

        // Obtener descripciones de signos
        const sunDesc = signDescriptions[sunSignES]?.sol || '';
        const moonDesc = signDescriptions[moonSignES]?.luna || '';
        const ascDesc = signDescriptions[risingSignES]?.asc || '';
        
        // Preparar posiciones de planetas (traducidas al español)
        const positions = (backendData.planets || []).map(planetData => {
            const degInt = Math.floor(planetData.degree || 0);
            const degMin = Math.floor(((planetData.degree || 0) % 1) * 60);
            return {
                planet: translatePlanet(planetData.name || planetData.planet),
                sign: translateSign(planetData.sign),
                house: planetData.house || 1,
                degree: `${degInt}°${degMin}'`
            };
        });
        
        // Preparar aspectos (traducidos al español)
        const aspects = (backendData.aspects || []).map(a => ({
            planet1: translatePlanet(a.planet1),
            planet2: translatePlanet(a.planet2),
            aspect: translateAspect(a.aspect_type || a.type)
        }));

        // Obtener datos de nacimiento
        const birthDate = backendData.birth_data?.date || 'N/A';
        const birthTime = backendData.birth_data?.time || 'N/A';
        const birthPlace = backendData.birth_data?.location || 'N/A';
        
        resultsArea.innerHTML = `
            <h3 class="text-2xl font-bold mb-6 text-center text-purple-300">Carta Natal de ${backendData.name || name}</h3>
            <div class="grid lg:grid-cols-2 gap-8 items-start">
                <div class="space-y-6 order-2 lg:order-1">
                    <div>
                        <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Datos Generales</h4>
                        <div class="grid md:grid-cols-2 gap-4 text-stone-300">
                            <div class="space-y-2">
                                <p><strong>Tu Signo Solar:</strong> ${sunSignES}</p>
                                <p><strong>Tu Signo Lunar:</strong> ${moonSignES}</p>
                                <p><strong>Tu Signo Ascendente:</strong> ${risingSignES}</p>
                            </div>
                            <div class="space-y-2">
                                <p><strong>Fecha de Nacimiento:</strong> ${birthDate}</p>
                                <p><strong>Hora:</strong> ${birthTime}</p>
                                <p><strong>Lugar:</strong> ${birthPlace}</p>
                            </div>
                        </div>
                    </div>
                    <div>
                        <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Posiciones Planetarias</h4>
                        <div class="max-h-64 overflow-y-auto pr-4">
                            <ul class="space-y-2 text-stone-300">
                                ${positions.map(p => `
                                    <li class="text-sm"><strong>${p.planet}</strong> en ${p.sign} - Casa ${p.house} (${p.degree})</li>
                                `).join('')}
                            </ul>
                        </div>
                    </div>
                    ${aspects.length > 0 ? `
                    <div>
                        <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Aspectos Principales</h4>
                        <div class="max-h-48 overflow-y-auto pr-4">
                            <ul class="space-y-2 text-stone-300">
                                ${aspects.slice(0, 10).map(a => `
                                    <li class="text-sm flex justify-between">
                                        <span class="w-20 text-left">${a.planet1}</span>
                                        <span class="flex-1 text-center text-purple-300">${a.aspect}</span>
                                        <span class="w-20 text-right">${a.planet2}</span>
                                    </li>
                                `).join('')}
                            </ul>
                        </div>
                    </div>
                    ` : ''}
                </div>
                <div class="flex justify-center items-center order-1 lg:order-2">
                    <svg id="natal-chart-svg" width="600" height="600" class="mt-8" style="max-width: 100%;"></svg>
                </div>
            </div>
            <div class="mt-8 p-6 bg-stone-800/50 rounded-lg">
                <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Significado General</h4>
                <div class="space-y-4 text-stone-300">
                    <div>
                        <p class="text-purple-200 font-semibold mb-2">☉ Sol en ${sunSignES}:</p>
                        <p class="text-sm">${sunDesc}</p>
                    </div>
                    <div>
                        <p class="text-purple-200 font-semibold mb-2">☽ Luna en ${moonSignES}:</p>
                        <p class="text-sm">${moonDesc}</p>
                    </div>
                    <div>
                        <p class="text-purple-200 font-semibold mb-2">↑ Ascendente en ${risingSignES}:</p>
                        <p class="text-sm">${ascDesc}</p>
                    </div>
                </div>
            </div>`;
        
        drawNatalChart(chartData);
    }

    // Función para mostrar resultados de sinastría
    function showSinastriaResults(name1, name2, chartData1, chartData2, interpretation) {
        resultsArea.classList.remove('hidden');
        
        const positions1 = Object.entries(chartData1.planets).map(([planet, data]) => ({
            planet,
            sign: data.sign
        }));
        
        const positions2 = Object.entries(chartData2.planets).map(([planet, data]) => ({
            planet,
            sign: data.sign
        }));
        
        resultsArea.innerHTML = `
            <h3 class="text-2xl font-bold mb-6 text-center text-purple-300">Análisis de Sinastría: ${name1} y ${name2}</h3>
            <div class="grid lg:grid-cols-2 gap-8 items-center mb-8">
                <div class="flex justify-center"><svg id="natal-chart-svg-1" width="350" height="350"></svg></div>
                <div class="flex justify-center"><svg id="natal-chart-svg-2" width="350" height="350"></svg></div>
            </div>
            <div class="grid md:grid-cols-2 gap-8 mb-8">
                <div><h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Posiciones de ${name1}</h4><ul class="space-y-2 text-stone-300 columns-2">${positions1.map(p => `<li><strong>${p.planet}</strong> en ${p.sign}</li>`).join('')}</ul></div>
                <div><h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Posiciones de ${name2}</h4><ul class="space-y-2 text-stone-300 columns-2">${positions2.map(p => `<li><strong>${p.planet}</strong> en ${p.sign}</li>`).join('')}</ul></div>
            </div>
            <div class="p-6 bg-stone-800/50 rounded-lg">
                <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Interpretación de la Relación</h4>
                <p class="text-stone-300">${interpretation}</p>
            </div>`;
        drawNatalChart(chartData1, 'natal-chart-svg-1');
        drawNatalChart(chartData2, 'natal-chart-svg-2');
    }

    // Función para mostrar resultados de revolución solar
    function showRevolucionResults(name, year, chartData, interpretation) {
        resultsArea.classList.remove('hidden');
        
        const positions = Object.entries(chartData.planets).map(([planet, data]) => ({
            planet,
            sign: data.sign
        }));
        
        resultsArea.innerHTML = `
            <h3 class="text-2xl font-bold mb-6 text-center text-purple-300">Revolución Solar de ${name} - ${year}</h3>
            <div class="grid lg:grid-cols-2 gap-8 items-center">
                <div class="flex justify-center"><svg id="natal-chart-svg" width="400" height="400"></svg></div>
                <div class="grid md:grid-cols-1 gap-8">
                    <div><h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Posiciones</h4><ul class="space-y-2 text-stone-300 columns-2">${positions.map(p => `<li><strong>${p.planet}</strong> en ${p.sign}</li>`).join('')}</ul></div>
                    <div><h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Aspectos</h4><ul class="space-y-2 text-stone-300 columns-1">${chartData.aspects.map(a => `<li>${a.p1} ${a.type} ${a.p2}</li>`).join('')}</ul></div>
                </div>
            </div>
            <div class="mt-8 p-6 bg-stone-800/50 rounded-lg">
                <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Predicciones para el Año</h4>
                <p class="text-stone-300">${interpretation}</p>
            </div>`;
        drawNatalChart(chartData);
    }

    // Función para mostrar resultados de tránsitos
    function showTransitosResults(name, date, natalData, transitosData, interpretation) {
        resultsArea.classList.remove('hidden');
        
        const natalPositions = Object.entries(natalData.planets).map(([planet, data]) => ({
            planet,
            sign: data.sign
        }));
        
        const transitosPositions = Object.entries(transitosData.planets).map(([planet, data]) => ({
            planet,
            sign: data.sign
        }));
        
        resultsArea.innerHTML = `
            <h3 class="text-2xl font-bold mb-6 text-center text-purple-300">Tránsitos para ${name} - ${date}</h3>
            <div class="grid lg:grid-cols-2 gap-8 items-center mb-8">
                <div class="flex justify-center"><svg id="natal-chart-svg" width="350" height="350"></svg></div>
                <div class="flex justify-center"><svg id="transitos-chart-svg" width="350" height="350"></svg></div>
            </div>
            <div class="grid md:grid-cols-2 gap-8 mb-8">
                <div><h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Carta Natal</h4><ul class="space-y-2 text-stone-300 columns-2">${natalPositions.map(p => `<li><strong>${p.planet}</strong> en ${p.sign}</li>`).join('')}</ul></div>
                <div><h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Posiciones Actuales</h4><ul class="space-y-2 text-stone-300 columns-2">${transitosPositions.map(p => `<li><strong>${p.planet}</strong> en ${p.sign}</li>`).join('')}</ul></div>
            </div>
            <div class="p-6 bg-stone-800/50 rounded-lg">
                <h4 class="text-xl font-bold mb-4 text-white border-b border-purple-400 pb-2">Influencias Planetarias Actuales</h4>
                <p class="text-stone-300">${interpretation}</p>
            </div>`;
        drawNatalChart(natalData, 'natal-chart-svg');
        drawNatalChart(transitosData, 'transitos-chart-svg');
    }

    // Event listener para formulario de carta natal (ACTUALIZADO CON BACKEND)
    if (natalForm) {
        console.log('✅ Formulario de carta natal encontrado y listener agregado');
        natalForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            console.log('🚀 Formulario de carta natal enviado');
            
            const nombre = e.target.querySelector('input[type="text"]').value;
            const fechaNacimiento = e.target.querySelector('input[type="date"]').value;
            const horaNacimiento = e.target.querySelector('input[type="time"]').value;
            const lugarNacimiento = e.target.querySelectorAll('input[type="text"]')[1].value;
            
            console.log('📝 Datos del formulario:', { nombre, fechaNacimiento, horaNacimiento, lugarNacimiento });
            
            // Mostrar indicador de carga
            const resultsArea = document.getElementById('results-area');
            resultsArea.classList.remove('hidden');
            resultsArea.innerHTML = `
                <div class="flex flex-col items-center justify-center py-12">
                    <div class="animate-spin rounded-full h-16 w-16 border-b-2 border-purple-500 mb-4"></div>
                    <p class="text-stone-300">Calculando tu carta natal...</p>
                </div>
            `;
            
            try {
                console.log('📡 Llamando al backend...');
                // Llamar al backend
                const data = await AstroAPI.calcularCartaNatal(nombre, fechaNacimiento, horaNacimiento, lugarNacimiento);
                console.log('✅ Datos recibidos del backend:', data);
                
                // Mostrar resultados
                console.log('🎨 Mostrando resultados...');
                await showNatalResults(nombre, data);
                console.log('✅ Resultados mostrados');
                
            } catch (error) {
                console.error('❌ Error al calcular carta natal:', error);
                console.error('❌ Stack trace:', error.stack);
                resultsArea.innerHTML = `
                    <div class="p-6 bg-rose-900/20 border border-rose-500 rounded-lg">
                        <h4 class="text-xl font-bold text-rose-400 mb-2">Error al Calcular Carta Natal</h4>
                        <p class="text-stone-300">No se pudo calcular la carta natal. Por favor verifica los datos ingresados e intenta de nuevo.</p>
                        <p class="text-sm text-stone-400 mt-2">Error: ${error.message}</p>
                        <p class="text-xs text-stone-500 mt-1">Stack: ${error.stack}</p>
                    </div>
                `;
            }
        });
    } else {
        console.error('❌ No se encontró el formulario de carta natal (#natal-chart-form)');
    }

    if (sinastriaForm) {
        sinastriaForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const interpretation = "Esta relación muestra una fuerte compatibilidad emocional e intelectual. La armonía entre Venus de Ana y Mercurio de Rosh crea una comunicación fluida y afectuosa. La conjunción Luna-Júpiter en la carta de Ana complementa la energía de Rosh, creando una relación equilibrada con potencial de crecimiento mutuo.";
            showSinastriaResults("Rosh", "Ana", astroData, astroData2, interpretation);
        });
    }

    if (revolucionForm) {
        revolucionForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const year = e.target.querySelector('select').value;
            const interpretation = "Este año traerá importantes transformaciones en tu vida profesional y espiritual. La conjunción Sol-Neptuno en tu revolución solar indica un período de mayor intuición y conexión espiritual. La conjunción Luna-Plutón sugiere profundas transformaciones emocionales que te llevarán a un mayor autoconocimiento.";
            showRevolucionResults("Rosh", year, revolucionData, interpretation);
        });
    }

    if (transitosForm) {
        transitosForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const date = e.target.querySelector('input[type="date"]').value;
            const interpretation = "Actualmente, los tránsitos planetarios están influyendo significativamente en tu vida. La cuadratura Sol-Saturno indica desafíos en tu expresión personal que requieren disciplina y paciencia. El trígono Luna-Júpiter trae oportunidades de crecimiento emocional y expansión en tu vida familiar.";
            showTransitosResults("Rosh", date, astroData, transitosData, interpretation);
        });
    }

    // --- LÓGICA DE LA BIBLIOTECA ASTROLÓGICA (ACTUALIZADA CON BACKEND) ---
    const astroLibraryCards = document.querySelectorAll('#astro-library-cards .astro-library-card');
    const modal = document.getElementById('info-modal');
    const modalContent = document.getElementById('modal-content');
    const modalCloseBtn = modal ? modal.querySelector('#modal-close-btn') : null;
    const modalBody = document.getElementById('modal-body');

    async function openAstroModal(category) {
        let data = [];
        let title = '';
        
        try {
            if (modalBody) {
                modalBody.innerHTML = '<div class="flex justify-center py-8"><div class="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-500"></div></div>';
            }
            
            if (modal) {
                modal.classList.remove('opacity-0', 'pointer-events-none');
            }
            if (modalContent) {
                modalContent.classList.remove('scale-95');
            }
            
            switch(category) {
                case 'planetas':
                    data = await AstroAPI.obtenerPlanetas();
                    title = 'Planetas';
                    break;
                case 'casas':
                    data = await AstroAPI.obtenerCasas();
                    title = 'Casas Astrológicas';
                    break;
                case 'aspectos':
                    data = await AstroAPI.obtenerAspectos();
                    title = 'Aspectos';
                    break;
                case 'signos':
                    // Por ahora usamos data dummy para signos
                    data = [
                        { nombre: 'Aries', simbolo: '♈', elemento: 'Fuego', modalidad: 'Cardinal', significado: 'Pionero, iniciador, líder natural con energía y valentía.' },
                        { nombre: 'Tauro', simbolo: '♉', elemento: 'Tierra', modalidad: 'Fijo', significado: 'Estable, sensual, persistente con gran apreciación por la belleza.' },
                        { nombre: 'Géminis', simbolo: '♊', elemento: 'Aire', modalidad: 'Mutable', significado: 'Comunicativo, versátil, curioso con mente ágil.' },
                        { nombre: 'Cáncer', simbolo: '♋', elemento: 'Agua', modalidad: 'Cardinal', significado: 'Emocional, protector, intuitivo con fuerte conexión familiar.' },
                        { nombre: 'Leo', simbolo: '♌', elemento: 'Fuego', modalidad: 'Fijo', significado: 'Creativo, generoso, dramático con gran presencia.' },
                        { nombre: 'Virgo', simbolo: '♍', elemento: 'Tierra', modalidad: 'Mutable', significado: 'Analítico, servicial, perfeccionista con atención al detalle.' },
                        { nombre: 'Libra', simbolo: '♎', elemento: 'Aire', modalidad: 'Cardinal', significado: 'Armonioso, diplomático, justo con apreciación por la belleza.' },
                        { nombre: 'Escorpio', simbolo: '♏', elemento: 'Agua', modalidad: 'Fijo', significado: 'Intenso, transformador, investigador con profundidad emocional.' },
                        { nombre: 'Sagitario', simbolo: '♐', elemento: 'Fuego', modalidad: 'Mutable', significado: 'Filosófico, aventurero, optimista con amor por la verdad.' },
                        { nombre: 'Capricornio', simbolo: '♑', elemento: 'Tierra', modalidad: 'Cardinal', significado: 'Ambicioso, disciplinado, responsable con enfoque en logros.' },
                        { nombre: 'Acuario', simbolo: '♒', elemento: 'Aire', modalidad: 'Fijo', significado: 'Innovador, humanitario, independiente con visión futurista.' },
                        { nombre: 'Piscis', simbolo: '♓', elemento: 'Agua', modalidad: 'Mutable', significado: 'Compasivo, místico, artístico con gran sensibilidad.' }
                    ];
                    title = 'Signos Zodiacales';
                    break;
            }
            
            // Construir tabla HTML
            let tableHTML = `<h3 class="text-3xl font-bold text-center text-purple-300 mb-6">${title}</h3><div class="overflow-x-auto">`;
            
            if (category === 'planetas') {
                tableHTML += `<table class="w-full text-left"><thead><tr class="border-b border-purple-400"><th class="p-2">Símbolo</th><th class="p-2">Planeta</th><th class="p-2">Significado</th><th class="p-2">Rige</th></tr></thead><tbody>`;
                data.forEach(item => {
                    tableHTML += `<tr class="border-b border-stone-700">
                        <td class="p-2 align-top text-center text-2xl">${item.simbolo || '•'}</td>
                        <td class="p-2 align-top font-semibold">${item.nombre}</td>
                        <td class="p-2 align-top">${item.significado}</td>
                        <td class="p-2 align-top text-sm text-purple-300">${item.rige_signo}</td>
                    </tr>`;
                });
            } else if (category === 'casas') {
                tableHTML += `<table class="w-full text-left"><thead><tr class="border-b border-purple-400"><th class="p-2">Casa</th><th class="p-2">Nombre</th><th class="p-2">Significado</th><th class="p-2">Áreas de Vida</th></tr></thead><tbody>`;
                data.forEach(item => {
                    tableHTML += `<tr class="border-b border-stone-700">
                        <td class="p-2 align-top font-bold text-purple-400 text-center">${item.numero}</td>
                        <td class="p-2 align-top font-semibold">${item.nombre}</td>
                        <td class="p-2 align-top">${item.significado}</td>
                        <td class="p-2 align-top text-sm">${(item.areas_vida || []).join(', ')}</td>
                    </tr>`;
                });
            } else if (category === 'aspectos') {
                tableHTML += `<table class="w-full text-left"><thead><tr class="border-b border-purple-400"><th class="p-2">Símbolo</th><th class="p-2">Aspecto</th><th class="p-2">Ángulo</th><th class="p-2">Naturaleza</th><th class="p-2">Significado</th></tr></thead><tbody>`;
                data.forEach(item => {
                    const naturaleColor = item.naturaleza === 'Armónico' ? 'text-blue-400' : item.naturaleza === 'Desafiante' ? 'text-rose-400' : 'text-stone-400';
                    tableHTML += `<tr class="border-b border-stone-700">
                        <td class="p-2 align-top text-center text-2xl">${item.simbolo || '•'}</td>
                        <td class="p-2 align-top font-semibold">${item.tipo.charAt(0).toUpperCase() + item.tipo.slice(1)}</td>
                        <td class="p-2 align-top text-purple-300">${item.angulo}°</td>
                        <td class="p-2 align-top ${naturaleColor}">${item.naturaleza}</td>
                        <td class="p-2 align-top">${item.significado}</td>
                    </tr>`;
                });
            } else if (category === 'signos') {
                tableHTML += `<table class="w-full text-left"><thead><tr class="border-b border-purple-400"><th class="p-2">Símbolo</th><th class="p-2">Signo</th><th class="p-2">Elemento</th><th class="p-2">Modalidad</th><th class="p-2">Característica</th></tr></thead><tbody>`;
                data.forEach(item => {
                    tableHTML += `<tr class="border-b border-stone-700">
                        <td class="p-2 align-top text-center text-2xl">${item.simbolo}</td>
                        <td class="p-2 align-top font-semibold">${item.nombre}</td>
                        <td class="p-2 align-top text-purple-300">${item.elemento}</td>
                        <td class="p-2 align-top text-blue-300">${item.modalidad}</td>
                        <td class="p-2 align-top">${item.significado}</td>
                    </tr>`;
                });
            }
            
            tableHTML += `</tbody></table></div>`;
            
            if (modalBody) {
                modalBody.innerHTML = tableHTML;
            }
            
        } catch (error) {
            console.error('Error al cargar datos:', error);
            if (modalBody) {
                modalBody.innerHTML = `
                    <div class="p-6 bg-rose-900/20 border border-rose-500 rounded-lg">
                        <h4 class="text-xl font-bold text-rose-400 mb-2">Error al Cargar Datos</h4>
                        <p class="text-stone-300">No se pudieron cargar los datos de ${category}. Por favor intenta de nuevo.</p>
                    </div>
                `;
            }
        }
    }

    function closeModal() {
        modalContent.classList.add('scale-95');
        modal.classList.add('opacity-0', 'pointer-events-none');
    }

    if (modalCloseBtn) {
        modalCloseBtn.addEventListener('click', closeModal);
    }
    if (modal) {
        modal.addEventListener('click', (e) => { if (e.target === modal) closeModal(); });
    }
    
    if (astroLibraryCards) {
        astroLibraryCards.forEach(card => {
            card.addEventListener('click', () => {
                const category = card.dataset.category;
                openAstroModal(category);
            });
        });
    }

    // Determinar el signo zodiacal actual
    function getCurrentZodiacSign() {
        const today = new Date();
        const month = today.getMonth() + 1; // Enero es 0
        const day = today.getDate();
        
        if ((month === 3 && day >= 21) || (month === 4 && day <= 19)) return 'Aries';
        if ((month === 4 && day >= 20) || (month === 5 && day <= 20)) return 'Tauro';
        if ((month === 5 && day >= 21) || (month === 6 && day <= 20)) return 'Géminis';
        if ((month === 6 && day >= 21) || (month === 7 && day <= 22)) return 'Cáncer';
        if ((month === 7 && day >= 23) || (month === 8 && day <= 22)) return 'Leo';
        if ((month === 8 && day >= 23) || (month === 9 && day <= 22)) return 'Virgo';
        if ((month === 9 && day >= 23) || (month === 10 && day <= 22)) return 'Libra';
        if ((month === 10 && day >= 23) || (month === 11 && day <= 21)) return 'Escorpio';
        if ((month === 11 && day >= 22) || (month === 12 && day <= 21)) return 'Sagitario';
        if ((month === 12 && day >= 22) || (month === 1 && day <= 19)) return 'Capricornio';
        if ((month === 1 && day >= 20) || (month === 2 && day <= 18)) return 'Acuario';
        return 'Piscis'; // Resto del año
    }
    
    // Actualizar el signo zodiacal en el banner
    const currentSignEl = document.getElementById('current-sign');
    if (currentSignEl) {
        currentSignEl.textContent = getCurrentZodiacSign();
    }
});