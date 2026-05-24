#ALCIBIADES BUITRAGO ROMERO
#GRUPO_213022_275
#FUNDAMENTOS DE PROGRAMACION
#CODIGO FUENTE AUTORIA PROPIA
ELECTRODOMESTICOS = [
    {"1001":"televisor", "stock actual": 15, "stock minimo": 20 },
    {"1002":"nevera", "stock actual": 8, "stock minimo": 10 },
    {"1003":"lavadora", "stock actual": 5, "stock minimo": 10 },
    {"1004":"estufa", "stock actual": 18, "stock minimo": 15 },
    {"1005":"microondas", "stock actual": 12, "stock minimo": 10 }
]

def verificar_stock(stock_actual, stock_minimo,producto):
    """ calcular cantidad exacta a pedir """
    
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
    
    
for producto in ELECTRODOMESTICOS:
    nombre=list(producto.items())[0] 
    stock_actual = producto["stock actual"]
    stock_minimo = producto["stock minimo"]
    cantidad_a_pedir = verificar_stock(stock_actual, stock_minimo, producto)
    print(f"Producto: {nombre}, Cantidad a pedir: {cantidad_a_pedir}")