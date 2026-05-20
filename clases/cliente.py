import re
from .excepciones import ClienteInvalidoError
from .logger import logger

class Cliente:
    def __init__(self, nombre, email, telefono):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self._validar_datos()

    def _validar_datos(self):
        if not self.nombre or len(self.nombre.strip()) < 3:
            logger.error(f"Nombre inválido: {self.nombre}")
            raise ClienteInvalidoError("El nombre debe tener al menos 3 caracteres")

        if not re.match(r"[^@]+@[^@]+\.[^@]+", self.email):
            logger.error(f"Email inválido: {self.email}")
            raise ClienteInvalidoError("Email inválido")

        if not self.telefono.isdigit() or len(self.telefono) < 7:
            logger.error(f"Teléfono inválido: {self.telefono}")
            raise ClienteInvalidoError("El teléfono debe contener solo dígitos y al menos 7")

    def __str__(self):
        return f"{self.nombre} ({self.email})"