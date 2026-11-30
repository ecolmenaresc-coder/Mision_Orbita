# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Alessandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 30/11/2026 Versión: 3.0
# Descripción: Sistema integrado que administra el ciclo completo
# de una misión de exploración espacial.
# ============================================================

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
ENERGIA_TERRENO = 8
ENERGIA_MUESTRA = 12
ENERGIA_OBSERVACION = 5
PROVISIONES_MUESTRA = 2
SIN_CONSUMO = 0
PUNTOS_TERRENO = 10
PUNTOS_MUESTRA = 20
PUNTOS_OBSERVACION = 8
INCREMENTO = 1
OPCION_FINALIZAR_EXPLORACION = 4
ACTIVIDADES = (
    {"nombre": "Analizar terreno", "costoEnergia": ENERGIA_TERRENO,
     "costoProvisiones": SIN_CONSUMO, "puntos": PUNTOS_TERRENO, "esMuestra": False},
    {"nombre": "Recolectar muestra", "costoEnergia": ENERGIA_MUESTRA,
     "costoProvisiones": PROVISIONES_MUESTRA, "puntos": PUNTOS_MUESTRA, "esMuestra": True},
    {"nombre": "Realizar observación", "costoEnergia": ENERGIA_OBSERVACION,
     "costoProvisiones": SIN_CONSUMO, "puntos": PUNTOS_OBSERVACION, "esMuestra": False},
)
NIVEL_RIESGO_BAJO = "Bajo"
NIVEL_RIESGO_MEDIO = "Medio"
NIVEL_RIESGO_ALTO = "Alto"
MARGEN_SEGURO_COMBUSTIBLE = 30
ESTADO_PREPARADA = "preparada"
VALOR_INICIAL = 0
PRIMERA_POSICION = 0
ESTADO_FINAL_EXITOSA = "Misión exitosa"
ESTADO_FINAL_PARCIAL = "Misión parcialmente exitosa"
ESTADO_FINAL_SIN_EXPLORACION = "Misión sin exploración"
ESTADO_FINAL_FALLIDA = "Misión fallida"
PRIMERA_OPCION = 1
MENSAJE_ENTRADA_INVALIDA = "Entrada no válida. Intente de nuevo."
SEPARADOR_RECURSOS = ", "
DIGITO_MINIMO = "0"
DIGITO_MAXIMO = "9"
ESPACIO = " "
ESTADO_VARADA = "varada"
OPCION_PREPARAR = 1
OPCION_CONSULTAR_ESTADO = 2
OPCION_EVALUAR_LANZAMIENTO = 3
OPCION_INICIAR_VIAJE = 4
OPCION_EXPLORAR = 5
OPCION_VERIFICAR_REGRESO = 6
OPCION_BITACORA = 7
OPCION_RESULTADOS = 8
OPCION_DESTINOS = 9
OPCION_CIENTIFICOS = 10
OPCION_FINALIZAR = 11
OPCION_LISTAR_DESTINOS = 1
OPCION_BUSCAR_DESTINO = 2
ESTADO_AUTORIZADA = "autorizada"
ESTADO_NO_AUTORIZADA = "no autorizada"
ESTADO_FALLIDA = "fallida"
MENSAJE_SIN_MISION = "Primero debe preparar una misión (opción 1)."

def esEnteroPositivo(texto):
    """Indica si un texto representa un número entero mayor que cero.

    Parámetros:
        texto (str): lo que escribió el usuario.

    Retorna:
        bool: True si todos sus caracteres son dígitos y el valor es mayor que cero.
    """
    if len(texto) == VALOR_INICIAL:
        return False
    # Basta un carácter que no sea dígito para rechazar el texto completo.
    for caracter in texto:
        if caracter < DIGITO_MINIMO or caracter > DIGITO_MAXIMO:
            return False
    return int(texto) > VALOR_INICIAL

def esTextoNoVacio(texto):
    """Indica si un texto tiene al menos un carácter distinto de espacio.

    Parámetros:
        texto (str): lo que escribió el usuario.

    Retorna:
        bool: True si tiene contenido, False si está vacío o solo tiene espacios.
    """
    for caracter in texto:
        if caracter != ESPACIO:
            return True
    return False

