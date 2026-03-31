# EJERCICIO 1

#Pedir nombre de cliente validando que sólo sean caracteres alfabéticos

nombre_cliente = input("Ingrese el nombre del cliente: ").strip()
while not nombre_cliente.isalpha(): #Con esto se corrobora que no esté vacío y tenga solo letras
    print("Error: nombre no válido.")
    nombre_cliente = input("Ingrese el nombre del cliente: ").strip()

#Pedir cantidad de productos y validar que sea mayor a cero.

cantidad_productos = input("Ingrese la cantidad de productos a comprar: ").strip()
while not cantidad_productos.isdigit() or cantidad_productos == '0':
    print("Error: ingrese un número mayor a cero")
    cantidad_productos = input("Ingrese la cantidad de productos a comprar: ").strip()

#Por cada producto, se pregunta precio y si tiene descuento

total = 0
total_descuento = 0.0
for i in range(int(cantidad_productos)):
    precio_str = input(f"Precio de producto {i+1}: $").strip()
    while not precio_str.isdigit() or precio_str == '0':
        print("Error: el precio debe ser un número mayor a cero")
        precio_str = input(f"Precio de producto {i+1}: $").strip()


    descuento = input("Tiene descuento? (S/N): ").lower().strip()
    while descuento != "s" and descuento != "n":
        print("Error: ingrese S para si, o N para no")
        descuento = input("Tiene descuento? (S/N): ").lower().strip()
    
    total += int(precio_str)
    if descuento == "s":
        total_descuento += int(precio_str) * 0.10


print(f"El total sin descuento es ${total}")
print(f"El total con descuentos es ${total - total_descuento}")
print(f"El ahorro es de ${total_descuento}")        
print(f"El precio promedio por producto es de ${(total - total_descuento) / int(cantidad_productos):.2f}")



# EJERCICIO 2

#Credenciales fijas
usuario_correcto = "alumno"
clave_correcta = "python123"

#Pedir usuario y clave
intentos = 1
usuario = input(f"Intento {intentos}/3 - Usuario: ")
clave = input("Ingrese su contraseña: ")

while (usuario != usuario_correcto or clave != clave_correcta) and intentos != 3:
    print("Error: credenciales inválidas")
    print("")
    usuario = input(f"Intento {intentos}/3 - Usuario: ")
    clave = input("Ingrese su contraseña: ")
    intentos += 1

if usuario == usuario_correcto and clave == clave_correcta:
    print("Acceso concedido")
    print("")
else:
    print("Cuenta bloqueada.") 

if usuario == usuario_correcto and clave == clave_correcta:
    print("1) Estado    2) Cambiar clave    3) Mensaje  4) Salir")
    opcion = input("Ingrese una opción: ").strip()
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
        if not opcion.isdigit():
            print("Error: ingrese un número válido")
        else:
            print("Error: opción fuera de rango")
        opcion = input("Ingrese una opción: ").strip()

    while opcion != '4':
        if opcion == '1':
            print("Inscripto")
        elif opcion == '2':
            nueva_clave = input("Ingrese la nueva contraseña (debe tener mínimo 6 caracteres): ")
            if len(nueva_clave) >= 6:
                confirmacion_clave = input("Confirme la nueva contraseña: ")
                if nueva_clave == confirmacion_clave:
                    print("Clave modificada con éxito")
                else:
                    print("Error: las claves no coinciden")
            else:
                print("Error: mínimo 6 caracteres")
        elif opcion == '3':
            print("Sin constancia no hay progreso, y sin progreso no hay éxito")
        
        print("1) Estado    2) Cambiar clave    3) Mensaje  4) Salir")
        opcion = input("Ingrese una opción: ").strip()
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
            if not opcion.isdigit():
                print("Error: ingrese un número válido")
            else:
                print("Error: opción fuera de rango")
            opcion = input("Ingrese una opción: ").strip()


# EJERCICIO 3

# Pedir nombre del operador y validar que sean solo letras
nombre = input("Nombre del operador: ")
while not nombre.isalpha():
    print("Error: nombre inválido.")
    nombre = input("Nombre del operador: ")

