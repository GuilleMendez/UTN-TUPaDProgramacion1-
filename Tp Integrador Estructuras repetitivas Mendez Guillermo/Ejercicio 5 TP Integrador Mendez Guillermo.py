#Ejercicio 5:


#Definimos variables
vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3
dano_base_pesado = 15
dano_base_enemigo = 12
turno_gladiador = True
nombre_gladiador = input("Ingres el nombre del gladiador: ")
while not nombre_gladiador.isalpha():#verificamos con isalpha
    nombre_gladiador = input("Error, ingrese un nombre solo con letras: ")

while vida_enemigo > 0 and vida_gladiador > 0:
            print(f""" GLADIADOR: {nombre_gladiador}
            VIDAS DEL GLADIADOR: {vida_gladiador}
            POCIONES: {pociones_vida}
            VIDAS DEL ENEMIGO: {vida_enemigo}
               MENU:
                1) ATAQUE PESADO
                2)RAFAGA VELOZ
                3) CURAR """)
            opcion = input("Seleccione una opcion: ")
            while not opcion.isdigit() or opcion not in ["1","2","3"]:#verificamos con isdigit y con In para que solo tome los valores 1,2,3
                opcion = input("Error, seleccione la opcion 1, 2 o 3: ")
    
            if opcion == "1":
                dano_critico = float(dano_base_pesado)#usamos un float para que salga con decimal
                if vida_enemigo >= 20:
                    vida_enemigo = (vida_enemigo - dano_base_pesado)
                    print(f"Atacaste al enemigo por {dano_base_pesado} puntos")
                elif vida_enemigo < 20:
                        dano_critico = dano_base_pesado * 1.5
                        vida_enemigo = (vida_enemigo - int(dano_critico))
                        print(f"Daño critico: Atacaste al enemigo por {dano_critico} puntos")
                        
                

            elif opcion == "2":#utilizamos un for para que se ejecute 3 veces el daño
                    for i in range(3):
                        vida_enemigo = (vida_enemigo - 5)
                        print("Golpe conectado por 5 de daño")
                    
                    

            elif opcion == "3":
                    if pociones_vida > 0:
                        vida_gladiador += 30
                        if vida_gladiador > 100:#usamos este if para que si la vida está al 100 no siga sumando
                            vida_gladiador = 100
                            pociones_vida -= 1
                        print(f"Te curaste, vida actual: {vida_gladiador}")
                    else:
                        print("No quedan pociones, pierdes el turno intentando buscar una")
            if vida_enemigo > 0:

                vida_gladiador = vida_gladiador - dano_base_enemigo
            print(f"El enemigo te atacó por {dano_base_enemigo} puntos de daño.")

if vida_gladiador > 0:
    print(f"Victoria! {nombre_gladiador} ha ganado la batalla!")
elif vida_gladiador <= 0:
    print("Derrota! Has caido en combate")


