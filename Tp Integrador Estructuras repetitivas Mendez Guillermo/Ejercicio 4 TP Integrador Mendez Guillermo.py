#definimos variables
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contador_forzar_seguidos = 0

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():#verificamos con isalpha
    nombre = input("Error, ingrese su nombre correctamente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma == True and tiempo <= 3:#usamos booleano de Alarma para True o False
        print("¡Ssitema bloqueado por alarma!")
        break

    print(f"\n--- ESTADO DEL AGENTE {nombre.upper()} ---")#usamos upper para que pase los valores a mayusculas
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print(f"Alarma: {'Activada' if alarma else 'Apagada'} | Código: [{codigo_parcial}]")
    
   
    print("Acciones:")
    print("1. Forzar cerradura (-20 E, -2 T)")
    print("2. Hackear panel (-10 E, -3 T)")
    print("3. Descansar (+15 E, -1 T)")
    
    opcion = input("Seleccione una opción: ")
    while not opcion.isdigit():#verificamos con isdigit
        opcion = input("Error: Ingrese un número válido: ")

    if opcion == "1":
        #actualizamos variables dependiendo la opcion seleccionada
        energia -= 20
        tiempo -= 2
        contador_forzar_seguidos += 1
        
       
        if contador_forzar_seguidos >= 3:
            alarma = True
            print("Cerradura trabada! Has forzado demasiado. Alarma activada.")
        else:
         
            if energia < 40:
                print("Riesgo de Alarma!")
                riesgo = input("Elija un número de seguridad (1-3): ")
                while not riesgo.isdigit() or int(riesgo) not in [1, 9, 10]:
                    riesgo = input("Error: Ingrese 1, 2 o 3: ")
                if int(riesgo) == 3:
                    alarma = True
                    print("¡Activaste un sensor de presión! Alarma ON.")
            
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Cerradura abierta con éxito!")


    elif opcion == "2":
        
                contador_forzar_seguidos = 0
                energia -= 10
                tiempo -= 3
        
       
                print("Hackeando...")
                for i in range(4): #usamos un for para que ejecute el codigo las 4 veces
                    print(f"Procesando fragmento {i+1}/4")
                    codigo_parcial += "A" 
                    
                if len(codigo_parcial) >= 8: #usamos Len() para que nos tome la cantidad de digitos ingresada
                    if cerraduras_abiertas < 3:
                        cerraduras_abiertas += 1
                        print("¡Código completo! Una cerradura se liberó digitalmente.")
                 
                    codigo_parcial = "" 
             
    elif opcion == "3":
       
                contador_forzar_seguidos = 0
                tiempo -= 1
                recuperacion = 15
                
                if alarma:
                    print("Descansar con la alarma sonando es estresante (-10 energía extra).")
                    recuperacion -= 10
                
                energia += recuperacion
                if energia > 100: 
                    energia = 100
                print(f"Has descansado. Energía actual: {energia}")

    else:
                print("Opción no válida. Pierdes tiempo intentando decidir.")
                tiempo -= 1

if cerraduras_abiertas >= 3:
    print(f"¡VICTORIA! El agente {nombre} ha abierto la bóveda.")
elif energia <= 0:
    print("DERROTA: Te has quedado sin energía.")
elif tiempo <= 0:
    print("DERROTA: Se acabó el tiempo.")
else:
    print("FIN DEL JUEGO: Intento fallido.")
    