# Menu
print("1. Reservar turno\n"
    "2. Cancelar turno (por nombre)\n"
    "3. Ver agenda del día\n"
    "4. Ver resumen general\n"
    "5. Cerrar sistema")
opcion = input("Elige la opción: ")


# Validación: si opción es 0, o mayor a 5, o es letra/simbolo, entra al while
while not opcion.isdigit() or (int(opcion) == 0 or int(opcion) > 5): 
    print("Error: ingrese un opción válida")
    opcion = input("Elige la opción: ")

#Variables para turnos inicializadas en blanco
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

while opcion != '5':
    
    if opcion == '1': # Opcion RESERVAR TURNO. Se carga según disponibilidad
        
        opcion_dia = input("Elegir día: 1. Lunes, 2. Martes: ")
        while not opcion_dia.isdigit() or (1 < int(opcion_dia) > 2):
            print("Error: ingrese un valor válido")
            opcion_dia = input("Elegir día: 1. Lunes, 2. Martes: ")
        
        nombre_paciente = input("Nombre de paciente: ")
        while not nombre_paciente.isalpha():
            print("Error: ingrese un nombre válido")
            nombre_paciente = input("Nombre de paciente: ")
        if opcion_dia == '1':
            if nombre_paciente != lunes1 and nombre_paciente != lunes2 and nombre_paciente != lunes3 and nombre_paciente != lunes4:
                if lunes1 == "":
                    lunes1 = nombre_paciente
                elif lunes2 == "":
                    lunes2 = nombre_paciente
                elif lunes3 == "":
                    lunes3 = nombre_paciente
                elif lunes4 == "":
                    lunes4 = nombre_paciente
                else:
                    print("No hay turnos disponibles para este día")
            else:
                print("El nombre ya se encuentra registrado para este día")
        else:
            if nombre_paciente != martes1 and nombre_paciente != martes2:
                if martes1 == "":
                    martes1 = nombre_paciente
                elif martes2 == "":
                    martes2 = nombre_paciente
                elif martes3 == "":
                    martes3 = nombre_paciente
                else:
                    print("No hay turnos disponibles para este día")
            else:
                print("El nombre ya se encuentra registrado para este día")
    
    # Opcion CANCELAR TURNO
    elif opcion == '2':
        opcion_dia = input("Elegir día: 1. Lunes, 2. Martes: ") #Elegir entre LUNES y MARTES y validar
        while not opcion_dia.isdigit():
            print("Error: ingrese un número")
            opcion_dia = input("Elegir día: 1. Lunes, 2. Martes: ")
        
        nombre_paciente = input("Nombre de paciente: ") # Ingresar nombre paciente y validar
        while not nombre_paciente.isalpha():
            print("Error: ingrese un nombre válido")
            nombre_paciente = input("Nombre de paciente: ")
        
        if opcion_dia == '1':
            if lunes1 == nombre_paciente:
                lunes1 = ""
                print("Turno cancelado")
            elif lunes2 == nombre_paciente:
                lunes2 = ""
                print("Turno cancelado")
            elif lunes3 == nombre_paciente:
                lunes3 = ""
                print("Turno cancelado")
            elif lunes4 == nombre_paciente:
                lunes4 = ""
                print("Turno cancelado")
            else:
                print("Nombre no encontrado.")
        
        else:
            if martes1 == nombre_paciente:
                martes1 = ""
                print("Turno cancelado")
            elif martes2 == nombre_paciente:
                martes2 = ""
                print("Turno cancelado")
            elif martes3 == nombre_paciente:
                martes3 = ""
                print("Turno cancelado")
            else:
                print("Nombre no encontrado.")

    #Opción 3 para VER AGENDA DEL DÍA
    elif opcion == '3':
        opcion_dia = input("Ingrese día a consultar: 1. Lunes - 2. Martes ")
        while not opcion_dia.isdigit():
            print("Error: ingrese un número")
            opcion_dia = input("Ingrese día a consultar: 1. Lunes - 2. Martes ")
        if opcion_dia == '1':
            if lunes1 == "":
                print("Turno 1: vacío")
            else:
                print(f"Turno 1: {lunes1}")
            if lunes2 == "":
                print("Turno 2: libre")
            else:
                print(f"Turno 2: {lunes2}")
            if lunes3 == "":
                print("Turno 3: libre")
            else:
                print(f"Turno 3: {lunes3}")
            if lunes4 == "":
                print("Turno 4: libre")
            else:
                print(f"Turno 4: {lunes4}")
        else:
            if martes1 == "":
                print("Turno 1: vacío")
            else:
                print(f"Turno 1: {martes1}")
            if martes2 == "":
                print("Turno 2: libre")
            else:
                print(f"Turno 2: {martes2}")
            if martes3 == "":
                print("Turno 3: libre")
            else:
                print(f"Turno 3: {martes3}")
    
    # Opción para ver RESUMEN GENERAL
    elif opcion == '4':
        cont_lunes = 0
        cont_martes = 0
        print("Resumen General")
        print("Lunes:")
        if lunes1 == "":
            print("Turno 1 - Libre")
        else:
            print("Turno 1 - Ocupado")
            cont_lunes += 1
        if lunes2 == "":
            print("Turno 2 - Libre")
        else:
            print("Turno 2 - Ocupado")
            cont_lunes += 1
        if lunes3 == "":
            print("Turno 3 - Libre")
        else:
            print("Turno 3 - Ocupado")
            cont_lunes += 1
        if lunes4 == "":
            print("Turno 4 - Libre")
        else:
            print("Turno 4 - Ocupado")
            cont_lunes += 1
        
        print("Martes:")
        if martes1 == "":
            print("Turno 1 - Libre")
        else:
            print("Turno 1 - Ocupado")
            cont_martes += 1
        if martes2 == "":
            print("Turno 2 - Libre")
        else:
            print("Turno 2 - Ocupado")
            cont_martes += 1
        if martes3 == "":
            print("Turno 3 - Libre")
        else:
            print("Turno 3 - Ocupado")
            cont_martes += 1
        
        if cont_lunes == cont_martes:
            print("Ambos días tienen la misma cantidad de turnos")
        elif cont_lunes > cont_martes:
            print("El lunes es el día con más turnos")
        else:
            print("El martes es el día con más turnos")
    
    # Menu para cumplir el loop
    print("1. Reservar turno\n"
          "2. Cancelar turno (por nombre)\n"
          "3. Ver agenda del día\n"
          "4. Ver resumen general\n"
          "5. Cerrar sistema")
    opcion = input("Elige la opción: ")

    # Verificación
    while not opcion.isdigit() or (int(opcion) == 0 or int(opcion) > 5): 
        print("Error: ingrese un opción válida")
        opcion = input("Elige la opción: ")



