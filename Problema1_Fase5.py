#Solicitar la informacion de las sesiones y clasificar el compromiso 
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
#Matriz de sesiones
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 150, 6],
    [104, 300, 15],
    [105, 80, 4],
    [106,20,5],
    [107,198,10]
]
#Generar el informe final de resultados 
print("INFORME DE COMPROMISO\n")
for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    resultado = clasificar_compromiso(duracion, clics)
    print("Cliente:", id_cliente, "- Compromiso:", resultado)
