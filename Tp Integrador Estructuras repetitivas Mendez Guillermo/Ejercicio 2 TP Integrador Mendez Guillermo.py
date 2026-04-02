#Ejercicio 2
#asigno valores a las variables
usuario = "alumno"
clave_correcta = "python123"
max_intentos = 3
acceso_concedido = False
#ejecuto un for para ejecutar el codigo en cada intento
for intento in range (max_intentos):
    usuario_ingresado = input("Ingrese su usuario: ")
    clave_ingreesada = input(" Ingrese su clave: ")

    if usuario_ingresado == usuario and clave_ingreesada == clave_correcta:
        print("Acceso concedido")
        acceso_concedido = True #si la contraseña es correcta, cambio la variable de acceso a True.
        break
    else:
        print(f"Error, intento {intento +1}/{max_intentos} ")

if not acceso_concedido:
    print("Cuenta Bloqueada")
else: 
          opcion = 0 
          while opcion != "4": #pido que mientras la opcion sea distinta a 4, siga arrojando el menú
              
            print("""MENU:
              1) Ver estado de inscripcion
              2) Cambiar clave
              3) Mostrar mensaje motivacional
              4) Salir""")
            opcion = input("Seleccione una opcion: ")

         
            while not opcion.isdigit():#verifico con .isdigit
               opcion = input("Error, ingrese una opcion: ")
            
           #voy dando las instrucciones por cada numero elegido
            if opcion == "1":
                print("Inscripto")
            elif opcion == "2":
                  nueva_clave = input("Ingrese nueva clave: ")
                  confirmacion = input("Confirme su nueva clave: ")
                  if nueva_clave == confirmacion:
                     clave_correcta = nueva_clave
                     print("Clave actualizada")
                  else: print("Error, las claves no coinciden")

            elif opcion == "3":
                   print("Nunca te rindas, nunca sabes cuando estas a punto de llegar a la meta")
            elif opcion == "4":
                  print("Cerrando sesion")
            else:
                  print("opcion fuera de rango")