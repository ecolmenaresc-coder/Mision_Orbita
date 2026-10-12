#=========================================================================================================
# Archivo: ejercicio3_soporte_tripulacion.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV2
# Integrantes: Alesandro Chacon Alfaro, Ethan Colmenares Castillo, Leidy Colorado Vega
# Fecha: 12/10/2026
# Versión: 1.0
# Descripción: Verifica si el oxígeno y las provisiones disponibles son suficientes para la tripulación.
#=========================================================================================================


#Entrada de datos: cantidades en unidades ficticias de misión.
oxigeno_disponible = int(input("Oxigeno disponible (unidades): "))
oxigeno_requerido = int(input("Oxigeno requerido (unidades): "))
provisiones_disponibles = int(input("Provisiones disponibles (unidades): "))
provisiones_requeridas = int(input("Provisiones requeridas (unidades): "))

#Desicion y salida: ambos deben alcanzar lo requerido
if oxigeno_disponible >= oxigeno_requerido and provisiones_disponibles >= provisiones_requeridas:
    print("La nave posee recursos suficientes para la tripulación.")

else:
    print("La nave no posee recursos suficientes para la tripulación.")
