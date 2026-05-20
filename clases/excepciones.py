# Excepciones personalizadas del sistema
class SistemaReservasError(Exception):
    """Excepción base del sistema"""
    pass

class ClienteInvalidoError(SistemaReservasError):
    """Error cuando los datos del cliente no son válidos"""
    pass

class ServicioNoDisponibleError(SistemaReservasError):
    """Error cuando un servicio no está disponible"""
    pass

class ReservaInvalidaError(SistemaReservasError):
    """Error cuando una reserva no es válida"""
    pass

class ParametroInvalidoError(SistemaReservasError):
    """Error cuando un parámetro es incorrecto"""
    pass