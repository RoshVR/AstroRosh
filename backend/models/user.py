"""
Modelos de Base de Datos para Usuarios (FASE 6)
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date
from sqlalchemy.sql import func
from config.database import Base


class User(Base):
    """
    Tabla de usuarios registrados
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    nombre_completo = Column(String(255))
    fecha_nacimiento = Column(Date)
    is_active = Column(Boolean, default=True)
    is_premium = Column(Boolean, default=False)
    lecturas_tarot_mes = Column(Integer, default=0)
    ultima_lectura_tarot = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<User {self.username}>"
