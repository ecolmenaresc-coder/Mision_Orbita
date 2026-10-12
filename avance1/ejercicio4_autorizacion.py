# ==========================================================================================
# Archivo: ejercicio4_autorizacion_lanzamiento.py
# Curso: SOFT-01 Principios de Programacion 1 - Seccion SCV2
# Integrantes: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 12/10/2026
# Version: 1.0
# Descripcion: Verifica si existen recursos suficientes para autorizar el lanzamiento de la mision.
# ==========================================================================================

#Entrada de datos: cantidades en unidades ficticias de mision.

combustible_disponible = int(input("combustible disponible (unidades):"))
combustible_ida = int(input("Combustible requerido para llegar al destino (unidades): "))
combustible_regreso = int(input("Combustible requerido para regresar (unidades): "))


oxigeno_disponible = int(input("oxigeno disponible (unidades):"))
oxigeno_requerido = int(input("Oxigeno requerido (unidades): "))

energia_disponible = int(input("Energia disponible (unidades): "))
energia_requerida = int(input("Energia requerida (unidades): "))

provisiones_disponibles = int(input("Provisiones disponibles (unidades): "))
provisiones_requeridas = int(input("Provisiones requeridas (unidades): "))

# Proceso: calcular el combustible total requerido, incluyendo el regreso y la reserva.

combustible_total_requerido = combustible_ida + combustible_regreso + 10

# Decision y salida: todos los recursos deben alcanzar lo requerido.

if combustible_disponible >= combustible_total_requerido and oxigeno_disponible >= oxigeno_requerido and energia_disponible >= energia_requerida and provisiones_disponibles >= provisiones_requeridas:
    print("Lanzamiento autorizado.")

else:
    print("Lanzamiento no autorizado. La mision debe ser revisada.")
