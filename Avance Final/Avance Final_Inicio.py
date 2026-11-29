# Avance Final

# Declaracion de constantes: valores fijos de la mision definidos al inicio para no repetirlos como numeros sueltos en las formulas
CONSUMO_COMBUSTIBLE_DIARIO = 8
RESERVA_COMBUSTIBLE = 10
CONSUMO_OXIGENO_DIARIO = 2
OXIGENO_EMERGENCIA = 5
CONSUMO_ENERGIA_DIARIO = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3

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

MARGEN_MINIMO_COMBUSTIBLE = 10 #se tiene que agregar a la declaracion de constantes del ejercicio 1

def verificarCombustible(combustibleDisponible, combustibleTotalRequerido): #se agrega debajo de las constantes del ejercicio 1    
    

combustible_adicional = combustible_disponible - combustible_total_requerido

# Salida: bloque que se utiliza para los elementos utilizados en el codigo que requieran verse en la terminal puedan ser mostrados. Esto es necesario para mostrar los recursos requeridos para completar el viaje.
print(f"Combustible disponible: {combustibleDisponible} unidades")
print(f"Combustible total requerido: {combustibleTotalRequerido} unidades")
print(f"Margen adicional de combustible: {combustibleAdicional} unidades")


# Se advierte incluso si alcanza para la misión, pero sobra poco.
if combustible_adicional < MARGEN_MINIMO_COMBUSTIBLE:
    print("Advertencia: el margen adicional de combustible es bajo.")

# ============================================================

# Ejercicio 3

def verificarOxigenoYProvisiones(oxigenoDisponible, oxigenoRequerido, provisionesDisponibles, provisionesRequeridas):
    return oxigenoDisponible >= oxigenoRequerido and provisionesDisponibles >= provisionesRequeridas

# ============================================================

# Ejercicio 4 (Alessandro)

# ============================================================

# Ejercicio 5 (Ethan)

# ============================================================

# Ejercicio 6 (Alessandro)

# ============================================================

# Ejercicio 7 (Ethan)

# ============================================================

# Ejercicio 8 (Alessandro)