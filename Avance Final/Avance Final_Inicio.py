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
# Archivo: ejercicio7_exploracion.py
# Curso: SOFT-01 Principios de Programación 1 - Seccion SCP0
# Integrantes del grupo: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 15/11/2026 Versión: 1.0
# Descripcion: Gestiona actividades de exploración, sus recursos
# y sus resultados mediante un menu repetitivo.
# ============================================================

# Constantes: centralizan los costos y premios de cada actividad.
ENERGIA_TERRENO = 8
ENERGIA_MUESTRA = 12
ENERGIA_OBSERVACION = 5
PROVISIONES_MUESTRA = 2
SIN_CONSUMO = 0
PUNTOS_TERRENO = 10
PUNTOS_MUESTRA = 20
PUNTOS_OBSERVACION = 8
INCREMENTO = 1

# Entradas: asume números enteros positivos.
energia = int(input("Energía disponible (unidades): "))
provisiones = int(input("Provisiones disponibles (unidades): "))

# Inicialización: los contadores y el acumulador comienzan de cero.
puntos_cientificos = 0
actividades_realizadas = 0
muestras_recolectadas = 0
exploracion_activa = True

# Ciclo: continúa hasta finalizar o rechazar una actividad.
while exploracion_activa:
    print("\n1. Analizar terreno")
    print("2. Recolectar muestra")
    print("3. Realizar observación")
    print("4. Finalizar exploración")
    opcion = int(input("Seleccione una opción: "))

    # Se reinician los datos temporales para no reutilizar una actividad anterior.
    actividad_valida = False
    es_muestra = False
    nombre_actividad = ""
    costo_energia = 0
    costo_provisiones = 0
    puntos_actividad = 0

    # Selección múltiple: solo las opciones 1, 2 y 3 preparan una actividad.
    match opcion:
        case 1:
            actividad_valida = True
            nombre_actividad = "Analizar terreno"
            costo_energia = ENERGIA_TERRENO
            costo_provisiones = SIN_CONSUMO
            puntos_actividad = PUNTOS_TERRENO
        case 2:
            actividad_valida = True
            es_muestra = True
            nombre_actividad = "Recolectar muestra"
            costo_energia = ENERGIA_MUESTRA
            costo_provisiones = PROVISIONES_MUESTRA
            puntos_actividad = PUNTOS_MUESTRA
        case 3:
            actividad_valida = True
            nombre_actividad = "Realizar observación"
            costo_energia = ENERGIA_OBSERVACION
            costo_provisiones = SIN_CONSUMO
            puntos_actividad = PUNTOS_OBSERVACION
        case 4:
            exploracion_activa = False
        case _:
            print("Opción no válida.")

    # Se comprueban ambos recursos antes de modificar el estado de la misión.
    if actividad_valida:
        if energia >= costo_energia and provisiones >= costo_provisiones:
            energia = energia - costo_energia
            provisiones = provisiones - costo_provisiones
            actividades_realizadas = actividades_realizadas + INCREMENTO
            puntos_cientificos = puntos_cientificos + puntos_actividad

            # Solo una recolección completada aumenta el contador de muestras.
            if es_muestra:
                muestras_recolectadas = muestras_recolectadas + INCREMENTO

            print("Actividad realizada:", nombre_actividad + ".",
                  "Puntos obtenidos:", puntos_actividad)
        else:
            print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
            exploracion_activa = False

# Salidas: el resumen se muestra para ambas formas de terminar el ciclo.
print("\nActividades realizadas:", actividades_realizadas)
print("Muestras recolectadas:", muestras_recolectadas)
print("Puntos científicos:", puntos_cientificos)
print("Energía restante:", energia, "unidades")
print("Provisiones restantes:", provisiones, "unidades")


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