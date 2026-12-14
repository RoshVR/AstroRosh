"""
Modelo de datos para las cartas del Tarot
"""
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from config.database import Base

class TarotCard(Base):
    """
    Modelo para las cartas del Tarot Rider-Waite
    Corresponde a la tabla tarot_cards
    """
    __tablename__ = "tarot_cards"
    
    # Campos principales
    id = Column(Integer, primary_key=True, index=True)
    card_id = Column(String(10), unique=True, nullable=False, index=True)  # ID del CSV: "0", "I", "1O", etc.
    nombre = Column(String(100), nullable=False)
    
    # Significados y palabras clave
    significado_general = Column(Text)
    palabras_clave_positivas = Column(Text)
    palabras_clave_negativas = Column(Text)
    energia_dia = Column(Text)
    mejor_actitud = Column(Text)
    
    # Clasificación
    tipo = Column(String(20))  # 'mayores', 'copas', 'bastos', 'espadas', 'oros'
    
    # Imagen
    imagen_url = Column(String(255))  # Nombre del archivo en /images/Rider/
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<TarotCard(card_id='{self.card_id}', nombre='{self.nombre}')>"
    
    def to_dict(self):
        """Convierte el modelo a diccionario para JSON"""
        return {
            "id": self.id,
            "card_id": self.card_id,
            "nombre": self.nombre,
            "significado_general": self.significado_general,
            "palabras_clave_positivas": self.palabras_clave_positivas,
            "palabras_clave_negativas": self.palabras_clave_negativas,
            "energia_dia": self.energia_dia,
            "mejor_actitud": self.mejor_actitud,
            "tipo": self.tipo,
            "imagen_url": self.imagen_url,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
