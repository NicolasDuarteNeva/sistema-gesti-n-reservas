import logging
import os

# Crear carpeta logs si no existe
if not os.path.exists('logs'):
    os.makedirs('logs')

def configurar_logger():
    logging.basicConfig(
        filename='logs/sistema.log',
        level=logging.ERROR,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filemode='a'
    )
    return logging.getLogger("SistemaReservas")

logger = configurar_logger()