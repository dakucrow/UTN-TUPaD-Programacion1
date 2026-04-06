#Ejercicio 3
#Inicializacion de días
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""
#Pedir nombre del operador
operador = input("Ingrese su nombre (Solo letras): ")

while not operador.isalpha():
    operador = input("ERROR. Ingrese su nombre (Solo letras): ")
#Menu repetitivo hasta salir:
while True:
    print("\n--- MENÚ ---\n 1) Reservar turno\n 2) Cancelar turno\n 3) Ver agenda del día\n 4) Ver resumen general\n 5) Cerrar sistema\n")
    menu_selector = input("Ingresa una opción: ")

    if not menu_selector.isdigit():
        print ("ERROR: Ingrese un número válido.")
        continue
    menu_selector = int(menu_selector)
    if not (1 <= menu_selector <= 5):
        print("ERROR: opción fuera de rango.")
        continue
    #Reservar turno
    if menu_selector == 1:
        #Elegir dia Lunes-Martes
        print("Elegir día (1=Lunes, 2=Martes).")
        menu_selector_dia = input("Ingresa una opción: ")
        if not menu_selector_dia.isdigit():
            print ("ERROR: Ingrese un número válido.")
            continue
        menu_selector_dia = int(menu_selector_dia)
        if not (1 <= menu_selector_dia <= 2):
            print("ERROR: opción fuera de rango.")
            continue
        #Pedir nombre 
        nombre = input("Ingrese su nombre (Solo letras): ")
        while not nombre.isalpha():
            nombre = input("ERROR. Ingrese su nombre (Solo letras): ")
        #Si es Lunes
        if menu_selector_dia == 1: 
            if nombre not in (lunes1,lunes2,lunes3,lunes4):
            #Si nombre no esta en ningun lunes, Lo guardo
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print ("Turnos no disponibles")
            #Si esta en algun lunes, ya tiene turno. no se guarda.
            else:
                print("Paciente ya tiene turno para esta fecha.")
        #Si es martes
        elif menu_selector_dia == 2:
            if nombre not in (martes1,martes2,martes3):
            #Si nombre no esta en ningun martes, Lo guardo
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print ("Turnos no disponibles")
            #Si esta en algun martes, ya tiene turno. no se guarda.
            else:
                print("Paciente ya tiene turno para esta fecha.")
    #Cancelar turno
    elif menu_selector == 2:
        #Elegir dia Lunes-Martes
        print("Elegir día (1=Lunes, 2=Martes).")
        menu_selector_dia = input("Ingresa una opción: ")
        if not menu_selector_dia.isdigit():
            print ("ERROR: Ingrese un número válido.")
            continue
        menu_selector_dia = int(menu_selector_dia)
        if not (1 <= menu_selector_dia <= 2):
            print("ERROR: opción fuera de rango.")
            continue
        #Pedir nombre 
        nombre = input("Ingrese su nombre (Solo letras): ")
        while not nombre.isalpha():
            nombre = input("ERROR. Ingrese su nombre (Solo letras): ")
        if menu_selector_dia == 1: 
            if nombre in (lunes1,lunes2,lunes3,lunes4):
            #Si nombre esta en ningun lunes, lo borro
                if lunes1 == nombre:
                    lunes1 = ""
                    print("Turno cancelado")
                elif lunes2 == nombre:
                    lunes2 = ""
                    print("Turno cancelado")
                elif lunes3 == nombre:
                    lunes3 = ""
                    print("Turno cancelado")
                elif lunes4 == nombre:
                    lunes4 = ""
                    print("Turno cancelado")
                    
            #Si no esta en algun lunes, no tiene turno. no hace nada.
            else:
                print ("Paciente sin turno dia seleccionado.")
        #Si es martes
        elif menu_selector_dia == 2:
            if nombre in (martes1,martes2,martes3):
            #Si nombre  esta en ningun martes, lo borro
                if martes1 == nombre:
                    martes1 = ""
                    print("Turno cancelado")
                elif martes2 == nombre:
                    martes2 = ""
                    print("Turno cancelado")
                elif martes3 == nombre:
                    martes3 = ""
                    print("Turno cancelado")
            #Si no esta en algun martes, no tiene turno, no hace nada.
            else:
                print ("Paciente sin turno dia seleccionado.")
    #Agenda del dia
    elif menu_selector == 3:
        #Lunes
        print ("Agenda del dia Lunes:")
        if lunes1 == "":
            print ("Turno 1: (libre)")
        else:
            print (f"Turno 1: {lunes1}")
        if lunes2 == "":
            print ("Turno 2: (libre)")
        else:
            print (f"Turno 2: {lunes2}")
        if lunes3 == "":
            print ("Turno 3: (libre)")
        else:
            print (f"Turno 3: {lunes3}")
        if lunes4 == "":
            print("Turno 4: (libre)")
        else:
            print (f"Turno 4: {lunes4}")
        #Martes
        print ("Agenda del dia Martes:")
        if martes1 == "":
            print ("Turno 1: (libre)")
        else:
            print (f"Turno 1: {martes1}")
        if martes2 == "":
            print ("Turno 2: (libre)")
        else:
            print (f"Turno 2: {martes2}")
        if martes3 == "":
            print ("Turno 3: (libre)")
        else:
            print (f"Turno 3: {martes3}")
    #Resumen general
    elif menu_selector == 4:
        lunes_vacio = 0
        martes_vacio = 0
        lunes_ocupado = 0
        martes_ocupado = 0 
        if lunes1 == "":
            lunes_vacio += 1
        else:
            lunes_ocupado += 1
        if lunes2 == "":
            lunes_vacio += 1
        else:
            lunes_ocupado += 1
        if lunes3 == "":
            lunes_vacio += 1
        else:
            lunes_ocupado += 1
        if lunes4 == "":
            lunes_vacio += 1
        else:
            lunes_ocupado += 1
        if martes1 == "":
            martes_vacio += 1
        else:
            martes_ocupado += 1
        if martes2 == "":
            martes_vacio += 1
        else:
            martes_ocupado += 1
        if martes3 == "":
            martes_vacio += 1
        else:
            martes_ocupado += 1
        if lunes_vacio == martes_vacio:
            print("Día con más turnos libres: Empate")
        elif lunes_vacio > martes_vacio:
            print("Día con más turnos libres: Lunes")
        else:
            print("Día con más turnos libres: Martes")
        print(f"Lunes:\nTurnos ocupados: {lunes_ocupado}\nTurnos libres: {lunes_vacio}\n")
        print(f"Martes:\nTurnos ocupados: {martes_ocupado}\nTurnos libres: {martes_vacio}\n")
    #Cerrar sistema
    elif menu_selector == 5:
        break
print("Fin del programa. Adiós.")

