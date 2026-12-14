// Configuración de la API
const API_CONFIG = {
    BASE_URL: 'http://localhost:8000',
    ENDPOINTS: {
        // Astrología
        NATAL_CHART: '/api/astro/natal-chart',
        NATAL_CHART_V2: '/api/astro/natal-chart-v2',
        CASAS: '/api/astro/casas',
        PLANETAS: '/api/astro/planetas',
        ASPECTOS: '/api/astro/aspectos',
        
        // Tarot
        TAROT_CARDS: '/api/tarot/cards',
        TAROT_DAILY: '/api/tarot/card-of-the-day',
        TAROT_BY_TYPE: '/api/tarot/cards/type',
        TAROT_SEARCH: '/api/tarot/search',
        
        // Chat IA
        CHAT_MESSAGE: '/api/chat/message',
        CHAT_HEALTH: '/api/chat/health'
    }
};

// Funciones de utilidad para hacer peticiones a la API
const API = {
    async get(endpoint, params = {}) {
        try {
            const url = new URL(API_CONFIG.BASE_URL + endpoint);
            Object.keys(params).forEach(key => url.searchParams.append(key, params[key]));
            
            const response = await fetch(url);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error('Error en GET:', error);
            throw error;
        }
    },
    
    async post(endpoint, data = {}) {
        try {
            const response = await fetch(API_CONFIG.BASE_URL + endpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error('Error en POST:', error);
            throw error;
        }
    }
};

// Funciones específicas de la API
const AstroAPI = {
    async calcularCartaNatal(nombre, fechaNacimiento, horaNacimiento, lugarNacimiento) {
        console.log('🔷 AstroAPI.calcularCartaNatal llamado con:', { nombre, fechaNacimiento, horaNacimiento, lugarNacimiento });
        return await API.post(API_CONFIG.ENDPOINTS.NATAL_CHART, {
            nombre,
            fecha: fechaNacimiento,
            hora: horaNacimiento,
            lugar: lugarNacimiento
        });
    },
    
    async calcularCartaNatalV2(nombre, fechaNacimiento, horaNacimiento, lugarNacimiento, config = {}) {
        console.log('🔷 AstroAPI.calcularCartaNatalV2 llamado con:', { nombre, fechaNacimiento, horaNacimiento, lugarNacimiento, config });
        
        // Configuración por defecto
        const defaultConfig = {
            house_system: 'placidus',
            time_mode: 'HL',
            planets_selection: null,  // null = todos
            aspects_selection: null,  // null = todos
            orb_profile: 'default',
            include_interpretations: true
        };
        
        const finalConfig = { ...defaultConfig, ...config };
        
        return await API.post(API_CONFIG.ENDPOINTS.NATAL_CHART_V2, {
            nombre,
            fecha: fechaNacimiento,
            hora: horaNacimiento,
            lugar: lugarNacimiento,
            ...finalConfig
        });
    },
    
    async obtenerCasas() {
        return await API.get(API_CONFIG.ENDPOINTS.CASAS);
    },
    
    async obtenerPlanetas() {
        return await API.get(API_CONFIG.ENDPOINTS.PLANETAS);
    },
    
    async obtenerAspectos() {
        return await API.get(API_CONFIG.ENDPOINTS.ASPECTOS);
    }
};

const TarotAPI = {
    async obtenerTodasLasCartas() {
        const response = await API.get(API_CONFIG.ENDPOINTS.TAROT_CARDS);
        return response.cartas || [];
    },
    
    async obtenerCartaDelDia(tipoCarta = 'todos') {
        return await API.get(API_CONFIG.ENDPOINTS.TAROT_DAILY, {
            tipo_carta: tipoCarta
        });
    },
    
    async buscarCartas(termino) {
        const response = await API.get(API_CONFIG.ENDPOINTS.TAROT_SEARCH, { q: termino });
        return response.resultados || [];
    },
    
    async obtenerCartasPorTipo(tipo) {
        // Mapear tipos frontend a backend
        const tipoMap = {
            'arcano_mayor': 'mayores',
            'copas': 'copas',
            'bastos': 'bastos',
            'espadas': 'espadas',
            'oros': 'oros'
        };
        const backendTipo = tipoMap[tipo] || tipo;
        const response = await API.get(`${API_CONFIG.ENDPOINTS.TAROT_BY_TYPE}/${backendTipo}`);
        return response.cartas || [];
    }
};

const ChatAPI = {
    async enviarMensaje(mensaje) {
        return await API.post(API_CONFIG.ENDPOINTS.CHAT_MESSAGE, {
            message: mensaje
        });
    },
    
    async verificarEstado() {
        return await API.get(API_CONFIG.ENDPOINTS.CHAT_HEALTH);
    }
};

console.log('✅ api-config.js cargado correctamente');
console.log('✅ AstroAPI disponible:', typeof AstroAPI !== 'undefined');
console.log('✅ TarotAPI disponible:', typeof TarotAPI !== 'undefined');
console.log('✅ ChatAPI disponible:', typeof ChatAPI !== 'undefined');
