# Avance Final

# Declaracion de constantes: valores fijos de la mision definidos al inicio para no repetirlos como numeros sueltos en las formulas
CONSUMO_COMBUSTIBLE_DIARIO = 8
RESERVA_COMBUSTIBLE = 10
CONSUMO_OXIGENO_DIARIO = 2
OXIGENO_EMERGENCIA = 5
CONSUMO_ENERGIA_DIARIO = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3

def calcularRecursos(cantidadTripulantes, diasLlegarDestino):
    combustibleIda = diasLlegarDestino * CONSUMO_COMBUSTIBLE_DIARIO
    combustibleRegreso = diasLlegarDestino * CONSUMO_COMBUSTIBLE_DIARIO
    totalCombustible = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    oxigeno = (cantidadTripulantes * CONSUMO_OXIGENO_DIARIO) * diasLlegarDestino + OXIGENO_EMERGENCIA
    energiaRequerida = (diasLlegarDestino * CONSUMO_ENERGIA_DIARIO) + ENERGIA_EXPLORACION
    provisionRequerida = (cantidadTripulantes * diasLlegarDestino) + PROVISIONES_ADICIONALES
    return {"combustibleIda": combustibleIda, "combustibleRegreso": combustibleRegreso,
            "totalCombustible": totalCombustible, "oxigeno": oxigeno,
            "energiaRequerida": energiaRequerida, "provisionRequerida": provisionRequerida
            }

# ============================================================

MARGEN_MINIMO_COMBUSTIBLE = 10 #se tiene que agregar a la declaracion de constantes del ejercicio 1

def verificarCombustible(combustibleDisponible, combustibleTotalRequerido): #se agrega debajo de las constantes del ejercicio 1    
    

combustible_adicional = combustible_disponible - combustible_total_requerido

# Salida: bloque que se utiliza para los elementos utilizados en el codigo que requieran verse en la terminal puedan ser mostrados. Esto es necesario para mostrar los recursos requeridos para completar el viaje.
print(f"Combustible disponible: {combustibleDisponible} unidades")
print(f"Combustible total requerido: {combustibleTotalRequerido} unidades")
print(f"Margen adicional de combustible: {combustibleAdicional} unidades")


# Se advierte incluso si alcanza para la misión, pero sobra poco.
if combustible_adicional < MARGEN_MINIMO_COMBUSTIBLE:
    print("Advertencia: el margen adicional de combustible es bajo.")

# ============================================================

# Ejercicio 3

def verificarOxigenoYProvisiones(oxigenoDisponible, oxigenoRequerido, provisionesDisponibles, provisionesRequeridas):
    return oxigenoDisponible >= oxigenoRequerido and provisionesDisponibles >= provisionesRequeridas

# ============================================================

# Ejercicio 4 (Alessandro)

# ============================================================

# Ejercicio 5 (Ethan)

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

nombre_mision = input("Escribe el nombre de la mision: ")
cantidad_tripulantes = int(input("Ingrese la cantidad de tripulantes: "))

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

# ============================================================

# Ejercicio 6 (Alessandro)

# ============================================================

# Ejercicio 7 (Ethan)

# ============================================================

# Ejercicio 8 (Alessandro)