"""
Sistema Integral de Gestión de Clientes, Servicios y Reservas
Software FJ - Curso Programación UNAD
"""

from clases.cliente import Cliente
from clases.servicios_especializados import ReservaSalas, AlquilerEquipos, AsesoriaEspecializada
from clases.reserva import Reserva
from clases.excepciones import SistemaReservasError

def main():
    print("=" * 60)
    print("SISTEMA DE GESTIÓN DE RESERVAS - SOFTWARE FJ")
    print("=" * 60)
    
    print("\n🔹 OPERACIÓN 1: Crear cliente válido")
    try:
        cliente1 = Cliente("Ana López", "ana@mail.com", "1234567")
        print(f"   ✅ Cliente creado: {cliente1}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n🔹 OPERACIÓN 2: Crear cliente válido 2")
    try:
        cliente2 = Cliente("Luis Pérez", "luis@mail.com", "9876543")
        print(f"   ✅ Cliente creado: {cliente2}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n🔹 OPERACIÓN 3: Crear servicio Sala VIP")
    try:
        sala_vip = ReservaSalas("Sala VIP", 50)
        print(f"   ✅ Servicio creado: {sala_vip.describir()}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n🔹 OPERACIÓN 4: Crear servicio Alquiler Laptop")
    try:
        laptop = AlquilerEquipos("Laptop i7", 30)
        print(f"   ✅ Servicio creado: {laptop.describir()}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n🔹 OPERACIÓN 5: Crear servicio Asesoría Python")
    try:
        asesoria = AsesoriaEspecializada("Python Avanzado", 40)
        print(f"   ✅ Servicio creado: {asesoria.describir()}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n🔹 OPERACIÓN 6: Reserva EXITOSA")
    try:
        cliente3 = Cliente("Carlos Ruiz", "carlos@mail.com", "5551234")
        reserva1 = Reserva(cliente3, ReservaSalas("Sala Ejecutiva", 60), 3, impuesto=0.19, descuento=0.1)
        costo = reserva1.procesar()
        print(f"   💰 Costo calculado: ${costo}")
        reserva1.confirmar()
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n🔹 OPERACIÓN 7: [ERROR] Cliente con nombre muy corto")
    try:
        cliente_invalido1 = Cliente("An", "an@mail.com", "1234")
        print(f"   ✅ {cliente_invalido1}")
    except Exception as e:
        print(f"   ❌ Error controlado: {e}")
    
    print("\n🔹 OPERACIÓN 8: [ERROR] Cliente con email inválido")
    try:
        cliente_invalido2 = Cliente("Pedro", "pedro.mail.com", "1234567")
        print(f"   ✅ {cliente_invalido2}")
    except Exception as e:
        print(f"   ❌ Error controlado: {e}")
    
    print("\n🔹 OPERACIÓN 9: [ERROR] Reserva sin equipo")
    try:
        cliente4 = Cliente("Marta López", "marta@mail.com", "1112223")
        reserva2 = Reserva(cliente4, AlquilerEquipos("Proyector", 20), 2)
        costo = reserva2.procesar()
        print(f"   💰 Costo: ${costo}")
    except Exception as e:
        print(f"   ❌ Error controlado: {e}")
    
    print("\n🔹 OPERACIÓN 10: [ERROR] Reserva sin tema")
    try:
        cliente5 = Cliente("Jorge Ramírez", "jorge@mail.com", "9998887")
        reserva3 = Reserva(cliente5, AsesoriaEspecializada("Data Science", 50), 1)
        costo = reserva3.procesar()
        print(f"   💰 Costo: ${costo}")
    except Exception as e:
        print(f"   ❌ Error controlado: {e}")
    
    print("\n" + "=" * 60)
    print("✅ SIMULACIÓN COMPLETADA")
    print("📁 Los errores se registraron en logs/sistema.log")
    print("=" * 60)

if __name__ == "__main__":
    main()