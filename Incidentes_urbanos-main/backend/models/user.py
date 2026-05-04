from pydantic import BaseModel, EmailStr
from typing import Optional, Literal
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str  # Debe ser hasheada antes de guardar
    nombre: Optional[str] = None
    rol: Literal["ciudadano", "operador", "supervisor", "administrador"] = "ciudadano"
    entidad: Optional[str] = None  # Para operadores/supervisores

class UserResponse(BaseModel):
    username: str
    email: EmailStr
    nombre: Optional[str] = None
    rol: str
    entidad: Optional[str] = None
    fecha_creacion: Optional[datetime] = None

class UserLogin(BaseModel):
    username: str
    password: str