def leerEnteroPositivo(mensaje):
    """Pide un número al usuario hasta que escriba un entero positivo.

    Parámetros:
        mensaje (str): texto que se muestra al pedir el dato.

    Retorna:
        int: el entero positivo ingresado.
    """
    valor = input(mensaje)
    while not esEnteroPositivo(valor):
        print(MENSAJE_ENTRADA_INVALIDA)
        valor = input(mensaje)
    return int(valor)

def leerOpcion(mensaje, minimo, maximo):
    """Pide una opción de menú hasta que esté dentro del rango permitido.

    Parámetros:
        mensaje (str): texto que se muestra al pedir la opción.
        minimo (int): menor opción válida.
        maximo (int): mayor opción válida.

    Retorna:
        int: opción válida elegida por el usuario.
    """
    opcion = leerEnteroPositivo(mensaje)
    while opcion < minimo or opcion > maximo:
        print(MENSAJE_ENTRADA_INVALIDA)
        opcion = leerEnteroPositivo(mensaje)
    return opcion

def leerTextoNoVacio(mensaje):
    """Pide un texto al usuario hasta que no esté vacío.

    Parámetros:
        mensaje (str): texto que se muestra al pedir el dato.

    Retorna:
        str: el texto ingresado.
    """
    texto = input(mensaje)
    while not esTextoNoVacio(texto):
        print(MENSAJE_ENTRADA_INVALIDA)
        texto = input(mensaje)
    return texto

def calcularRecursos(cantidadTripulantes, diasLlegarDestino):
    """
    Propósito: calcula los recursos que requiere la misión para el viaje de ida y
               regreso, incluyendo la reserva de combustible y los márgenes de seguridad.
    Parámetros: cantidadTripulantes (int): número de tripulantes de la misión.
                diasLlegarDestino (int): días del viaje de ida (el regreso dura lo mismo).
    Retorna: diccionario (dict) con las claves "combustibleIda", "combustibleRegreso",
             "totalCombustible", "oxigeno", "energiaRequerida" y "provisionRequerida",
             todas int.
    """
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

def verificarCombustible(combustibleDisponible, combustibleTotalRequerido):
    """Verifica si alcanza el combustible para la misión.

    Parámetros:
        combustibleDisponible (int): unidades disponibles en la nave.
        combustibleTotalRequerido (int): unidades para ida, regreso y reserva.

    Retorna:
        bool: True si alcanza el combustible y False si es insuficiente.
    """

    return combustibleDisponible >= combustibleTotalRequerido

def verificarOxigenoYProvisiones(oxigenoDisponible, oxigenoRequerido, provisionesDisponibles, provisionesRequeridas):
    """
    Propósito: comprueba si los recursos de soporte vital alcanzan para la tripulación.
    Parámetros: oxigenoDisponible (int): oxígeno con el que cuenta la nave.
                oxigenoRequerido (int): oxígeno que necesita la misión.
                provisionesDisponibles (int): provisiones con las que cuenta la nave.
                provisionesRequeridas (int): provisiones que necesita la misión.
    Retorna: True si alcanzan el oxígeno y las provisiones, False si falta alguno (bool).
    """
    return oxigenoDisponible >= oxigenoRequerido and provisionesDisponibles >= provisionesRequeridas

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

    return lanzamientoAutorizado

def determinarNivelRiesgo(margenCombustible, soporteVitalSuficiente):
    """Determina el nivel de riesgo de la misión antes del lanzamiento.

    Parámetros:
        margenCombustible (int): combustible disponible menos combustible
            total requerido (puede ser negativo).
        soporteVitalSuficiente (bool): True si alcanzan oxígeno y provisiones.

    Retorna:
        str: "Alto", "Medio" o "Bajo" según el margen y el soporte vital.
    """
    # Sin soporte vital o con margen bajo el mínimo, cualquier imprevisto compromete a la tripulación.
    if not soporteVitalSuficiente or margenCombustible < MARGEN_MINIMO_COMBUSTIBLE:
        return NIVEL_RIESGO_ALTO
    # Hay margen suficiente, pero todavía por debajo del colchón considerado seguro.
    if margenCombustible < MARGEN_SEGURO_COMBUSTIBLE:
        return NIVEL_RIESGO_MEDIO
    return NIVEL_RIESGO_BAJO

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

