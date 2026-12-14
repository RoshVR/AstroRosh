"""
Modelos de datos para Astrología
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Numeric
from sqlalchemy.sql import func
from config.database import Base

class Planet(Base):
    """Modelo para los planetas astrológicos"""
    __tablename__ = "astro_planets"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True, nullable=False, index=True)
    glifo = Column(String(10))  # ☉, ☽, ☿, ♀, ♂, ♃, ♄, ♅, ♆, ♇
    significado_general = Column(Text)
    palabras_clave = Column(Text)
    elemento = Column(String(20))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Planet(nombre='{self.nombre}')>"
    
    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "glifo": self.glifo,
            "significado_general": self.significado_general,
            "palabras_clave": self.palabras_clave,
            "elemento": self.elemento
        }


class Sign(Base):
    """Modelo para los signos zodiacales"""
    __tablename__ = "astro_signs"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True, nullable=False, index=True)
    glifo = Column(String(10))  # ♈, ♉, ♊, etc.
    elemento = Column(String(20))  # Fuego, Tierra, Aire, Agua
    modalidad = Column(String(20))  # Cardinal, Fijo, Mutable
    planeta_regente = Column(String(50))
    significado_general = Column(Text)
    palabras_clave = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Sign(nombre='{self.nombre}', elemento='{self.elemento}')>"
    
    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "glifo": self.glifo,
            "elemento": self.elemento,
            "modalidad": self.modalidad,
            "planeta_regente": self.planeta_regente,
            "significado_general": self.significado_general,
            "palabras_clave": self.palabras_clave
        }


class House(Base):
    """Modelo para las casas astrológicas"""
    __tablename__ = "astro_houses"
    
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(Integer, unique=True, nullable=False, index=True)  # 1-12
    nombre = Column(String(100))
    significado_general = Column(Text)
    area_vida = Column(Text)  # Identidad, Finanzas, Comunicación, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<House(numero={self.numero}, area='{self.area_vida}')>"
    
    def to_dict(self):
        return {
            "id": self.id,
            "numero": self.numero,
            "nombre": self.nombre,
            "significado_general": self.significado_general,
            "area_vida": self.area_vida
        }


class Aspect(Base):
    """Modelo para los aspectos astrológicos"""
    __tablename__ = "astro_aspects"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True, nullable=False, index=True)
    grados = Column(Numeric(5, 2))  # 0, 60, 90, 120, 180
    orbe_maximo = Column(Numeric(4, 2))  # Tolerancia en grados
    tipo = Column(String(20))  # 'armonico', 'tensional'
    significado_general = Column(Text)
    palabras_clave = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Aspect(nombre='{self.nombre}', grados={self.grados})>"
    
    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "grados": float(self.grados) if self.grados else None,
            "orbe_maximo": float(self.orbe_maximo) if self.orbe_maximo else None,
            "tipo": self.tipo,
            "significado_general": self.significado_general,
            "palabras_clave": self.palabras_clave
        }


class Interpretation(Base):
    """Modelo para las interpretaciones astrológicas estándar"""
    __tablename__ = "astro_interpretations"
    
    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String(50), nullable=False, index=True)  # 'planeta_en_signo', 'planeta_en_casa'
    planeta = Column(String(50), index=True)
    signo = Column(String(50), index=True)
    casa = Column(Integer)
    interpretacion = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        if self.tipo == "planeta_en_signo":
            return f"<Interpretation({self.planeta} en {self.signo})>"
        elif self.tipo == "planeta_en_casa":
            return f"<Interpretation({self.planeta} en Casa {self.casa})>"
        return f"<Interpretation(tipo='{self.tipo}')>"
    
    def to_dict(self):
        return {
            "id": self.id,
            "tipo": self.tipo,
            "planeta": self.planeta,
            "signo": self.signo,
            "casa": self.casa,
            "interpretacion": self.interpretacion
        }
