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

#utilizamos ademas de un contador de destino un contador de textos para que de esta forma empieza vacio y en cada vuelta se le agrega una linea nueva
def listarDestinos(destinosInfo):
    """
    Propósito: arma un texto con los destinos disponibles, numerados y uno por línea.
    Parámetros: destinosInfo (tuple): diccionarios con la información de cada destino.
    Retorna: texto con los nombres numerados (str), por ejemplo "1. Luna".
    """
    nombreDestinos = ""
    contadorDestino = 0
    for destino in destinosInfo:
        contadorDestino += 1
        nombreDestinos += f"{contadorDestino}. {destino['destino']}\n"
    return nombreDestinos

def seleccionarDestino(opcionDestino):
    """
    Propósito: obtiene el destino que corresponde al número elegido en el menú.
    Parámetros: opcionDestino (int): número del destino, desde 1 hasta la cantidad de destinos.
    Retorna: diccionario (dict) con la información del destino elegido,
             o None si el número no corresponde a ningún destino.
    """
    if 1 <= opcionDestino <= len(DESTINOS_INFO):
        return(DESTINOS_INFO[opcionDestino - 1])
    else:
        return(None)

def buscarDestino(posibleDestino):
    """
    Propósito: busca un destino por su nombre recorriendo los destinos registrados.
    Parámetros: posibleDestino (str): nombre del destino que escribió el usuario.
    Retorna: diccionario (dict) con la información del destino si existe,
             o None si no está registrado.
    """
    for destino in DESTINOS_INFO:
        if posibleDestino == destino["destino"]:
            return destino
    return None
# ============================================================

# Ejercicio 6 (Alessandro)
def simularViaje(mision, bitacora):
    if mision["estado"] != "autorizada":
        print("Para iniciar el viaje, la misión debe estar autorizada.")
        return mision["estado"]

    oxigenoDiario = mision["cantidadTripulantes"] * CONSUMO_OXIGENO_DIARIO
    provisionesDiarias = mision["cantidadTripulantes"]
    mision["estado"] = "en viaje"

    while mision["diasTranscurridos"] < mision["diasLlegarDestino"]:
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


def calcularDiasSupervivencia(mision):
    tripulantes = mision["cantidadTripulantes"]
    diasPorRecurso = {
        "oxígeno": mision["oxigeno"] // (tripulantes * CONSUMO_OXIGENO_DIARIO),
        "provisiones": mision["provisiones"] // tripulantes,
        "energía": mision["energia"] // CONSUMO_ENERGIA_DIARIO
    }

    
    diasSupervivencia = diasPorRecurso["oxígeno"]
    for dias in diasPorRecurso.values():
        if dias < diasSupervivencia:
            diasSupervivencia = dias

    
    recursosCriticos = []
    for recurso, dias in diasPorRecurso.items():
        if dias == diasSupervivencia:
            recursosCriticos.append(recurso)

    return diasSupervivencia, recursosCriticos


def verificarRegreso(mision, bitacora):
    combustibleDisponible = mision["combustible"]
    combustibleRequerido = mision["combustibleRegreso"]
    diferencia = combustibleDisponible - combustibleRequerido
    regresoPosible = diferencia >= 0

    print(f"Combustible disponible: {combustibleDisponible} unidades")
    print(f"Combustible requerido para regresar: {combustibleRequerido} unidades")

    if regresoPosible:
        print("REGRESO POSIBLE")
        print(f"Combustible estimado después del regreso: {diferencia} unidades")
        evento = "Combustible de regreso verificado. Regreso posible."
    else:
        print("REGRESO NO POSIBLE")
        print("La tripulación ha quedado varada.")
        dias, recursosCriticos = calcularDiasSupervivencia(mision)
        mision["estado"] = "varada"
        mision["diasSupervivencia"] = dias
        mision["recursosCriticos"] = recursosCriticos

        detalle = ", ".join(recursosCriticos)
        print(f"Supervivencia estimada: {dias} días")
        print(f"Recursos críticos: {detalle}")
        evento = f"Tripulación varada. Supervivencia: {dias} días. Recursos críticos: {detalle}."

    if evento not in bitacora:
        bitacora.append(evento)

    return regresoPosible