def prepararMision(nombreMision, cantidadTripulantes, destino, combustible, oxigeno, energia, provisiones):
    """Crea el diccionario de la misión con sus recursos y contadores iniciales.

    Parámetros:
        nombreMision (str): nombre de la misión.
        cantidadTripulantes (int): número de tripulantes de la misión.
        destino (dict): destino elegido, tomado de DESTINOS_INFO.
        combustible (int): combustible disponible en la nave.
        oxigeno (int): oxígeno disponible en la nave.
        energia (int): energía disponible en la nave.
        provisiones (int): provisiones disponibles en la nave.

    Retorna:
        dict: misión lista para evaluar el lanzamiento, con estado "preparada".
    """
    diasLlegarDestino = destino["duracionIda"]
    # Se reutiliza calcularRecursos para no repetir la fórmula del combustible de regreso.
    recursosRequeridos = calcularRecursos(cantidadTripulantes, diasLlegarDestino)

    mision = {
        "nombreMision": nombreMision,
        "cantidadTripulantes": cantidadTripulantes,
        "destino": destino["destino"],
        "diasLlegarDestino": diasLlegarDestino,
        "combustible": combustible,
        "combustibleIda": recursosRequeridos["combustibleIda"],
        "combustibleRegreso": recursosRequeridos["combustibleRegreso"],
        "oxigeno": oxigeno,
        "energia": energia,
        "provisiones": provisiones,
        "diasTranscurridos": VALOR_INICIAL,
        "puntosCientificos": VALOR_INICIAL,
        "muestrasRecolectadas": VALOR_INICIAL,
        "diasSupervivencia": VALOR_INICIAL,
        "estado": ESTADO_PREPARADA,
    }
    return mision

def simularViaje(mision, bitacora):
    """Simula el viaje de ida día por día, descontando los recursos de cada día.

    Parámetros:
        mision (dict): estado de la misión, se modifica.
        bitacora (list): eventos de la misión, se le agregan eventos.

    Retorna:
        str: estado resultante de la misión: "en destino" si la nave llegó,
             "fallida" si el viaje se interrumpió, o el estado actual si la
             misión no estaba autorizada.
    """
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

def verificarExploracion(mision):
    """
    Propósito: comprueba si la nave ya llegó al destino y se puede explorar.
    Parámetros: mision (dict): estado actual de la misión.
    Retorna: True si el estado es "en destino", False en caso contrario (bool).
    """
    return mision["estado"] == "en destino"


def obtenerActividad(opcionActividad):
    """
    Propósito: obtiene la actividad científica que corresponde a la opción elegida.
    Parámetros: opcionActividad (int): número de la actividad, desde 1.
    Retorna: diccionario (dict) con los datos de la actividad,
             o None si la opción no corresponde a ninguna.
    """
    if 1 <= opcionActividad <= len(ACTIVIDADES):
        return ACTIVIDADES[opcionActividad - 1]
    return None


def verificarRecursosActividad(mision, actividad):
    """
    Propósito: comprueba si hay energía y provisiones para realizar la actividad.
    Parámetros: mision (dict): estado de la misión.
                actividad (dict): datos de la actividad elegida.
    Retorna: True si alcanzan ambos recursos, False si falta alguno (bool).
    """
    return (mision["energia"] >= actividad["costoEnergia"]
            and mision["provisiones"] >= actividad["costoProvisiones"])


def registrarActividad(mision, actividad, puntuaciones, bitacora):
    """
    Propósito: aplica los efectos de una actividad realizada: descuenta recursos,
               suma puntos y muestras, guarda la puntuación y anota la bitácora.
    Parámetros: mision (dict): estado de la misión, se modifica.
                actividad (dict): datos de la actividad realizada.
                puntuaciones (list): puntajes obtenidos, se le agrega uno.
                bitacora (list): eventos de la misión, se le agregan eventos.
    Retorna: None (modifica las estructuras recibidas).
    """
    mision["energia"] -= actividad["costoEnergia"]
    mision["provisiones"] -= actividad["costoProvisiones"]
    mision["puntosCientificos"] += actividad["puntos"]
    puntuaciones.append(actividad["puntos"])
    bitacora.append(f"Actividad realizada: {actividad['nombre']}.")

    # Solo una recolección completada aumenta el contador de muestras.
    if actividad["esMuestra"]:
        mision["muestrasRecolectadas"] += INCREMENTO
        bitacora.append("Muestra recolectada.")


