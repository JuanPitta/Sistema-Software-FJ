"""
Sistema Integral de Gestión de Clientes, Servicios y Reservas - Software FJ
Autor: [Tu Nombre/Estudiante]
Descripción: Implementación rigurosa de POO (Abstracción, Herencia, Polimorfismo, 
Encapsulamiento) y manejo avanzado de excepciones (try/except/else/finally, chaining).
"""

import logging
from abc import ABC, abstractmethod
from datetime import datetime

# ==========================================
# CONFIGURACIÓN DEL ARCHIVO DE LOGS
# ==========================================
# Se configura el logger para que registre todos los eventos y errores en un archivo sin usar bases de datos.
logging.basicConfig(
    filename='registro_operaciones.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

# ==========================================
# 1. EXCEPCIONES PERSONALIZADAS
# ==========================================
# Clases que heredan de Exception para manejar errores específicos de nuestra lógica de negocio.

class SoftwareFJError(Exception):
    """Excepción base para todos los errores del sistema Software FJ."""
    pass

class DatoInvalidoError(SoftwareFJError):
    """Lanzada cuando un dato no cumple con las validaciones estrictas."""
    pass

class ServicioNoDisponibleError(SoftwareFJError):
    """Lanzada cuando se intenta usar un servicio inactivo o inválido."""
    pass

class ReservaInvalidaError(SoftwareFJError):
    """Lanzada cuando una reserva no puede ser procesada."""
    pass

# ==========================================
# 2. CLASE ABSTRACTA BASE (ABSTRACCIÓN)
# ==========================================

class EntidadGenerica(ABC):
    """Clase abstracta que representa entidades generales del sistema."""
    
    def __init__(self, identificador):
        self._id = identificador # Atributo protegido
        self._fecha_creacion = datetime.now()
        
    @abstractmethod
    def mostrar_detalles(self):
        """Método abstracto que obligatoriamente deben implementar las clases hijas."""
        pass

# ==========================================
# 3. CLASE CLIENTE (ENCAPSULAMIENTO)
# ==========================================

class Cliente(EntidadGenerica):
    """Representa a un cliente con validaciones estrictas y datos encapsulados."""
    
    def __init__(self, identificador, nombre, correo):
        super().__init__(identificador)
        # Atributos privados (Encapsulamiento estricto)
        self.__nombre = None
        self.__correo = None
        
        # Usamos los setters para aplicar las validaciones al instanciar
        self.set_nombre(nombre)
        self.set_correo(correo)
        logging.info(f"Cliente creado exitosamente: {self.__nombre}")

    # Setters con validaciones estrictas
    def set_nombre(self, nombre):
        if not nombre or not isinstance(nombre, str) or len(nombre.strip()) < 3:
            raise DatoInvalidoError("El nombre del cliente debe tener al menos 3 caracteres y ser texto.")
        self.__nombre = nombre

    def set_correo(self, correo):
        if "@" not in correo or "." not in correo:
            raise DatoInvalidoError(f"El correo '{correo}' no tiene un formato válido.")
        self.__correo = correo
        
    # Getters
    def get_nombre(self):
        return self.__nombre
    
    def mostrar_detalles(self):
        return f"Cliente [ID: {self._id}] - Nombre: {self.__nombre} - Correo: {self.__correo}"

# ==========================================
# 4. CLASE ABSTRACTA SERVICIO Y CLASES DERIVADAS (HERENCIA Y POLIMORFISMO)
# ==========================================

class Servicio(EntidadGenerica):
    """Clase abstracta que define el contrato para cualquier servicio de la empresa."""
    
    def __init__(self, identificador, nombre_servicio, tarifa_base):
        super().__init__(identificador)
        self.nombre_servicio = nombre_servicio
        self.tarifa_base = tarifa_base
        self.activo = True

    @abstractmethod
    def validar_parametros(self):
        """Valida que los parámetros específicos del servicio sean lógicos."""
        pass

    @abstractmethod
    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        """
        Calcula el costo. 
        SIMULACIÓN DE SOBRECARGA: El uso de parámetros opcionales por defecto (aplicar_impuesto, descuento)
        permite llamar a este método de múltiples formas (con 1, 2 o 3 parámetros).
        """
        pass

# --- Clases Derivadas de Servicio ---

class ReservaSala(Servicio):
    def __init__(self, identificador, nombre_servicio, tarifa_base, capacidad_personas):
        super().__init__(identificador, nombre_servicio, tarifa_base)
        self.capacidad_personas = capacidad_personas
        self.validar_parametros()

    def validar_parametros(self):
        if self.capacidad_personas <= 0:
            # Aquí generamos un error que será encadenado más adelante
            raise ValueError("La capacidad física de la sala no puede ser negativa o cero.")

    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        # Polimorfismo: Las salas cobran un extra por desgaste según la capacidad
        costo = (self.tarifa_base * duracion) + (self.capacidad_personas * 2)
        if descuento > 0: costo -= costo * descuento
        if aplicar_impuesto: costo *= 1.19 # 19% IVA
        return costo

    def mostrar_detalles(self):
        return f"Sala: {self.nombre_servicio} (Capacidad: {self.capacidad_personas} personas)"

class AlquilerEquipo(Servicio):
    def __init__(self, identificador, nombre_servicio, tarifa_base, tipo_equipo):
        super().__init__(identificador, nombre_servicio, tarifa_base)
        self.tipo_equipo = tipo_equipo

    def validar_parametros(self):
        if not self.tipo_equipo:
            raise DatoInvalidoError("El tipo de equipo no puede estar vacío.")

    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        # Polimorfismo: El equipo cobra seguro fijo
        costo = (self.tarifa_base * duracion) + 50 # 50 = Seguro fijo
        if descuento > 0: costo -= costo * descuento
        if aplicar_impuesto: costo *= 1.19
        return costo

    def mostrar_detalles(self):
        return f"Equipo: {self.nombre_servicio} (Tipo: {self.tipo_equipo})"

class AsesoriaEspecializada(Servicio):
    def __init__(self, identificador, nombre_servicio, tarifa_base, nivel_experto):
        super().__init__(identificador, nombre_servicio, tarifa_base)
        self.nivel_experto = nivel_experto

    def validar_parametros(self):
        niveles_validos = ["Junior", "Senior", "Master"]
        if self.nivel_experto not in niveles_validos:
            raise DatoInvalidoError(f"El nivel '{self.nivel_experto}' no es válido.")

    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        # Polimorfismo: El costo se multiplica por un factor de nivel
        multiplicador = 1.0 if self.nivel_experto == "Junior" else (1.5 if self.nivel_experto == "Senior" else 2.0)
        costo = (self.tarifa_base * duracion) * multiplicador
        if descuento > 0: costo -= costo * descuento
        if aplicar_impuesto: costo *= 1.19
        return costo

    def mostrar_detalles(self):
        return f"Asesoría: {self.nombre_servicio} (Nivel: {self.nivel_experto})"

# ==========================================
# 5. CLASE RESERVA (INTEGRACIÓN)
# ==========================================

class Reserva:
    """Integra cliente, servicio y maneja estados con excepciones."""
    
    def __init__(self, cliente, servicio, duracion_horas):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion_horas = duracion_horas
        self.estado = "Pendiente"
        self.costo_total = 0.0

    def procesar_reserva(self):
        """Uso de try / except / else / finally para asegurar robustez."""
        logging.info(f"Iniciando procesamiento de reserva para {self.cliente.get_nombre()}...")
        
        try:
            # 1. Validaciones
            if self.duracion_horas <= 0:
                raise DatoInvalidoError("La duración de la reserva debe ser mayor a 0 horas.")
            
            if not self.servicio.activo:
                raise ServicioNoDisponibleError(f"El servicio {self.servicio.nombre_servicio} está inactivo.")
            
            if self.estado == "Cancelada":
                raise ReservaInvalidaError("No se puede procesar una reserva que ya fue cancelada.")
            
            # 2. Cálculo polimórfico y sobrecargado (Aplicando impuesto por defecto)
            self.costo_total = self.servicio.calcular_costo(self.duracion_horas, aplicar_impuesto=True)
            
        except DatoInvalidoError as e:
            logging.error(f"Error de Datos al procesar reserva: {e}")
            self.estado = "Fallida"
            
        except (ServicioNoDisponibleError, ReservaInvalidaError) as e:
            logging.error(f"Error de Lógica de Negocio: {e}")
            self.estado = "Fallida"
            
        except Exception as e:
            # ENCADENAMIENTO DE EXCEPCIONES: Capturamos un error general y lanzamos uno específico
            logging.critical(f"Error inesperado.")
            raise ReservaInvalidaError("Fallo crítico en el sistema de reservas.") from e
            
        else:
            # Este bloque SOLO se ejecuta si el try fue exitoso (no hubo excepciones)
            self.estado = "Confirmada"
            logging.info(f"Reserva PROCESADA EXITOSAMENTE. Costo total: ${self.costo_total:.2f}")
            print(f"✅ ÉXITO: Reserva confirmada para {self.cliente.get_nombre()} por ${self.costo_total:.2f}")
            
        finally:
            # Este bloque SIEMPRE se ejecuta, sin importar si hubo error o no
            logging.info(f"Intento de procesamiento finalizado. Estado final: {self.estado}")
            print(f"ℹ️ FIN DEL PROCESO: El estado de la reserva quedó como '{self.estado}'\n")

    def cancelar(self):
        self.estado = "Cancelada"
        logging.info(f"Reserva del cliente {self.cliente.get_nombre()} ha sido CANCELADA manualmente.")


# ==========================================
# 6. SIMULACIÓN DE 10 OPERACIONES (PRUEBAS DEL SISTEMA)
# ==========================================

def ejecutar_simulacion():
    print("=== INICIANDO SIMULACIÓN DEL SISTEMA SOFTWARE FJ ===")
    print("Revisa el archivo 'registro_operaciones.log' para ver el historial detallado.\n")
    
    listas_clientes = []
    lista_servicios = []
    
    # ---------------------------------------------------------
    print(">>> OPERACIÓN 1: Creación de Cliente Válido")
    try:
        cliente_1 = Cliente("C001", "Juan Perez", "juan@correo.com")
        listas_clientes.append(cliente_1)
        print("✅ Cliente 1 creado con éxito.")
    except Exception as e:
        print(f"❌ Error: {e}")

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 2: Creación de Cliente Inválido (Correo malo)")
    try:
        cliente_invalido = Cliente("C002", "Ana", "correo_sin_arroba.com")
    except DatoInvalidoError as e:
        logging.warning(f"Intento fallido de crear cliente: {e}")
        print(f"🛑 Error controlado correctamente: {e}")

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 3: Creación de Servicio Válido (Sala)")
    try:
        sala_vip = ReservaSala("S001", "Sala VIP Conferencias", 100.0, 50)
        lista_servicios.append(sala_vip)
        print("✅ Servicio Sala VIP creado.")
    except Exception as e:
        print(f"❌ Error: {e}")

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 4: Creación de Servicio Válido (Asesoría)")
    try:
        asesoria = AsesoriaEspecializada("S002", "Consultoría Python", 200.0, "Senior")
        lista_servicios.append(asesoria)
        print("✅ Servicio Asesoría creado.")
    except Exception as e:
        print(f"❌ Error: {e}")

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 5: Creación de Servicio Inválido (Excepción encadenada)")
    try:
        try:
            # Intenta crear una sala con capacidad negativa (ValueError interno)
            sala_error = ReservaSala("S003", "Sala Rota", 50.0, -10)
        except ValueError as e_original:
            # Encadenamos la excepción nativa a nuestra excepción personalizada
            raise DatoInvalidoError("No se pudo registrar la infraestructura.") from e_original
    except DatoInvalidoError as e:
        logging.error(f"Error encadenado capturado: {e}. Causa original: {e.__cause__}")
        print(f"🛑 Error encadenado controlado: {e} (Causa: {e.__cause__})")

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 6: Creación de Reserva Válida y...")
    print(">>> OPERACIÓN 7: Procesamiento Exitoso (Uso de try/else)")
    reserva_1 = Reserva(cliente_1, sala_vip, duracion_horas=4)
    reserva_1.procesar_reserva() # Esto imprimirá el éxito y ejecutará el FINALLY

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 8: Procesamiento de Reserva Inválida (Duración 0)")
    reserva_2 = Reserva(cliente_1, asesoria, duracion_horas=0)
    reserva_2.procesar_reserva() # Fallará por datos, no entra al else, pero sí al finally

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 9: Cancelación Manual de Reserva")
    reserva_3 = Reserva(cliente_1, sala_vip, duracion_horas=2)
    reserva_3.cancelar()
    print("✅ Reserva cancelada correctamente.")

    # ---------------------------------------------------------
    print(">>> OPERACIÓN 10: Intento de procesar la reserva cancelada")
    reserva_3.procesar_reserva() # Dispara ReservaInvalidaError capturada en except

    print("\n=== EL SISTEMA SIGUE FUNCIONANDO ===")
    print("A pesar de los múltiples errores inducidos, la aplicación nunca colapsó.")

if __name__ == "__main__":
    ejecutar_simulacion()