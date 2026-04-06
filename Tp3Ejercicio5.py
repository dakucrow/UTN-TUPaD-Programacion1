print("--- BIENVENIDO A LA ARENA ---")
nombre = input("Ingrese el nombre de su Gladiador: ")
while not nombre.isalpha():
    nombre = input("ERROR: Solo se permiten letras. Ingrese el nombre de su Gladiador: ")
vida_gladiador = 100
vida_enemigo = 100
pociones = 3
daño_gladiador = 15
daño_enemigo = 12
turno_gladiador = True #Variable requerida por consigna
print("=== INICIO DEL COMBATE ===")
while vida_enemigo > 0 and vida_gladiador > 0:
    print(f"{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones} \n1) Ataque pesado\n2) Ráfaga veloz\n3) Curar")
    menu_selector = input("Ingresa una opción: ")
    if not menu_selector.isdigit():
        print ("ERROR: Ingrese un número válido.")
        continue
    menu_selector = int(menu_selector)
    if not (1 <= menu_selector <= 3):
        print("ERROR: opción fuera de rango.")
        continue
    if menu_selector == 1:
        if vida_enemigo < 20:
            vida_enemigo -= daño_gladiador * 1.5
            print(f"Se ha acertado un golpe crítico. Atacaste al enemigo por {(daño_gladiador * 1.5):.2f} puntos de daño.")
        else:
            vida_enemigo -= daño_gladiador
            print(f"Atacaste al enemigo por {daño_gladiador} puntos de daño.")
    elif menu_selector == 2:
        print(">> ¡Inicias una ráfaga de golpes!" )
        for x in range(3):
            vida_enemigo -= 5
            print ("> Golpe conectado por 5 de daño.")
    elif menu_selector == 3:
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print("Te curaste por 30 puntos de vida.")
        else:
            print ("¡No quedan pociones!")
    if vida_enemigo > 0:
        vida_gladiador -= daño_enemigo
        print ("¡El enemigo te atacó por 12 puntos de daño!")
    print("=== NUEVO TURNO ===")
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
elif vida_gladiador <= 0:
    print("DERROTA. Has caído en combate." )