def listarActividades(actividades):
    """
    Propósito: arma el texto del menú de actividades, numeradas y una por línea.
    Parámetros: actividades (tuple): diccionarios con los datos de cada actividad.
    Retorna: texto con las actividades numeradas (str).
    """
    textoActividades = ""
    contadorActividad = 0
    for actividad in actividades:
        contadorActividad += 1
        textoActividades += f"{contadorActividad}. {actividad['nombre']}\n"
    return textoActividades


def mostrarResumenExploracion(mision, puntuaciones):
    """
    Propósito: muestra el resumen de la exploración realizada.
    Parámetros: mision (dict): estado de la misión.
                puntuaciones (list): puntajes de las actividades realizadas.
    Retorna: None (solo muestra información en consola).
    """
    print("\nActividades realizadas:", len(puntuaciones))
    print("Muestras recolectadas:", mision["muestrasRecolectadas"])
    print("Puntos científicos:", mision["puntosCientificos"])
    print("Energía restante:", mision["energia"], "unidades")
    print("Provisiones restantes:", mision["provisiones"], "unidades")


def ejecutarExploracion(mision, bitacora, puntuaciones):
    """
    Propósito: coordina la exploración: muestra el submenú de actividades, las
               ejecuta mientras haya recursos y muestra el resumen al terminar.
    Parámetros: mision (dict): estado de la misión, se modifica.
                bitacora (list): eventos de la misión, se modifica.
                puntuaciones (list): puntajes de las actividades, se modifica.
    Retorna: True si se realizó la exploración, False si no se podía explorar (bool).
    """
    if not verificarExploracion(mision):
        print("No se puede explorar: la nave todavía no ha llegado al destino.")
        return False

    explorando = True
    while explorando:
        print("\n" + listarActividades(ACTIVIDADES) + f"{OPCION_FINALIZAR_EXPLORACION}. Finalizar exploración")
        opcion = leerOpcion("Seleccione una opción: ", PRIMERA_OPCION, OPCION_FINALIZAR_EXPLORACION)

        if opcion == OPCION_FINALIZAR_EXPLORACION:
            explorando = False
        else:
            actividad = obtenerActividad(opcion)
            if actividad is None:
                print("Opción no válida.")
            elif verificarRecursosActividad(mision, actividad):
                registrarActividad(mision, actividad, puntuaciones, bitacora)
                print(f"Actividad realizada: {actividad['nombre']}. "
                      f"Puntos obtenidos: {actividad['puntos']}")
            else:
                evento = "Recursos insuficientes para realizar la actividad. La exploración finaliza."
                bitacora.append(evento)
                print(evento)
                explorando = False

    bitacora.append("Exploración finalizada.")
    mostrarResumenExploracion(mision, puntuaciones)
    return True

def calcularDiasSupervivencia(mision):
    """Calcula cuántos días puede sobrevivir la tripulación con los recursos restantes.

    Parámetros:
        mision (dict): estado de la misión, con tripulantes, oxígeno,
            provisiones y energía restantes.

    Retorna:
        tuple: (días de supervivencia (int), lista de recursos críticos (list)).
               La lista tiene más de un recurso si se agotan el mismo día.
    """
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
    """Verifica si el combustible restante alcanza para regresar.

    Si no alcanza, cambia el estado a "varada" y guarda los días de
    supervivencia y los recursos críticos en la misión.

    Parámetros:
        mision (dict): estado de la misión, se modifica si queda varada.
        bitacora (list): eventos de la misión, se le agrega el resultado.

    Retorna:
        bool: True si el regreso es posible, False si la tripulación queda varada.
    """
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

        detalle = ""
        for recurso in recursosCriticos:
            if detalle != "":
                detalle += SEPARADOR_RECURSOS
            detalle += recurso

    if evento not in bitacora:
        bitacora.append(evento)

    return regresoPosible

def calcularEstadisticas(puntuaciones):
    """Calcula las estadísticas de las puntuaciones de la exploración.

    Parámetros:
        puntuaciones (list): puntos obtenidos en cada actividad realizada.

    Retorna:
        dict: cantidad, total, promedio, mayor y menor puntuación;
              None si todavía no hay actividades registradas.
    """
    if len(puntuaciones) == 0:
        return None

    total = VALOR_INICIAL
    mayor = puntuaciones[PRIMERA_POSICION]
    menor = puntuaciones[PRIMERA_POSICION]
    for puntuacion in puntuaciones:
        total += puntuacion
        if puntuacion > mayor:
            mayor = puntuacion
        if puntuacion < menor:
            menor = puntuacion

    cantidad = len(puntuaciones)
    return {
        "cantidad": cantidad,
        "total": total,
        "promedio": total / cantidad,
        "mayor": mayor,
        "menor": menor,
    }

