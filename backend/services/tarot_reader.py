"""
Servicio para lecturas de tarot
Maneja la lógica de negocio para las lecturas de cartas
"""
import random
from typing import List, Optional
from sqlalchemy.orm import Session
from models.tarot import TarotCard


class TarotReader:
    """
    Servicio para realizar lecturas de tarot
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_cards(self) -> List[TarotCard]:
        """
        Obtiene todas las 78 cartas del tarot
        """
        return self.db.query(TarotCard).order_by(TarotCard.id).all()
    
    def get_card_by_id(self, card_id: str) -> Optional[TarotCard]:
        """
        Obtiene una carta específica por su card_id
        """
        return self.db.query(TarotCard).filter(TarotCard.card_id == card_id).first()
    
    def get_cards_by_type(self, tipo: str) -> List[TarotCard]:
        """
        Obtiene todas las cartas de un tipo específico
        
        Args:
            tipo: 'mayores', 'copas', 'bastos', 'espadas', 'oros'
        """
        return self.db.query(TarotCard).filter(TarotCard.tipo == tipo).all()
    
    def get_random_card(self) -> TarotCard:
        """
        Obtiene una carta aleatoria del tarot
        """
        all_cards = self.get_all_cards()
        return random.choice(all_cards)
    
    def get_daily_reading(self) -> dict:
        """
        Realiza una lectura diaria de una sola carta
        
        Returns:
            Dict con la carta y su interpretación para el día
        """
        card = self.get_random_card()
        
        return {
            "tipo_lectura": "diaria",
            "cartas": [card.to_dict()],
            "interpretacion": {
                "energia_dia": card.energia_dia,
                "mejor_actitud": card.mejor_actitud,
                "significado": card.significado_general,
                "palabras_clave_positivas": card.palabras_clave_positivas,
                "palabras_clave_negativas": card.palabras_clave_negativas
            }
        }
    
    def get_three_card_reading(self, pregunta: Optional[str] = None) -> dict:
        """
        Realiza una lectura de 3 cartas
        Posiciones: Pasado, Presente, Futuro
        
        Args:
            pregunta: Pregunta opcional del consultante
        
        Returns:
            Dict con 3 cartas y sus posiciones
        """
        all_cards = self.get_all_cards()
        
        # Seleccionar 3 cartas aleatorias sin repetición
        selected_cards = random.sample(all_cards, 3)
        
        posiciones = ["Pasado", "Presente", "Futuro"]
        
        cartas_con_posicion = []
        for i, card in enumerate(selected_cards):
            carta_info = card.to_dict()
            carta_info["posicion"] = posiciones[i]
            cartas_con_posicion.append(carta_info)
        
        return {
            "tipo_lectura": "tres_cartas",
            "pregunta": pregunta,
            "cartas": cartas_con_posicion,
            "interpretacion": {
                "pasado": {
                    "carta": selected_cards[0].nombre,
                    "significado": selected_cards[0].significado_general,
                    "posicion": "Pasado - Lo que te ha traído hasta aquí"
                },
                "presente": {
                    "carta": selected_cards[1].nombre,
                    "significado": selected_cards[1].significado_general,
                    "posicion": "Presente - Tu situación actual"
                },
                "futuro": {
                    "carta": selected_cards[2].nombre,
                    "significado": selected_cards[2].significado_general,
                    "posicion": "Futuro - Hacia dónde te diriges"
                }
            }
        }
    
    def get_celtic_cross_reading(self, pregunta: Optional[str] = None) -> dict:
        """
        Realiza una lectura de Cruz Celta (10 cartas)
        
        Posiciones:
        1. Situación actual
        2. Obstáculo/Desafío
        3. Raíz del asunto
        4. Pasado reciente
        5. Corona/Mejor resultado posible
        6. Futuro cercano
        7. Tu posición/Actitud
        8. Influencias externas
        9. Esperanzas y miedos
        10. Resultado final
        
        Args:
            pregunta: Pregunta del consultante
        
        Returns:
            Dict con 10 cartas y sus posiciones
        """
        all_cards = self.get_all_cards()
        
        # Seleccionar 10 cartas aleatorias sin repetición
        selected_cards = random.sample(all_cards, 10)
        
        posiciones = [
            "Situación Actual",
            "Obstáculo/Desafío",
            "Raíz del Asunto",
            "Pasado Reciente",
            "Corona/Mejor Resultado",
            "Futuro Cercano",
            "Tu Posición/Actitud",
            "Influencias Externas",
            "Esperanzas y Miedos",
            "Resultado Final"
        ]
        
        cartas_con_posicion = []
        interpretaciones = {}
        
        for i, card in enumerate(selected_cards):
            carta_info = card.to_dict()
            carta_info["posicion"] = posiciones[i]
            carta_info["numero_posicion"] = i + 1
            cartas_con_posicion.append(carta_info)
            
            interpretaciones[f"posicion_{i+1}"] = {
                "nombre_posicion": posiciones[i],
                "carta": card.nombre,
                "significado": card.significado_general
            }
        
        return {
            "tipo_lectura": "cruz_celta",
            "pregunta": pregunta,
            "cartas": cartas_con_posicion,
            "interpretacion": interpretaciones
        }
    
    def get_card_of_the_day(self, tipo: str = "mayores") -> TarotCard:
        """
        Obtiene una carta del día de un tipo específico
        
        Args:
            tipo: Tipo de cartas ('mayores', 'copas', 'bastos', 'espadas', 'oros', 'todos')
        
        Returns:
            Una carta aleatoria del tipo especificado
        """
        if tipo == "todos":
            cards = self.get_all_cards()
        else:
            cards = self.get_cards_by_type(tipo)
        
        if not cards:
            raise ValueError(f"No se encontraron cartas del tipo '{tipo}'")
        
        return random.choice(cards)
    
    def search_cards(self, query: str) -> List[TarotCard]:
        """
        Busca cartas por nombre
        
        Args:
            query: Término de búsqueda
        
        Returns:
            Lista de cartas que coinciden con la búsqueda
        """
        return self.db.query(TarotCard).filter(
            TarotCard.nombre.ilike(f"%{query}%")
        ).all()
