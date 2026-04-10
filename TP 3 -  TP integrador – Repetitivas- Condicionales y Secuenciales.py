#1 Ejercicio 1— “Caja del Kiosco”
print("--- Ejercicio 1: Caja del Kiosco ---")

nombre = input("Ingrese nombre del cliente: ")
while not nombre.isalpha() or nombre == "":
    print("Error: El nombre debe contener solo letras y no estar vacío.")
    nombre = input("Ingrese nombre del cliente: ")

cant_prod_str = input("Cantidad de productos: ")
while not cant_prod_str.isdigit() or int(cant_prod_str) <= 0:
    print("Error: Ingrese un número entero mayor a 0.")
    cant_prod_str = input("Cantidad de productos: ")

cant_prod = int(cant_prod_str)
total_sin = 0
total_con = 0

for i in range(1, cant_prod + 1):
    print(f"Producto {i}:")
    
    precio_str = input("  Precio: ")
    while not precio_str.isdigit():
        print("  Error: Ingrese un precio válido.")
        precio_str = input("  Precio: ")
    precio = int(precio_str)
    
    desc_opc = input("  ¿Tiene descuento? (S/N): ").lower()
    while desc_opc != "s" and desc_opc != "n":
        print("  Error: Ingrese S o N.")
        desc_opc = input("  ¿Tiene descuento? (S/N): ").lower()
    
    total_sin += precio
    if desc_opc == "s":
        total_con += precio * 0.90
    else:
        total_con += precio

ahorro = total_sin - total_con
promedio = total_con / cant_prod

