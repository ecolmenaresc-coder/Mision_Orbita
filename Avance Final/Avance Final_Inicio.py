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
DESTINOS = ("Luna","Marte","Europa")
DESTINO_LUNA = {"destino": "Luna", "duracionIda": 3, "duracionRegreso": 3, "valorCientifico": 30}
DESTINO_MARTE = {"destino": "Marte", "duracionIda": 5, "duracionRegreso": 5, "valorCientifico": 60}
DESTINO_EUROPA = {"destino": "Europa", "duracionIda": 7, "duracionRegreso": 7, "valorCientifico": 90}
DESTINOS_INFO = (DESTINO_LUNA, DESTINO_MARTE, DESTINO_EUROPA)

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

def mostrarDestinos():
    contadorDestino = 0
    for destino in DESTINOS_INFO:
        contadorDestino += 1
        return(f"{contadorDestino}. {destino["destino"]}")

def seleccionarDestino(opcionDestino):
    if opcionDestino in range: DESTINOS_INFO
        return(DESTINOS_INFO[0])
    elif opcionDestino == 2:
        return(DESTINOS_INFO[1])
    elif opcionDestino == 3:
        return(DESTINOS_INFO[2])
    else:
        return(None)
    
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