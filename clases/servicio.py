from abc import ABC, abstractmethod

class Servicio(ABC):
    """Clase abstracta que representa un servicio genérico"""
    
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, duracion, **kwargs):
        pass

    @abstractmethod
    def describir(self):
        pass

    @abstractmethod
    def validar_parametros(self, **kwargs):
        pass