def ordenarPuntuaciones(puntuaciones, ascendente):
    """Ordena las puntuaciones con el algoritmo de burbuja.

    Parámetros:
        puntuaciones (list): puntos obtenidos en cada actividad.
        ascendente (bool): True ordena de menor a mayor, False de mayor a menor.

    Retorna:
        list: nueva lista ordenada; la lista original no se modifica.
    """
    # Se trabaja sobre una copia para conservar el orden cronológico original.
    ordenadas = []
    for puntuacion in puntuaciones:
        ordenadas.append(puntuacion)

    cantidad = len(ordenadas)
    for pasada in range(cantidad - INCREMENTO):
        # En cada pasada el valor más "grande" queda al final, así que ese tramo no se revisa de nuevo.
        for posicion in range(cantidad - INCREMENTO - pasada):
            siguiente = posicion + INCREMENTO
            if ascendente:
                debeIntercambiar = ordenadas[posicion] > ordenadas[siguiente]
            else:
                debeIntercambiar = ordenadas[posicion] < ordenadas[siguiente]

            if debeIntercambiar:
                ordenadas[posicion], ordenadas[siguiente] = ordenadas[siguiente], ordenadas[posicion]
    return ordenadas

def determinarEstadoFinal(mision, cantidadActividades):
    """Determina el estado final de la misión según llegada, regreso y exploración.

    Parámetros:
        mision (dict): estado actual de la misión.
        cantidadActividades (int): actividades científicas realizadas.

    Retorna:
        str: uno de los cuatro estados finales de la misión.
    """
    llegoDestino = mision["diasTranscurridos"] >= mision["diasLlegarDestino"]
    puedeRegresar = mision["combustible"] >= mision["combustibleRegreso"]

    if not llegoDestino:
        return ESTADO_FINAL_FALLIDA
    # Si llegó pero no puede regresar, la tripulación está varada.
    if not puedeRegresar:
        return ESTADO_FINAL_PARCIAL
    if cantidadActividades > VALOR_INICIAL:
        return ESTADO_FINAL_EXITOSA
    return ESTADO_FINAL_SIN_EXPLORACION

def generarResumenFinal(mision, puntuaciones):
    """Arma el resumen final de la misión como un texto.

    Parámetros:
        mision (dict): estado actual de la misión.
        puntuaciones (list): puntos de cada actividad realizada.

    Retorna:
        str: resumen con misión, recursos, exploración, regreso y estado final.
    """
    cantidadActividades = len(puntuaciones)
    diferenciaCombustible = mision["combustible"] - mision["combustibleRegreso"]
    llegoDestino = mision["diasTranscurridos"] >= mision["diasLlegarDestino"]

    resumen = "--- INFORMACIÓN DE LA MISIÓN ---\n"
    resumen += f"Nombre: {mision['nombreMision']}\n"
    resumen += f"Destino: {mision['destino']}\n"
    resumen += f"Tripulantes: {mision['cantidadTripulantes']}\n"
    resumen += f"Duración prevista de ida: {mision['diasLlegarDestino']} días\n"
    resumen += f"Días completados: {mision['diasTranscurridos']}\n"
    resumen += "--- RECURSOS ---\n"
    resumen += f"Combustible restante: {mision['combustible']}\n"
    resumen += f"Combustible requerido para regresar: {mision['combustibleRegreso']}\n"
    resumen += f"Diferencia de combustible para el regreso: {diferenciaCombustible}\n"
    resumen += f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | Provisiones: {mision['provisiones']}\n"
    resumen += "--- EXPLORACIÓN ---\n"
    resumen += f"Actividades realizadas: {cantidadActividades}\n"
    resumen += f"Muestras recolectadas: {mision['muestrasRecolectadas']}\n"
    resumen += f"Puntos científicos: {mision['puntosCientificos']}\n"
    resumen += "--- REGRESO ---\n"
    if not llegoDestino:
        resumen += "La nave no alcanzó el destino; no aplica el regreso.\n"
    elif diferenciaCombustible >= VALOR_INICIAL:
        resumen += "Regreso posible.\n"
        resumen += f"Combustible disponible: {mision['combustible']} | Requerido: {mision['combustibleRegreso']}\n"
        resumen += f"Combustible estimado después del regreso: {diferenciaCombustible}\n"
    else:
        dias, recursosCriticos = calcularDiasSupervivencia(mision)
        # Se arma el texto de los recursos críticos con un acumulador, separados por coma.
        textoRecursos = ""
        for recurso in recursosCriticos:
            if textoRecursos != "":
                textoRecursos += SEPARADOR_RECURSOS
            textoRecursos += recurso
        resumen += "La tripulación está varada.\n"
        resumen += f"Días estimados de supervivencia: {dias}\n"
        resumen += f"Recurso limitante: {textoRecursos}\n"
    resumen += f"ESTADO FINAL: {determinarEstadoFinal(mision, cantidadActividades)}\n"
    return resumen

