# Sistema Integral de Gestión - Software FJ 🏢⚙️

Este repositorio contiene la solución a la "Práctica Simulada en GitHub" del curso de Programación. El proyecto es un sistema de gestión para clientes, servicios y reservas, desarrollado en **Python** bajo el paradigma de Programación Orientada a Objetos (POO).

## 🎯 Objetivo del Proyecto
Construir una aplicación estable, modular y extensible que implemente de forma rigurosa los principios de la POO y garantice la continuidad del sistema ante fallos, utilizando técnicas avanzadas de manejo de excepciones y registro de eventos (Logs), prescindiendo de motores de bases de datos.

## 🚀 Características Técnicas Implementadas
* **Abstracción:** Uso de clases abstractas (`ABC`) para definir contratos genéricos (`EntidadGenerica`, `Servicio`).
* **Encapsulamiento:** Ocultamiento de atributos sensibles en la clase `Cliente` con validaciones estrictas en sus métodos *setters*.
* **Herencia y Polimorfismo:** Clases derivadas de servicios (`ReservaSala`, `AlquilerEquipo`, `AsesoriaEspecializada`) que sobrescriben métodos para realizar cálculos de costos y validaciones únicas.
* **Sobrecarga Simulada:** Métodos adaptables mediante el uso de parámetros opcionales.
* **Manejo Avanzado de Excepciones:** 
  * Creación de excepciones personalizadas (`SoftwareFJError`, `DatoInvalidoError`, etc.).
  * Implementación rigurosa de bloques `try / except / else / finally`.
  * Encadenamiento de excepciones (Exception Chaining).
* **Sistema de Logs:** Registro automático de eventos y errores en un archivo `registro_operaciones.log`.

## 🛠️ Ejecución
Para ejecutar el simulador y ver el manejo defensivo de errores en acción, ejecuta el script principal en la terminal:
```bash
python sistema_software_fj.py
