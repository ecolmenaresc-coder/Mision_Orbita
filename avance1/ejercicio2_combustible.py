# ============================================================
# Archivo: ejercicio2.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 12/10/2026 Versión: 1.0
# Descripción: Verificacion de combustible para la misión.
# ============================================================

# Declaracion de constantes: valores fijos de la mision definidos al inicio para no repetirlos como numeros sueltos en las formulas.
RESERVA_COMBUSTIBLE = 10
MARGEN_MINIMO_COMBUSTIBLE = 10

# Entrada: valores solicitados al usuario que seran utilizados en el bloque de procesamiento para luego ser mostrados en la terminal.
combustible_disponible = int(input("Ingrese la cantidad de combustible disponible: "))
combustible_ida = int(input("Ingrese la cantidad de combustible requerido para llegar: "))
combustible_regreso = int(input("Ingrese la cantidad de combustible requerido en el regreso: "))

# Procesamiento: se calcula el combustible total requerido sumando ida, regreso y reserva, ya que llegar al destino no basta si no alcanza para volver. 
# Luego se calcula el combustible adicional para saber cuánto margen queda después de cubrir la misión.
combustible_total_requerido = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE
combustible_adicional = combustible_disponible - combustible_total_requerido

# Decision: se mide el combustible adicional contra el margen minimo para advertir al usuario si el margen es bajo o no.
if combustible_adicional < MARGEN_MINIMO_COMBUSTIBLE:
    print("Advertencia: el margen adicional de combustible es bajo.")

# Salida: bloque que se utiliza para los elementos utilizados en el codigo que requieran verse en la terminal puedan ser mostrados. Esto es necesario para mostrar los recursos requeridos para completar el viaje.
print(f"El combustible disponible para la mision es: {combustible_disponible} unidades.")
print(f"El combustible requerido para llegar es: {combustible_ida} unidades.")
print(f"El combustible requerido para regresar es: {combustible_regreso} unidades.")
print(f"La reserva de emergencia disponible es de: {RESERVA_COMBUSTIBLE} unidades.")
print(f"El combustible total requerido es de: {combustible_total_requerido} unidades.")
print(f"El combustible disponible despues de la mision es de: {combustible_adicional} unidades.")
