# ============================================================
# Archivo: ejercicio8_regreso.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 14/11/2026 Versión: 1.0
# Descripción: Evalúa si la nave puede regresar a la Tierra. Si
#              puede, simula el regreso día a día; si no, calcula
#              cuántos días sobrevive la tripulación y cuál es el
#              recurso limitante.
# ============================================================

# -------------------------------------------------------------
# Constantes: consumos diarios (mismo valores del ejercicio 6)
# -------------------------------------------------------------

CONSUMO_COMBUSTIBLE_DIA = 8
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
CONSUMO_ENERGIA_DIA = 5
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1

# -------------------------------------------------------------
# Entrada de datos 
# -------------------------------------------------------------

cantidad_tripulantes = int(input("Cantidad de tripulantes: "))
dias_viaje_ida = int(input("Cantidad de días del viaje de ida: "))
combustible_disponible = int(input("Combustible disponible (unidades): "))
oxigeno_disponible = int(input("Oxigeno disponible (unidades): ")) 
energia_disponible = int(input("Energía disponible (unidades): "))
provisiones_disponibles = int(input("Provisiones disponibles (unidades): "))


# ---------------------------------------------------------------
# Decisión del escenario: el regreso dura los mismos días que la
# ida, por eso el combustible necesario es días × consumo diario.
# ----------------------------------------------------------------
if combustible_disponible >= dias_viaje_ida * CONSUMO_COMBUSTIBLE_DIA: 
    dias_regreso = 0 
    regreso_activo = True
    while (dias_regreso < dias_viaje_ida) and regreso_activo: 
        if (combustible_disponible >= CONSUMO_COMBUSTIBLE_DIA and oxigeno_disponible >= CONSUMO_OXIGENO_TRIPULANTE_DIA * cantidad_tripulantes and 
    energia_disponible >= CONSUMO_ENERGIA_DIA and provisiones_disponibles >= CONSUMO_PROVISIONES_TRIPULANTE_DIA * cantidad_tripulantes):
            combustible_disponible -= CONSUMO_COMBUSTIBLE_DIA
            oxigeno_disponible -= CONSUMO_OXIGENO_TRIPULANTE_DIA * cantidad_tripulantes
            energia_disponible -= CONSUMO_ENERGIA_DIA
            provisiones_disponibles -= CONSUMO_PROVISIONES_TRIPULANTE_DIA * cantidad_tripulantes
            dias_regreso += 1
            print("----------------------------------------")
            print(f"Dia {dias_regreso} | Combustible: {combustible_disponible} | Oxigeno: {oxigeno_disponible} | Energia: {energia_disponible} | Provisiones: {provisiones_disponibles}\n")
        else:
            regreso_activo = False
    if dias_regreso == dias_viaje_ida:
        print("La tripulación regresó exitosamente a la Tierra.")
        print(f"Combustible restante: {combustible_disponible} unidades")
        print(f"Oxígeno restante: {oxigeno_disponible} unidades")
        print(f"Energía restante: {energia_disponible} unidades")
        print(f"Provisiones restantes: {provisiones_disponibles} unidades")
    else:
        print(f"El regreso se interrumpió en el día {dias_regreso + 1}.")
        if oxigeno_disponible < CONSUMO_OXIGENO_TRIPULANTE_DIA * cantidad_tripulantes:
            print("Recurso insuficiente: oxígeno")
        if energia_disponible < CONSUMO_ENERGIA_DIA:
            print("Recurso insuficiente: energía")
        if provisiones_disponibles < CONSUMO_PROVISIONES_TRIPULANTE_DIA * cantidad_tripulantes:
            print("Recurso insuficiente: provisiones")
        print("La tripulación no completó el regreso.")
else:
    print("La tripulación quedó varada en el destino.")
    dias_oxigeno = oxigeno_disponible // (cantidad_tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA)
    dias_energia = energia_disponible // CONSUMO_ENERGIA_DIA
    dias_provisiones = provisiones_disponibles // cantidad_tripulantes
    supervivencia_estimada = dias_oxigeno
    if dias_energia < supervivencia_estimada:
        supervivencia_estimada = dias_energia
    if dias_provisiones < supervivencia_estimada:
        supervivencia_estimada = dias_provisiones
    print(f"Dias por oxigeno: {dias_oxigeno}")
    print(f"Dias por energía: {dias_energia}")
    print(f"Dias por provisiones: {dias_provisiones}")
    print(f"Supervivencia estimada: {supervivencia_estimada} dias")
    if dias_oxigeno == supervivencia_estimada and dias_energia == supervivencia_estimada and dias_provisiones == supervivencia_estimada:
        print("Recurso(s) limitante(s): oxígeno, energía, provisiones")
    elif dias_oxigeno == supervivencia_estimada and dias_energia == supervivencia_estimada:
        print("Recurso(s) limitante(s): oxígeno, energía")
    elif dias_oxigeno == supervivencia_estimada and dias_provisiones == supervivencia_estimada:
        print("Recurso(s) limitante(s): oxígeno, provisiones")
    elif dias_energia == supervivencia_estimada and dias_provisiones == supervivencia_estimada:
        print("Recurso(s) limitante(s): energía, provisiones")
    elif dias_oxigeno == supervivencia_estimada:
        print("Recurso(s) limitante(s): oxígeno")
    elif dias_energia == supervivencia_estimada:
        print("Recurso(s) limitante(s): energía")
    else:
        print("Recurso(s) limitante(s): provisiones")