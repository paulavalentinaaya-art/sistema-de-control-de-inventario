# Nombre del estudiante: Paula Valentina Aya Cuchimba
# Grupo: 213022_775
# Programa:Ingeniería en sistemas / UNAD
# Código fuente: autoría propia

# Sistema de control de inventario

# Matriz con la informacion de los articulos
inventario = [
    [101, "Cuadernos", 10, 20],
    [102, "Lapiceros", 35, 30],
    [103, "Borradores", 5, 15],
    [104, "Carpetas", 12, 25],
    [105, "Reglas", 20, 20]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Lista para almacenar los resultados
print("===== CONTROL DE INVENTARIO =====")
print("LISTA DE ARTICULOS Y CANTIDADES A SOLICITAR")
print("----------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print(f"Articulo: {nombre}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")
    print("----------------------------------------")