# EJERCICIO 4
# Abrir bóveda con 3 cerraduras. Se deben abrir antes de quedarse sin energía y tiempo.

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contador_forzar = 0
bloqueo = False

# Solicitar nombre y validar
nombre_agente = input("Nombre del agente: ")
while not nombre_agente.isalpha():
    print("Error: el nombre debe contener sólo letras.")
    nombre_agente = input("Nombre del agente: ")

# Bucle principal
while (energia > 0) and (tiempo > 0) and (cerraduras_abiertas < 3) and (not bloqueo):
    
    # Menu y validación
    print("1. Forzar cerradura (costo: -20 energía, -2 tiempo)")
    print("2. Hackear panel (costo: -10 energía, -3 tiempo)")
    print("3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)")
    opcion = input("Elija una opción: ")
    while not opcion.isdigit() or (int(opcion) == 0) or (int(opcion) > 3):
        print("Error: ingrese una opción válida")
        opcion = input("Elija una opción: ")
    
    if opcion == '1': # Forzar cerradura
        if contador_forzar == 2:
            print("Se activa la alarma. La cerradura se trabó")
            alarma = True
            energia -= 20
            tiempo -= 2
        
        elif not alarma and energia >= 40: # Si no hay alarma, abre cerradura
            cerraduras_abiertas += 1
            contador_forzar += 1
            print("Se ha abierto una cerradura!")
            energia -= 20
            tiempo -= 2
        
        elif alarma: #Si hay alarma
            energia -= 20
            tiempo -= 2
            print("La alarma está activa. No se puede abrir cerradura")

        elif energia < 40: #Si energía es menor a 40, hay riesgo de alarma
            print("Hay riesgo de alarma!")
            numero = input("Elija un número del 1 al 3: ")
            while not numero.isdigit() or (int(numero) < 1) or (int(numero) > 3):
                print("Error: ingrese un número válido")
                numero = input("Elija un número del 1 al 3: ")
            
            if numero == '3': #Si el número elegido es 3, se activa la alarma
                alarma = True
                print("La alarma se ha activado")
            else:
                energia -= 20
                tiempo -= 2
                cerraduras_abiertas += 1
                contador_forzar += 1
                print("Se ha abierto una cerradura!")
        

    elif opcion == '2': # Hackear panel
        for i in range(4):
            codigo_parcial += 'A'
            print(codigo_parcial)
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas += 1
            print("Se ha abierto una cerradura!")
        contador_forzar = 0
        energia -= 10
        tiempo -= 3
    
    else: #opción = 3: Descansar
        if alarma:
            energia += 5
            tiempo -= 1
        else:
            energia += 15
            tiempo -= 1
        if energia > 100:
            energia = 100
        contador_forzar = 0
    
    print(f"Energia: {energia} - Tiempo: {tiempo}")
    print(f"Alarma: {alarma} - Cerraduras abiertas: {cerraduras_abiertas}")
    print("")
    
    if alarma and tiempo <= 3: #Bloqueo por alarma, derrota instantánea
        bloqueo = True
        print("Has perdido, el sistema se bloqueó")

