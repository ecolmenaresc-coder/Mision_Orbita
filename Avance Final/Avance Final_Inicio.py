# Avance Final

CONSUMO_COMBUSTIBLE_DIARIO = 8
RESERVA_COMBUSTIBLE = 10
CONSUMO_OXIGENO_DIARIO = 2
OXIGENO_EMERGENCIA = 5
CONSUMO_ENERGIA_DIARIO = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3

def calculo_recursos(cantidad_tripulantes, dias_llegar_destino):
    combustible_ida = dias_llegar_destino * CONSUMO_COMBUSTIBLE_DIARIO 
    combustible_regreso = dias_llegar_destino * CONSUMO_COMBUSTIBLE_DIARIO 
    total_combustible = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE
    oxigeno = (cantidad_tripulantes * CONSUMO_OXIGENO_DIARIO) * dias_llegar_destino + OXIGENO_EMERGENCIA 
    energia_requerida = (dias_llegar_destino * CONSUMO_ENERGIA_DIARIO) + ENERGIA_EXPLORACION 
    provision_requerida = (cantidad_tripulantes * dias_llegar_destino) + PROVISIONES_ADICIONALES
    return {"combustible_ida": combustible_ida, "combustible_regreso": combustible_regreso,
            "total_combustible": total_combustible, "oxigeno": oxigeno,
            "energia_requerida": energia_requerida, "provision_requerida": provision_requerida
            }

# ============================================================

# Declaracion de constantes: valores fijos de la mision definidos al inicio para no repetirlos como numeros sueltos en las formulas.
RESERVA_COMBUSTIBLE = 10
MARGEN_MINIMO_COMBUSTIBLE = 10

# Entrada: valores solicitados al usuario que seran utilizados en el bloque de procesamiento para luego ser mostrados en la terminal.
combustible_disponible = int(input("Ingrese la cantidad de combustible disponible: "))
combustible_ida = int(input("Ingrese la cantidad de combustible requerido para llegar: "))
combustible_regreso = int(input("Ingrese la cantidad de combustible requerido en el regreso: "))

# Procesamiento: se calcula el combustible total requerido sumando ida, regreso y reserva, ya que llegar al destino no basta si no alcanza para volver. 
# Luego se calcula el combustible adicional para saber cuánto margen queda después de cubrir la misión.
combustible_total_requerido = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE
combustible_adicional = combustible_disponible - combustible_total_requerido

# Decision: se mide el combustible adicional contra el margen minimo para advertir al usuario si el margen es bajo o no.
if combustible_adicional < MARGEN_MINIMO_COMBUSTIBLE:
    print("Advertencia: el margen adicional de combustible es bajo.")

# Salida: bloque que se utiliza para los elementos utilizados en el codigo que requieran verse en la terminal puedan ser mostrados. Esto es necesario para mostrar los recursos requeridos para completar el viaje.
print(f"El combustible disponible para la mision es: {combustible_disponible} unidades.")
print(f"El combustible requerido para llegar es: {combustible_ida} unidades.")
print(f"El combustible requerido para regresar es: {combustible_regreso} unidades.")
print(f"La reserva de emergencia disponible es de: {RESERVA_COMBUSTIBLE} unidades.")
print(f"El combustible total requerido es de: {combustible_total_requerido} unidades.")
print(f"El combustible disponible despues de la mision es de: {combustible_adicional} unidades.")

