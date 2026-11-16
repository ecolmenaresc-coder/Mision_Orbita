# ============================================================
# Archivo: ejercicio5.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 15/11/2026 Versión: 1.0
# Descripción: Selecciona el destino de la misión, calcula los recursos requeridos según la duración del viaje y decide si el lanzamiento se autoriza.
# ============================================================

# Declaracion de constantes: valores fijos de la mision definidos al inicio para no repetirlos como numeros sueltos en las formulas
CONSUMO_COMBUSTIBLE_DIARIO = 8
RESERVA_COMBUSTIBLE = 10
CONSUMO_OXIGENO_DIARIO = 2
OXIGENO_EMERGENCIA = 5
CONSUMO_ENERGIA_DIARIO = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3
LUNA = 3
MARTE = 5
EUROPA = 7
DESTINO_INVALIDO = 0
# Entrada: valores solicitados al usuario que seran utilizados en el bloque de procesamiento para luego ser mostrados en la terminal.
nombre_mision = input("Escribe el nombre de la mision: ")
cantidad_tripulantes = int(input("Ingrese la cantidad de tripulantes: "))

# Procesamiento: bloque de codigo que incluye los elementos constantes y de entrada para procesar la informacion que luego sera mostrada en la salida y terminal. 
# Esto es requerido para calcular recursos necesarios para completar el viaje. se usa DESTINO_INVALIDO como valor centinela para que "dias"
# exista siempre; así, después del match, se puede saber si la opción fue válida. Tambien, solo se piden los recursos y se calcula si el destino fue válido
# (dias cambió respecto al centinela), de lo contrario no tiene sentido procesar.

dias = DESTINO_INVALIDO
print("----- Destinos disponibles -----")
print("1. Luna")
print("2. Marte")
print("3. Europa")
decision_destino = int(input("Cual es su destino?: "))
match decision_destino:
    case 1:
        destino = "Luna"
        dias = LUNA
    case 2:
        destino = "Marte"
        dias = MARTE
    case 3:
        destino = "Europa"
        dias = EUROPA
    case _:
        print("Opción de destino no válida. La misión no puede planificarse.")
if dias != DESTINO_INVALIDO:
    print("----------------------------------------")
    combustible_disponible = int(input("Cual es el combustible disponible?: "))
    oxigeno_disponible = int(input("Cual es el oxigeno disponible?: "))
    energia_disponible = int(input("Cual es la energia disponible?: "))
    provisiones_disponibles = int(input("Cuales son las provisiones disponibles?: "))
    combustible_ida = dias * CONSUMO_COMBUSTIBLE_DIARIO 
    combustible_regreso = dias * CONSUMO_COMBUSTIBLE_DIARIO 
    total_combustible_requerido = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE
    oxigeno_requerido = (cantidad_tripulantes * CONSUMO_OXIGENO_DIARIO) * dias + OXIGENO_EMERGENCIA 
    energia_requerida = (dias * CONSUMO_ENERGIA_DIARIO) + ENERGIA_EXPLORACION 
    provisiones_requeridas = (cantidad_tripulantes * dias) + PROVISIONES_ADICIONALES
    print("----------------------------------------")
    print(f"Mision: {nombre_mision}")
    print(f"Destino: {destino}")
    print(f"Tripulantes: {cantidad_tripulantes}")
    print(f"Duración del viaje de ida: {dias} dias")
    print(f"Combustible para llegar: {combustible_ida} unidades")
    print(f"Combustible para regresar: {combustible_regreso} unidades")
    print(f"Reserva de combustible: {RESERVA_COMBUSTIBLE} unidades")
    print(f"Combustible total requerido: {total_combustible_requerido} unidades")
    print(f"Oxigeno requerido: {oxigeno_requerido} unidades")
    print(f"Energia requerida: {energia_requerida} unidades")
    print(f"Provisiones requeridas: {provisiones_requeridas} unidades\n")
    if (combustible_disponible >= total_combustible_requerido) and (oxigeno_disponible >= oxigeno_requerido) and (energia_disponible >= energia_requerida) and (provisiones_disponibles >= provisiones_requeridas):
        print("Lanzamiento autorizado.")
    else:
        print("Lanzamiento no autorizado. La misión debe ser revisada.")

