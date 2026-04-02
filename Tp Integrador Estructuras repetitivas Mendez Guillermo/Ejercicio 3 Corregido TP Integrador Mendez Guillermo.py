           #Ejercicio 3:
#Creo variables de sus dias y opciones
lunes_1 = ""
lunes_2 = ""
lunes_3 = ""
lunes_4 = ""
martes_1 = ""
martes_2 = ""
martes_3 = ""
operador = input("Ingrese nombre del operador: ") #Pregunto nombre de operador y verifico con .isalpha
while not operador.isalpha():
    operador = input("Error, ingrese un nombre solo con letras: ")

opcion = "0"
while opcion != "5": #al igual que en el punto anterior, puse un while para que se ejecute mientras no salga el numero 5, que cortaria el bucle.
        print(f"""MENU:    Operador: {operador}:
          1)Reservar turno
          2)Cancelar turno(por nombre)
          3)Ver agenda del dia
          4)Ver resumen general
          5)Cerrar sistema""")
        opcion = input("Seleccione una opción: ")
        while not opcion.isdigit():
            opcion = input("Error, seleccione una opcion numerica: ")

        if opcion == "1":#Agendar turno
            dia = input("Seleccione un dia: 1 = Lunes, 2 = Martes: ")
            while (not dia.isdigit()) or (int(dia) < 1) or (int(dia) > 2):
                dia = input("Error, ingrese 1 para lunes, 2 para martes: ")
            paciente = input("Ingrese el nombre del paciente: ")
            while not paciente.isalpha():
                    paciente = input("ERROR, ingrese el nombre correctamente: ")

            reservado = False
             #Corrijo usando condicional if / elif en lugar de listas como en la primer entrega. Utilizo bandera: reservado (falso hasta verificar)
            if dia =="1":
            
                if lunes_1 == "":
                    lunes_1 = paciente
                    reservado = True
                    print("Turno reservado en Lunes - Turno 1.\n")
                elif lunes_2 == "":
                    lunes_2 = paciente
                    reservado = True
                    print("Turno reservado en Lunes - Turno 2.\n")
                elif lunes_3 == "":
                    lunes_3 = paciente
                    reservado = True
                    print("Turno reservado en Lunes - Turno 3.\n")
                elif lunes_4 == "":
                    lunes_4 = paciente
                    reservado = True
                    print("Turno reservado en Lunes - Turno 4.\n")
            else:

                if martes_1 == "":
                    martes_1 = paciente
                    reservado = True
                    print("Turno reservado en Martes - Turno 1.\n")
                elif martes_2 == "":
                    martes_2 = paciente
                    reservado = True
                    print("Turno reservado en Martes - Turno 2.\n")
                elif martes_3 == "":
                    martes_3 = paciente
                    reservado = True
                    print("Turno reservado en Martes - Turno 3.\n")

            if reservado == False:
                print("No hay turnos disponibles en ese día.\n")

        elif   opcion == "2": #Cancelar turno
            dia = input("Elegir día (1=Lunes, 2=Martes): ")
            paciente = input("Nombre del paciente a cancelar: ")
            encontrado = False #agrego la variable encontrado para que sea verdadera si se cumplen las condiciones
            
            if dia == "1":
                if lunes_1 == paciente: lunes_1 = ""; encontrado = True
                elif lunes_2 == paciente: lunes_2 = ""; encontrado = True
                elif lunes_3 == paciente: lunes_3 = ""; encontrado = True
                elif lunes_4 == paciente: lunes_4 = ""; encontrado = True
            else:
                if martes_1 == paciente: martes_1 = ""; encontrado = True
                elif martes_2 == paciente: martes_2 = ""; encontrado = True
                elif martes_3 == paciente: martes_3 = ""; encontrado = True
            
            if encontrado: print("Turno cancelado exitosamente.")
            else: print("Paciente no encontrado.")

        elif opcion =="3": #Ver agenda
            dia = input("Elija el dia, 1 = Lunes, 2 = Martes: ")
            #que muestre las cantidades si el valor no es igual (!=) a ""(vacio), sino que muestre "Libre"
            if dia == "1":
                print(f"1: {lunes_1 if lunes_1 != '' else '(libre)'}")
                print(f"2: {lunes_2 if lunes_2 != '' else '(libre)'}")
                print(f"3: {lunes_3 if lunes_3 != '' else '(libre)'}")
                print(f"4: {lunes_4 if lunes_4 != '' else '(libre)'}")
            else:
                print(f"1: {martes_1 if martes_1 != '' else '(libre)'}")
                print(f"2: {martes_2 if martes_2 != '' else '(libre)'}")
                print(f"3: {martes_3 if martes_3 != '' else '(libre)'}")
            
        elif opcion == "4":#Resumen general
            turnos_lunes = 0 #Agrego contador para que actualize, siempre y cuando no este vacio.
            if lunes_1 != "": turnos_lunes += 1
            if lunes_2 != "": turnos_lunes += 1
            if lunes_3 != "": turnos_lunes += 1
            if lunes_4 != "": turnos_lunes += 1

            turnos_martes = 0
            if martes_1 != "": turnos_martes += 1
            if martes_2 != "": turnos_martes += 1
            if martes_3 != "": turnos_martes += 1

            print(f"Turnos lunes: {turnos_lunes} ocupados, {4 - turnos_lunes} disponibles") 
            print(f"Turnos martes: {turnos_martes} ocupados, {3 - turnos_martes} disponibles")
            if turnos_lunes > turnos_martes:
                print("Dia con mas turnos: Lunes")
            elif turnos_martes > turnos_lunes:
                print("Dia con mas turnos: Martes")
            else: print("Empate en cantidad de turnos")
        elif opcion == "5":
          print("Sistema cerrado.")
        
        else: 
            print("Error, seleccione una opción")


  