#Sale del bucle principal, averiguar causa (Victoria o Derrota)
if energia <= 0:
    if cerraduras_abiertas == 3:
        print("Has abierto las 3 cerraduras, pero...")
    print("Has perdido, te quedaste sin energía")
elif tiempo <= 0:
    if cerraduras_abiertas == 3:
        print("Has abierto las 3 cerraduras, pero...")
    print("Has perdido, te quedaste sin tiempo")
elif cerraduras_abiertas == 3: print("Felicitaciones! Has abierto las 3 cerraduras!!")



# EJERCICIO 5

print("--- BIENVENIDO/A A LA ARENA ---")

#Ingresar y validar nombre del jugador
nombre = input("Nombre del gladiador: ")
while not nombre.isalpha():
    print("Error: sólo se permiten letras")
    nombre = input("Nombre del gladiador: ")

# Variables iniciales
vida_gladiador = 100
vida_enemigo = 100
pociones = 3
daño_pesado = 15
daño_enemigo = 12
turno_gladiador = True

#Bucle principal

print("")
print("=== INICIO DEL COMBATE ===")
while vida_gladiador > 0 and vida_enemigo > 0:
    if turno_gladiador:
        print(f"{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("Elige accion:")
        print("1. Ataque pesado")
        print("2. Ráfaga veloz")
        print("3. Curar")
        # Se elige opción y se valida
        opcion = input("Opción: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ")
    
        if opcion == '1':
            if vida_enemigo < 20:
                vida_enemigo -= daño_pesado * 1.5
                print(f">> Atacaste al enemigo por {daño_pesado * 1.5} puntos de daño!")
            else:
                vida_enemigo -= daño_pesado
                print(f">> Atacaste al enemigo por {daño_pesado} puntos de daño!")
    
        elif opcion == '2':
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                print("> Golpe conectado por 5 de daño")
                vida_enemigo -= 5
    
        elif opcion == '3':
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
            else:
                print("No quedan pociones")
        turno_gladiador = False
    
    else:
        vida_gladiador -= daño_enemigo
        print(f">> ¡El enemigo te atacó por {daño_enemigo} puntos de daño!")
        print("")
        turno_gladiador = True
        if vida_gladiador > 0:
            print("=== NUEVO TURNO ===")

# Se evalúa quién perdió
if vida_gladiador > 0: print(f"¡VICTORI! {nombre} a ganado la batalla")
else: print("DERROTA. Has caído en combate")
