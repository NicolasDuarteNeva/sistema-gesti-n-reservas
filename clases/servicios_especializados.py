from .servicio import Servicio
from .excepciones import ParametroInvalidoError
from .logger import logger

class ReservaSalas(Servicio):
    def calcular_costo(self, duracion, **kwargs):
        impuesto = kwargs.get('impuesto', 0.19)
        descuento = kwargs.get('descuento', 0)
        costo_base = duracion * self.precio_base
        costo_con_impuesto = costo_base * (1 + impuesto)
        costo_final = costo_con_impuesto * (1 - descuento)
        return round(costo_final, 2)

    def describir(self):
        return f"Reserva de salas - {self.nombre} - ${self.precio_base}/hora"

    def validar_parametros(self, **kwargs):
        duracion = kwargs.get('duracion')
        if not duracion or duracion <= 0:
            logger.error(f"Duración inválida: {duracion}")
            raise ParametroInvalidoError("La duración debe ser mayor a 0")

class AlquilerEquipos(Servicio):
    def calcular_costo(self, duracion, **kwargs):
        return duracion * self.precio_base

    def describir(self):
        return f"Alquiler de equipos - {self.nombre} - ${self.precio_base}/día"

    def validar_parametros(self, **kwargs):
        if kwargs.get('equipo') is None:
            raise ParametroInvalidoError("Debe especificar el equipo a alquilar")

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, duracion, **kwargs):
        nivel = kwargs.get('nivel', 'basico')
        factor = 1.5 if nivel == 'avanzado' else 1
        return duracion * self.precio_base * factor

    def describir(self):
        return f"Asesoría especializada - {self.nombre} - ${self.precio_base}/hora"

    def validar_parametros(self, **kwargs):
        if kwargs.get('tema') is None:
            raise ParametroInvalidoError("Debe especificar el tema de asesoría")