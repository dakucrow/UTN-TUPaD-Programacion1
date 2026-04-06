#Ejercicio 2
import random
usuario_correcto = "alumno"
clave_correcta = "python123"


for x in range(3):
    usuario = input(f"Intento {x+1}/3 - Usuario: ")
    clave = input("Clave: ")
    if usuario == usuario_correcto and clave == clave_correcta:
        break
    else:
        print ("ERROR: Credenciales inválidas.")
if not (usuario == usuario_correcto and clave == clave_correcta):
    print("Cuenta bloqueada.")
    print ("\nFINAL DEL PROGRAMA. Chau")
    exit()

print("Acceso concedido.")

while True:
    
    print("\n--- MENÚ ---1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
    menu_selector = input("Ingresa una opción: ")
    if not menu_selector.isdigit():
        print ("ERROR: Ingrese un número válido.")
        continue
    menu_selector = int(menu_selector)
    if not (1 <= menu_selector <= 4):
        print("ERROR: opción fuera de rango.")
        continue
    if menu_selector == 1:
        print ("Inscripto ")

    elif menu_selector == 2:
        nueva_clave = input("Ingrese su nueva clave: ")
        confirmacion = input("Confirme su nueva clave: ")
        if nueva_clave != confirmacion:
            print("ERROR: Clave no coincide.")
        elif len(nueva_clave) < 6:
            print("ERROR: mínimo 6 caracteres.")
        else:
            clave_correcta = nueva_clave
            print("Clave modificada con éxito.")
    
    elif menu_selector == 3:
        frases = ["Seguí intentando, vas por buen camino.","Cada error es una oportunidad para aprender.","No te rindas, el código sale.","Hoy cuesta, mañana es automático.","Un bug más, un paso menos."]
        print(random.choice(frases))
    elif menu_selector == 4:
        break
print ("\nFINAL DEL PROGRAMA. Chau")