# ============================================================
# Consultas
# ============================================================

def generarTextoEstado(mision):
    """Arma el texto con el estado actual de la misión.

    Parámetros:
        mision (dict): estado actual de la misión.

    Retorna:
        str: información de la misión, recursos, avance y exploración.
    """
    texto = f"Misión: {mision['nombreMision']}\n"
    texto += f"Destino: {mision['destino']} | Tripulantes: {mision['cantidadTripulantes']}\n"
    texto += f"Estado: {mision['estado']}\n"
    texto += f"Días transcurridos: {mision['diasTranscurridos']} de {mision['diasLlegarDestino']}\n"
    texto += f"Combustible: {mision['combustible']} | Requerido para llegar: {mision['combustibleIda']} "
    texto += f"| Requerido para regresar: {mision['combustibleRegreso']}\n"
    texto += f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | Provisiones: {mision['provisiones']}\n"
    texto += f"Puntos científicos: {mision['puntosCientificos']} | Muestras: {mision['muestrasRecolectadas']}\n"
    # Los días de supervivencia solo existen cuando la tripulación quedó varada.
    if mision["estado"] == ESTADO_VARADA:
        texto += f"Días estimados de supervivencia: {mision['diasSupervivencia']}\n"
    return texto

def listarBitacora(bitacora):
    """Arma el texto de la bitácora con los eventos numerados en orden cronológico.

    Parámetros:
        bitacora (list): eventos de la misión, del más antiguo al más reciente.

    Retorna:
        str: eventos numerados uno por línea; texto vacío si no hay eventos.
    """
    textoBitacora = ""
    contadorEvento = VALOR_INICIAL
    for evento in bitacora:
        contadorEvento += INCREMENTO
        textoBitacora += f"{contadorEvento}. {evento}\n"
    return textoBitacora

# ============================================================
# Menú principal
# ============================================================

def haLlegadoDestino(mision):
    """Indica si la nave ya completó los días de viaje hasta el destino.

    Parámetros:
        mision (dict): estado actual de la misión.

    Retorna:
        bool: True si los días transcurridos alcanzan los días de ida.
    """
    return mision["diasTranscurridos"] >= mision["diasLlegarDestino"]

def obtenerTextoMenu():
    """Arma el texto del menú principal.

    Retorna:
        str: opciones del menú numeradas, una por línea.
    """
    texto = "\n===== MISIÓN ÓRBITA =====\n"
    texto += "1. Preparar una nueva misión\n"
    texto += "2. Consultar estado de la misión\n"
    texto += "3. Evaluar condiciones de lanzamiento\n"
    texto += "4. Iniciar viaje\n"
    texto += "5. Realizar exploración\n"
    texto += "6. Verificar condiciones para el regreso\n"
    texto += "7. Consultar bitácora\n"
    texto += "8. Consultar resultados de la misión\n"
    texto += "9. Consultar y buscar destinos\n"
    texto += "10. Resultados científicos\n"
    texto += "11. Finalizar programa\n"
    return texto

def ejecutarPrepararMision():
    """Pide los datos de una nueva misión y la prepara.

    Retorna:
        dict: la misión preparada.
    """
    nombreMision = leerTextoNoVacio("Nombre de la misión: ")
    cantidadTripulantes = leerEnteroPositivo("Cantidad de tripulantes: ")
    print("\nDestinos disponibles:\n" + listarDestinos(DESTINOS_INFO))
    opcionDestino = leerOpcion("Seleccione el destino: ", PRIMERA_OPCION, len(DESTINOS_INFO))
    destino = seleccionarDestino(opcionDestino)
    combustible = leerEnteroPositivo("Combustible disponible: ")
    oxigeno = leerEnteroPositivo("Oxígeno disponible: ")
    energia = leerEnteroPositivo("Energía disponible: ")
    provisiones = leerEnteroPositivo("Provisiones disponibles: ")

    mision = prepararMision(nombreMision, cantidadTripulantes, destino,
                            combustible, oxigeno, energia, provisiones)
    print("Misión preparada correctamente.")
    return mision

