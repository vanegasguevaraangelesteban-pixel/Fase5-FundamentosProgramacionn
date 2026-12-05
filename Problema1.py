# --------------------------------------------------
# Fase 5 - Evaluación Final POA
# Problema 1
# Clasificación del compromiso de sesiones
# --------------------------------------------------
# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
# Matriz de sesiones
sesiones = [
    ["CLI001", 250, 15],
    ["CLI002", 45, 2],
    ["CLI003", 120, 6],
    ["CLI004", 190, 10],
    ["CLI005", 80, 4]
]
# Encabezado del informe
print("=" * 45)
print("INFORME DE CLASIFICACIÓN DE COMPROMISO")
print("=" * 45)
# Recorrido de la matriz
for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"Cliente: {id_cliente}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 45)

