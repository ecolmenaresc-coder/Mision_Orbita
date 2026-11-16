# ============================================================
# Archivo: ejercicio6.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 15/11/2026 Versión: 1.0
# Descripción: Simula día a día el viaje hacia el destino.
# ============================================================

# Constantes: consumo diario fijo de la misión. Se declaran al inicio para no
# repetir números sueltos en las condiciones ni en los descuentos.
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