def ejecutarEvaluarLanzamiento(mision, bitacora):
    """Evalúa los recursos y decide si se autoriza el lanzamiento.

    Parámetros:
        mision (dict): estado de la misión, se modifica su estado.
        bitacora (list): eventos de la misión, se le agrega el resultado.

    Retorna:
        None (muestra el resultado y modifica las estructuras recibidas).
    """
    if mision["estado"] != ESTADO_PREPARADA:
        print("El lanzamiento solo se evalúa en una misión recién preparada.")
    else:
        recursos = calcularRecursos(mision["cantidadTripulantes"], mision["diasLlegarDestino"])
        combustibleSuficiente = verificarCombustible(mision["combustible"], recursos["totalCombustible"])
        soporteSuficiente = verificarOxigenoYProvisiones(mision["oxigeno"], recursos["oxigeno"],
                                                         mision["provisiones"], recursos["provisionRequerida"])
        lanzamientoAutorizado = autorizarLanzamiento(combustibleSuficiente, soporteSuficiente,
                                                     mision["energia"], recursos["energiaRequerida"])
        margenCombustible = mision["combustible"] - recursos["totalCombustible"]
        nivelRiesgo = determinarNivelRiesgo(margenCombustible, soporteSuficiente)

        print(f"Combustible disponible: {mision['combustible']} | requerido: {recursos['totalCombustible']}")
        print(f"Oxígeno disponible: {mision['oxigeno']} | requerido: {recursos['oxigeno']}")
        print(f"Provisiones disponibles: {mision['provisiones']} | requeridas: {recursos['provisionRequerida']}")
        print(f"Energía disponible: {mision['energia']} | requerida: {recursos['energiaRequerida']}")
        print(f"Margen adicional de combustible: {margenCombustible}")
        if margenCombustible < MARGEN_MINIMO_COMBUSTIBLE:
            print("Advertencia: el margen adicional de combustible es bajo.")
        print(f"Nivel de riesgo: {nivelRiesgo}")

        if lanzamientoAutorizado:
            mision["estado"] = ESTADO_AUTORIZADA
            evento = "Lanzamiento autorizado."
        else:
            mision["estado"] = ESTADO_NO_AUTORIZADA
            evento = "Lanzamiento no autorizado. La misión debe ser revisada."
        bitacora.append(evento)
        print(evento)

def ejecutarIniciarViaje(mision, bitacora):
    """Inicia el viaje si el orden de las operaciones lo permite.

    Parámetros:
        mision (dict): estado de la misión, se modifica.
        bitacora (list): eventos de la misión, se modifica.

    Retorna:
        None (muestra mensajes y modifica las estructuras recibidas).
    """
    if mision["estado"] == ESTADO_FALLIDA:
        print("La misión falló y no puede reiniciarse. Prepare una nueva misión.")
    elif haLlegadoDestino(mision):
        print("La misión ya llegó a su destino. No se puede iniciar otro viaje.")
    else:
        simularViaje(mision, bitacora)

def ejecutarVerificarRegreso(mision, bitacora):
    """Verifica el combustible de regreso si la nave ya llegó al destino.

    Parámetros:
        mision (dict): estado de la misión, se modifica.
        bitacora (list): eventos de la misión, se modifica.

    Retorna:
        None (muestra mensajes y modifica las estructuras recibidas).
    """
    if haLlegadoDestino(mision):
        verificarRegreso(mision, bitacora)
        mision["regresoVerificado"] = True
    else:
        print("Todavía no se ha llegado al destino; no se puede verificar el regreso.")

def ejecutarConsultarResultados(mision, puntuaciones):
    """Muestra el resumen final si la misión ya terminó.

    Parámetros:
        mision (dict): estado de la misión.
        puntuaciones (list): puntos de cada actividad realizada.

    Retorna:
        None (solo muestra información en consola).
    """
    misionTerminada = mision["estado"] == ESTADO_FALLIDA or mision["regresoVerificado"]
    if misionTerminada:
        print(generarResumenFinal(mision, puntuaciones))
    else:
        print("La misión aún no termina. Verifique el regreso (opción 6) para ver los resultados.")