print("-" * 20)
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin}")
print(f"Total con descuentos: ${total_con:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#2 Ejercicio 2 — “Acceso al Campus y Menú Seguro”

print("\n--- Ejercicio 2: Acceso al Campus ---")

USUARIO_OK = "alumno"
CLAVE_OK = "python123"
intentos = 0
acceso = False

while intentos < 3 and not acceso:
    intentos += 1
    print(f"Intento {intentos}/3")
    user = input("Usuario: ")
    pw = input("Clave: ")
    
    if user == USUARIO_OK and pw == CLAVE_OK:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")

if not acceso:
    print("Cuenta bloqueada.")
else:
    opcion = ""
    while opcion != "4":
        print("\n1) Ver estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opción: ")
        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif opcion == "1":
            print("Estado: Inscripto")
        elif opcion == "2":
            nueva = input("Nueva clave (mín 6 caracteres): ")
            while len(nueva) < 6:
                print("Error: Muy corta.")
                nueva = input("Nueva clave (mín 6 caracteres): ")
            confirma = input("Confirme clave: ")
            if nueva == confirma:
                CLAVE_OK = nueva
                print("Clave cambiada con éxito.")
            else:
                print("Las claves no coinciden.")
        elif opcion == "3":
            print("¡El éxito es la suma de pequeños esfuerzos repetidos!")
        elif opcion == "4":
            print("Saliendo...")
        else:
            print("Error: opción fuera de rango.")

#3 Ejercicio 3 — Agenda de Turnos con Nombres (sin listas)

print("\n--- Ejercicio 3: Agenda de Turnos ---")

operador = input("Nombre del operador: ")
while not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ")

l1 = l2 = l3 = l4 = ""
m1 = m2 = m3 = ""

opc = ""
while opc != "5":
    print("\n1-Reservar 2-Cancelar 3-Ver Día 4-Resumen 5-Salir")
    opc = input("Elegir: ")
    
    if opc == "1":
        dia = input("Día (1=Lunes, 2=Martes): ")
        nom = input("Paciente: ")
        while not nom.isalpha(): nom = input("Solo letras: ")
        
        if dia == "1":
            if nom in (l1, l2, l3, l4): print("Ya tiene turno.")
            elif l1 == "": l1 = nom
            elif l2 == "": l2 = nom
            elif l3 == "": l3 = nom
            elif l4 == "": l4 = nom
            else: print("Lunes lleno.")
        elif dia == "2":
            if nom in (m1, m2, m3): print("Ya tiene turno.")
            elif m1 == "": m1 = nom
            elif m2 == "": m2 = nom
            elif m3 == "": m3 = nom
            else: print("Martes lleno.")
            
    elif opc == "2":
        dia = input("Día (1=Lunes, 2=Martes): ")
        nom = input("Paciente a cancelar: ")
        if dia == "1":
            if l1 == nom: l1 = ""
            elif l2 == nom: l2 = ""
            elif l3 == nom: l3 = ""
            elif l4 == nom: l4 = ""
            else: print("No encontrado.")
        elif dia == "2":
            if m1 == nom: m1 = ""
            elif m2 == nom: m2 = ""
            elif m3 == nom: m3 = ""
            else: print("No encontrado.")

    elif opc == "3":
        dia = input("Día (1 o 2): ")
        if dia == "1":
            print(f"1: {l1 if l1 else '(libre)'}\n2: {l2 if l2 else '(libre)'}\n3: {l3 if l3 else '(libre)'}\n4: {l4 if l4 else '(libre)'}")
        else:
            print(f"1: {m1 if m1 else '(libre)'}\n2: {m2 if m2 else '(libre)'}\n3: {m3 if m3 else '(libre)'}")

    elif opc == "4":
        occ_l = (l1!="")+(l2!="")+(l3!="")+(l4!="")
        occ_m = (m1!="")+(m2!="")+(m3!="")
        print(f"Lunes: {occ_l}/4 | Martes: {occ_m}/3")
        if occ_l > occ_m: print("Más turnos: Lunes")
        elif occ_m > occ_l: print("Más turnos: Martes")
        else: print("Empate")

#4 Ejercicio 4 — “Escape Room: La Bóveda”

print("\n--- Ejercicio 4: Escape Room ---")

agente = input("Nombre Agente: ")
while not agente.isalpha():
    agente = input("Error. Solo letras: ")

energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
forzar_seguidas = 0

while energia > 0 and tiempo > 0 and cerraduras < 3:
    if alarma and tiempo <= 3:
        print("SISTEMA BLOQUEADO. DERROTA.")
        break
        
    print(f"\nEstado: E:{energia} T:{tiempo} Cerraduras:{cerraduras} Alarma:{alarma}")
    print("1. Forzar 2. Hackear 3. Descansar")
    op = input("Acción: ")
    
    if op == "1":
        forzar_seguidas += 1
        energia -= 20
        tiempo -= 2
        
        if forzar_seguidas >= 3:
            alarma = True
            print("¡La cerradura se trabó! Alarma activada.")
        else:
            riesgo = False
            if energia < 40:
                n = input("Riesgo de alarma! Elegí 1-3: ")
                if n == "3": alarma = True; riesgo = True
            
            if not alarma and not riesgo:
                cerraduras += 1
                print("¡Cerradura abierta!")
                
    elif op == "2":
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3
        print("Hackeando...")
        for i in range(4):
            codigo += "A"
            print(f"Progreso: {codigo}")
        if len(codigo) >= 8 and cerraduras < 3:
            cerraduras += 1
            print("Código descifrado. Cerradura abierta.")
            
    elif op == "3":
        forzar_seguidas = 0
        tiempo -= 1
        recupera = 15
        if alarma: recupera -= 10
        energia += recupera
        if energia > 100: energia = 100
        print(f"Descansaste. Energía actual: {energia}")
    
    if cerraduras == 3:
        print(f"¡VICTORIA! Agente {agente} abrió la bóveda.")
        break

if energia <= 0 or tiempo <= 0:
    print("DERROTA. Te quedaste sin recursos.")

#5 Ejercicio 5 — “Escape Room:"La Arena del Gladiador"

print("\n--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha() or nombre == "":
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

hp_jugador = 100
hp_enemigo = 100
pociones = 3
ataque_pesado = 15
ataque_enemigo = 12

print("=== INICIO DEL COMBATE ===")

while hp_jugador > 0 and hp_enemigo > 0:
    print(f"\n{nombre} (HP: {hp_jugador}) vs Enemigo (HP: {hp_enemigo}) | Pociones: {pociones}")
    print("1. Ataque Pesado\n2. Ráfaga Veloz\n3. Curar")
    
    opcion = input("Opción: ")
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Error: Ingrese un número válido (1, 2 o 3).")
        opcion = input("Opción: ")
        
    # Turno Jugador
    if opcion == "1":
        daño = float(ataque_pesado)
        if hp_enemigo < 20:
            daño = daño * 1.5
            print("¡GOLPE CRÍTICO!")
        hp_enemigo -= int(daño)
        print(f"¡Atacaste por {daño} puntos!")
        
    elif opcion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            hp_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")
            
    elif opcion == "3":
        if pociones > 0:
            hp_jugador += 30
            if hp_jugador > 100: hp_jugador = 100
            pociones -= 1
            print("Te curaste 30 HP.")
        else:
            print("¡No quedan pociones! Perdiste el turno.")

    # Turno Enemigo (si sigue vivo)
    if hp_enemigo > 0:
        hp_jugador -= ataque_enemigo
        print(f">> ¡El enemigo contraataca por {ataque_enemigo} puntos!")

# Fin del juego
if hp_jugador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")
