#Ejercicio 1 
#Actividad 1
nombre = input("Ingrese su nombre (Solo letras): ")

while not nombre.isalpha() or nombre == "":
    nombre = input("ERROR. Ingrese su nombre (Solo letras): ")

#Actividad 2

cantidad_productos = input("Ingrese cantidad de productos a comprar: ")

while not cantidad_productos.isdigit() or int(cantidad_productos) < 1: 
    cantidad_productos = input("ERROR INGRESE SOLO NUMEROS VALIDOS. Ingrese cantidad de productos a comprar: ")
cantidad_productos = int(cantidad_productos)
#Actividad 3
ahorro = 0
precio_total = 0
for x in range(1,cantidad_productos + 1):

    precio = input("Ingrese precio del producto: ")
    while not precio.isdigit() or int(precio) <= 0:
        precio = input("ERROR INGRESE NUMERO VALIDO. Ingrese precio del producto: ")
    precio = int(precio)
    descuento = input("Tiene descuento? S/N: ")
    while not (descuento in "SsNn"):
        descuento = input("ERROR S/N. Tiene descuento? S/N: ")
    if descuento in "Ss":
        ahorro += precio * 0.10
    precio_total += precio
    print(f"Producto {x} - Precio: {precio} Descuento (S/N): {descuento.lower()}")

ahorrototal = precio_total - ahorro
promedio = (precio_total - ahorro) / cantidad_productos

print (f"Cliente: {nombre}")
print (f"Cantidad de productos: {cantidad_productos}")
print (f"Total sin descuentos: ${precio_total}")
print (f"Total con descuentos: ${ahorrototal:.2f}")
print (f"Ahorro: ${ahorro}")
print (f"Promedio por producto: ${promedio:.2f}")