def ejecutarConsultaDestinos():
    """Permite listar los destinos o buscar uno por su nombre.

    Retorna:
        None (solo interactúa con la consola).
    """
    print("\n1. Listar destinos")
    print("2. Buscar destino por nombre")
    opcion = leerOpcion("Seleccione una opción: ", PRIMERA_OPCION, OPCION_BUSCAR_DESTINO)

    if opcion == OPCION_LISTAR_DESTINOS:
        print(listarDestinos(DESTINOS_INFO))
    else:
        print("\nDestinos registrados:\n" + listarDestinos(DESTINOS_INFO))
        nombre = leerTextoNoVacio("Escriba el nombre exacto del destino: ")
        destino = buscarDestino(nombre)
        if destino is None:
            print(f"El destino {nombre} no se encuentra registrado.")
        else:
            print(f"Destino encontrado: {destino['destino']} | Días de ida: {destino['duracionIda']} "
                  f"| Valor científico: {destino['valorCientifico']}")

def ejecutarResultadosCientificos(puntuaciones):
    """Muestra las puntuaciones, sus estadísticas y sus dos ordenamientos.

    Parámetros:
        puntuaciones (list): puntos de cada actividad realizada.

    Retorna:
        None (solo muestra información en consola).
    """
    estadisticas = calcularEstadisticas(puntuaciones)
    if estadisticas is None:
        print("No hay actividades registradas.")
    else:
        print(f"Puntuaciones: {puntuaciones}")
        print(f"Actividades realizadas: {estadisticas['cantidad']}")
        print(f"Total de puntos científicos: {estadisticas['total']}")
        print(f"Promedio por actividad: {estadisticas['promedio']}")
        print(f"Mayor puntuación: {estadisticas['mayor']}")
        print(f"Menor puntuación: {estadisticas['menor']}")
        print(f"De menor a mayor: {ordenarPuntuaciones(puntuaciones, True)}")
        print(f"De mayor a menor: {ordenarPuntuaciones(puntuaciones, False)}")

def main():
    """Coordina el sistema: muestra el menú y ejecuta la opción elegida hasta finalizar."""
    mision = None
    bitacora = []
    puntuaciones = []
    opcion = VALOR_INICIAL

    while opcion != OPCION_FINALIZAR:
        print(obtenerTextoMenu())
        opcion = leerOpcion("Seleccione una opción: ", PRIMERA_OPCION, OPCION_FINALIZAR)

        # Estas opciones no dependen de que exista una misión.
        if opcion == OPCION_PREPARAR:
            mision = ejecutarPrepararMision()
            # Una misión nueva empieza con bitácora y puntuaciones nuevas.
            bitacora = ["Misión creada."]
            puntuaciones = []
        elif opcion == OPCION_BITACORA:
            textoBitacora = listarBitacora(bitacora)
            if textoBitacora == "":
                print("La bitácora está vacía.")
            else:
                print(textoBitacora)
        elif opcion == OPCION_DESTINOS:
            ejecutarConsultaDestinos()
        elif opcion == OPCION_CIENTIFICOS:
            ejecutarResultadosCientificos(puntuaciones)
        elif opcion == OPCION_FINALIZAR:
            print("Programa finalizado.")
        # Las demás opciones requieren una misión preparada.
        elif mision is None:
            print(MENSAJE_SIN_MISION)
        elif opcion == OPCION_CONSULTAR_ESTADO:
            print(generarTextoEstado(mision))
        elif opcion == OPCION_EVALUAR_LANZAMIENTO:
            ejecutarEvaluarLanzamiento(mision, bitacora)
        elif opcion == OPCION_INICIAR_VIAJE:
            ejecutarIniciarViaje(mision, bitacora)
        elif opcion == OPCION_EXPLORAR:
            ejecutarExploracion(mision, bitacora, puntuaciones)
        elif opcion == OPCION_VERIFICAR_REGRESO:
            ejecutarVerificarRegreso(mision, bitacora)
        elif opcion == OPCION_RESULTADOS:
            ejecutarConsultarResultados(mision, puntuaciones)


main()