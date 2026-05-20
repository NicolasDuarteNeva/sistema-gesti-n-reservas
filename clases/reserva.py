from .excepciones import ReservaInvalidaError, ServicioNoDisponibleError
from .logger import logger

class Reserva:
    def __init__(self, cliente, servicio, duracion, **kwargs):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "pendiente"
        self.kwargs = kwargs
        self._validar_reserva()

    def _validar_reserva(self):
        try:
            self.servicio.validar_parametros(duracion=self.duracion, **self.kwargs)
        except Exception as e:
            logger.error(f"Error en validación de reserva: {e}")
            raise ReservaInvalidaError(f"Reserva inválida: {e}")

    def confirmar(self):
        try:
            if self.estado != "pendiente":
                raise ReservaInvalidaError("Solo se puede confirmar una reserva pendiente")
            self.estado = "confirmada"
            logger.info(f"Reserva confirmada para {self.cliente.nombre}")
            print(f"✅ Reserva confirmada para {self.cliente.nombre}")
        except Exception as e:
            logger.error(f"Error al confirmar: {e}")
            raise

    def cancelar(self):
        try:
            if self.estado == "cancelada":
                raise ReservaInvalidaError("La reserva ya está cancelada")
            self.estado = "cancelada"
            logger.info(f"Reserva cancelada para {self.cliente.nombre}")
        except Exception as e:
            logger.error(f"Error al cancelar: {e}")
            raise

    def procesar(self):
        try:
            costo = self.servicio.calcular_costo(self.duracion, **self.kwargs)
            logger.info(f"Reserva procesada - Costo: {costo}")
            return costo
        except Exception as e:
            logger.error(f"Error al procesar costo: {e}")
            raise ServicioNoDisponibleError("No se pudo calcular el costo del servicio")