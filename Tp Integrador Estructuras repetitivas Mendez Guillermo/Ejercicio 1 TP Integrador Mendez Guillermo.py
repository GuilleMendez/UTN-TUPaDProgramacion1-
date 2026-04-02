#Ejercicio 1:
#Definimos variables
descuento = 0.90
total_con_descuento = 0
total_sin_descuento = 0

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
 nombre = input("Error, el nombre solo debe contener letras, intente de nuevo: ")
 
 #Chequeo con .isdigit
cant_prod_str = input("Ingrese la cantidad de productos: ")
while not cant_prod_str.isdigit() or int(cant_prod_str) <= 0:
   print(input("Error, ingrese un numero válido: "))

cant_productos = int(cant_prod_str)
#uso el for para ejecutar el codigo por cada cantidad ingresada
for i in range(cant_productos):
   print(f"Producto {i + 1}")
   precio_str = (input("Ingrese el precio: "))
   #chequeo con .isdigit
   while not precio_str.isdigit():
        precio_str = input("Error, ingrese un precio válido: ")

    
   precio = int(precio_str)
    #aplico el .lower para que pase todo a minusculas
   tiene_descuento = input("Tiene descuento? S/N: ").lower()
   while  tiene_descuento not in ['n','s']:
        tiene_descuento = input("Error, ingrese N para NO, y S para SI: ").lower()

   total_sin_descuento = total_sin_descuento + precio

   if tiene_descuento == "s":
      precio_final = precio * descuento
   else: precio_final = precio

   total_con_descuento = total_con_descuento + precio_final

#defino las variables de ahorro y promedio
ahorro_total = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cant_productos
#escribo el print
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cant_productos}")
print(f"total sin descuentos: {total_sin_descuento}")
print(f"Total con descuentos: {total_con_descuento}")
print(f"Ahorro: {ahorro_total}")
print(f"Promedio por producto: {promedio:.2f}")