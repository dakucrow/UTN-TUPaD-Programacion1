energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
cont_alarma = 0
print ("Bienvenido a la bóveda.\nTenés que abrir 3 cerraduras para escapar.\nContás con energía y tiempo limitados.\nCada intento consume recursos.\nSi te quedás sin energía o sin tiempo, perdés.\nSi abrís las 3 cerraduras, ganás.\nBuena suerte!")
print("/////////////////////////////////////////////////////////////////////////////")
#Inicio
#Pedir nombre
nombre = input("Ingrese su nombre (Solo letras): ")
while not nombre.isalpha():
    nombre = input("ERROR. Ingrese su nombre (Solo letras): ")
#Menu principal opciones
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    estado_alarma = "ACTIVA" if alarma else "INACTIVA"
    print(f"\nEstado -> Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas} | Alarma: {estado_alarma}")
    print("\n--- MENÚ ---\n 1)Forzar cerradura\n 2)Hackear Panel \n 3)Descansar\n")
    menu_selector = input("Ingresa una opción: ")
    if not menu_selector.isdigit():
        print ("ERROR: Ingrese un número válido.")
        continue
    menu_selector = int(menu_selector)
    if not (1 <= menu_selector <= 3):
        print("ERROR: opción fuera de rango.")
        continue
    #FORZAR CERRADURA
    if menu_selector == 1:
        cont_alarma += 1
        energia -= 20
        tiempo -= 2 
        if cont_alarma == 3:
            alarma = True
            print("Se trabó la cerradura. Se activa la alarma.")
            print("Fallaste al forzar la cerradura")
            continue
        #Si no hay alarma
        if not alarma:
            if energia < 40:
                #SI la energia esta debajo de 40 hay riesgo de alarma
                print("RIESGO DE ALARMA")
                #Selector riesgo de alarma
                while True:
                    forzar_selector = input("Ingresa una opción (1-3): ")
                    if not forzar_selector.isdigit():
                        print ("ERROR: Ingrese un número válido.")
                        continue
                    forzar_selector = int(forzar_selector)
                    if not (1 <= forzar_selector <= 3):
                        print("ERROR: opción fuera de rango.")
                        continue
                    break
                if forzar_selector == 3:
                    alarma = True
                    print("Se ha activado una alarma.")
                    print("Fallaste al forzar la cerradura")
                else:
                    print("No hay alarma.")
                    print("Se ha forzado la cerradura")
                    cerraduras_abiertas += 1
            else:
                print("No hay alarma.")
                print("Se ha forzado la cerradura")
                cerraduras_abiertas += 1
        #Si hay alarma.
        else:
            print("Alarma activa.")
            print("Fallaste al forzar la cerradura")
    #Hackear panel
    elif menu_selector == 2:
        cont_alarma = 0
        energia -= 10
        tiempo -= 3
        for x in range(4):
            codigo_parcial += "z"
            print(codigo_parcial)
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se ha abierto una cerradura.")
    #Descansar
    elif menu_selector == 3:
        cont_alarma = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
        print (f"Has descansado. Energia actual: {energia}")
    if cerraduras_abiertas == 3:
        print ("VICTORIA. Lo has conseguido")
        exit()
    elif alarma and tiempo <= 3:
        print ("El sistema se ha bloqueado. Mision fallida.")
        exit()
print ("Te quedaste sin recursos. Mision fallida.")