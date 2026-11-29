# Avance Final

# Declaracion de constantes: valores fijos de la mision definidos al inicio para no repetirlos como numeros sueltos en las formulas
CONSUMO_COMBUSTIBLE_DIARIO = 8
RESERVA_COMBUSTIBLE = 10
CONSUMO_OXIGENO_DIARIO = 2
OXIGENO_EMERGENCIA = 5
CONSUMO_ENERGIA_DIARIO = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3
MARGEN_MINIMO_COMBUSTIBLE = 10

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



def verificarCombustible(combustibleDisponible, combustibleTotalRequerido):
    """Verifica si alcanza el combustible para la misión.

    Parámetros:
        combustibleDisponible (int): unidades disponibles en la nave.
        combustibleTotalRequerido (int): unidades para ida, regreso y reserva.

    Retorna:
        bool: True si alcanza el combustible y False si es insuficiente.
    """
    combustibleAdicional = combustibleDisponible - combustibleTotalRequerido

#Comentando para luego pegarlo en la funcion del final
#    print(f"Combustible disponible: {combustibleDisponible} unidades")
#    print(f"Combustible total requerido: {combustibleTotalRequerido} unidades")
#    print(f"Margen adicional de combustible: {combustibleAdicional} unidades")

    # La advertencia también aplica cuando alcanza, pero sobra poco.
#    if combustibleAdicional < MARGEN_MINIMO_COMBUSTIBLE:
#       print("Advertencia: el margen adicional de combustible es bajo.")

    return combustibleDisponible >= combustibleTotalRequerido

# ============================================================

# Ejercicio 3

def verificarOxigenoYProvisiones(oxigenoDisponible, oxigenoRequerido, provisionesDisponibles, provisionesRequeridas):
    return oxigenoDisponible >= oxigenoRequerido and provisionesDisponibles >= provisionesRequeridas

# ============================================================

# Ejercicio 4 (Alessandro)
def autorizarLanzamiento(combustibleSuficiente, soporteSuficiente,
                        energiaDisponible, energiaRequerida):
    """Determina si hay recursos suficientes para autorizar el lanzamiento.

    Parámetros:
        combustibleSuficiente (bool): resultado de verificarCombustible.
        soporteSuficiente (bool): resultado de verificarOxigenoYProvisiones.
        energiaDisponible (int): unidades de energía de la nave.
        energiaRequerida (int): unidades de energía necesarias para la misión.

    Retorna:
        bool: True si el lanzamiento queda autorizado y False si se rechaza.
    """
    energiaSuficiente = energiaDisponible >= energiaRequerida
    lanzamientoAutorizado = combustibleSuficiente and soporteSuficiente and energiaSuficiente

#Comentando para luego pegarlo en la funcion del final
#    if lanzamientoAutorizado:
#        print("Lanzamiento autorizado.")
#   else:
#       print("Lanzamiento no autorizado. La misión debe ser revisada.") 

    return lanzamientoAutorizado

# ============================================================

# Ejercicio 5 (Ethan)

DESTINOS = ("Luna","Marte","Europa")
DESTINO_LUNA = {"destino": "Luna", "duracionIda": 3, "duracionRegreso": 3, "valorCientifico": 30}
DESTINO_MARTE = {"destino": "Marte", "duracionIda": 5, "duracionRegreso": 5, "valorCientifico": 60}
DESTINO_EUROPA = {"destino": "Europa", "duracionIda": 7, "duracionRegreso": 7, "valorCientifico": 90}
DESTINOS_INFO = (DESTINO_LUNA, DESTINO_MARTE, DESTINO_EUROPA)

contadorDestino = 0
for destino in DESTINOS_INFO:
    contadorDestino += 1
    print(f"{contadorDestino}. {destino["destino"]}")

def eleccionDestino():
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
CONSUMO_COMBUSTIBLE_DIARIO = 8
CONSUMO_OXIGENO_DIARIO = 2
CONSUMO_ENERGIA_DIARIO = 5
CONSUMO_PROVISIONES_DIARIO = 1

#Procesamiento: Este bloque incluye entradas, operaciones logicas, iteraciones, condicionales y decisiones con la finalidad de calcular el dia a dia 
#de viaje para el usuario, dependiendo de los recursos disponibles y la cantidad de tripulantes.
dias_viaje= int(input("Cantidad de dias del viaje: "))
cantidad_tripulantes = int(input("Ingrese la cantidad de tripulantes: "))
combustible_disponible = int(input("Cual es el combustible disponible?: "))
oxigeno_disponible = int(input("Cual es el oxigeno disponible?: "))
energia_disponible = int(input("Cual es la energia disponible?: "))
provisiones_disponibles = int(input("Cuales son las provisiones disponibles?: "))
dias_transcurridos = 0
recursos_necesarios_alcanzados = True
while (dias_transcurridos < dias_viaje) and recursos_necesarios_alcanzados:
    if (combustible_disponible >= CONSUMO_COMBUSTIBLE_DIARIO and oxigeno_disponible >= CONSUMO_OXIGENO_DIARIO * cantidad_tripulantes and 
energia_disponible >= CONSUMO_ENERGIA_DIARIO and provisiones_disponibles >= CONSUMO_PROVISIONES_DIARIO * cantidad_tripulantes):
        combustible_disponible -= CONSUMO_COMBUSTIBLE_DIARIO
        oxigeno_disponible -= CONSUMO_OXIGENO_DIARIO * cantidad_tripulantes
        energia_disponible -= CONSUMO_ENERGIA_DIARIO
        provisiones_disponibles -= CONSUMO_PROVISIONES_DIARIO * cantidad_tripulantes
        dias_transcurridos += 1
        print("----------------------------------------")
        print(f"Dia {dias_transcurridos} | Combustible: {combustible_disponible} | Oxigeno: {oxigeno_disponible} | Energia: {energia_disponible} | Provisiones: {provisiones_disponibles}\n")
    else:
        recursos_necesarios_alcanzados = False
if dias_viaje == dias_transcurridos:
    print(f"La nave llego al destino en {dias_transcurridos} dias")
    print(f"Combustible restante: {combustible_disponible} unidades")
    print(f"Oxígeno restante: {oxigeno_disponible} unidades")
    print(f"Energía restante: {energia_disponible} unidades")
    print(f"Provisiones restantes: {provisiones_disponibles} unidades")
else:
    print(f"Viaje interrumpido en el día {dias_transcurridos + 1}.")
    if combustible_disponible < CONSUMO_COMBUSTIBLE_DIARIO:
        print("Recurso insuficiente: combustible")
    if oxigeno_disponible < CONSUMO_OXIGENO_DIARIO * cantidad_tripulantes:
        print("Recurso insuficiente: oxígeno")
    if energia_disponible < CONSUMO_ENERGIA_DIARIO:
        print("Recurso insuficiente: energía")
    if provisiones_disponibles < CONSUMO_PROVISIONES_DIARIO * cantidad_tripulantes:
        print("Recurso insuficiente: provisiones")
    print(f"Días completados: {dias_transcurridos}")
# ============================================================

# Ejercicio 7 (Ethan)

# ============================================================

# Ejercicio 8 (Alessandro)