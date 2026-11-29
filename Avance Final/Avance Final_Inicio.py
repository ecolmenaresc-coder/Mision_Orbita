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
def simularViaje(mision, bitacora):
    """Simula el viaje de ida y actualiza los recursos al completar cada día.

    Parámetros:
        mision (dict): destino, estado, duración, tripulantes y recursos.
        bitacora (list): eventos de la misión en orden cronológico.

    Retorna:
        str: estado de la misión después de intentar el viaje.
    """
    if mision["estado"] != "autorizada":
        print("Para iniciar el viaje, la misión debe estar autorizada.")
        return mision["estado"]

    oxigenoDiario = mision["cantidadTripulantes"] * CONSUMO_OXIGENO_DIARIO
    provisionesDiarias = mision["cantidadTripulantes"]
    mision["estado"] = "en viaje"

    while mision["diasTranscurridos"] < mision["diasLlegarDestino"]:
        # Antes de avanzar, se aparta el combustible necesario para regresar.
        combustibleTrasElDia = mision["combustible"] - CONSUMO_COMBUSTIBLE_DIARIO
        recursosSuficientes = (
            combustibleTrasElDia >= mision["combustibleRegreso"]
            and mision["oxigeno"] >= oxigenoDiario
            and mision["energia"] >= CONSUMO_ENERGIA_DIARIO
            and mision["provisiones"] >= provisionesDiarias
        )

        if not recursosSuficientes:
            diaPendiente = mision["diasTranscurridos"] + 1
            evento = f"Viaje interrumpido en el día {diaPendiente}."
            mision["estado"] = "fallida"
            bitacora.append(evento)
            print(evento)
            return mision["estado"]

        # El día cuenta como completado después de descontar todos sus recursos.
        mision["combustible"] = combustibleTrasElDia
        mision["oxigeno"] -= oxigenoDiario
        mision["energia"] -= CONSUMO_ENERGIA_DIARIO
        mision["provisiones"] -= provisionesDiarias
        mision["diasTranscurridos"] += 1

        evento = f"Día {mision['diasTranscurridos']} completado."
        bitacora.append(evento)
        print(evento)
        print(f"Combustible: {mision['combustible']} | Oxígeno: {mision['oxigeno']} | "
              f"Energía: {mision['energia']} | Provisiones: {mision['provisiones']}")

    mision["estado"] = "en destino"
    evento = f"La nave llegó a {mision['destino']}."
    bitacora.append(evento)
    print(evento)
    return mision["estado"]
# ============================================================

# Ejercicio 7 (Ethan)

# ============================================================

# Ejercicio 8 (Alessandro)