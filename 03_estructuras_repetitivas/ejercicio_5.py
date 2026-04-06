import time

MENU = """
  Elige una opción:
    1. Ataque pesado
    2. Ráfaga veloz
    3. Curación
  Opción: """

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
curacion = 30
dano_base_gladiador = 15
dano_rafaga_gladiador = 5
dano_base_enemigo = 12
turno_gladiador = True

multiplicador_golpe_critico = 1.5

print("--- BIENVENIDO A LA ARENA ---")
print("¿Podrás vencer a tu oponente?")

nombre_gladiador = input("Nombre del gladiador: ").strip().title()

while not nombre_gladiador.isalpha():
  print("Error: solo se permiten letras.")
  nombre_gladiador = input("Nombre del gladiador: ").strip().title()

print(f"¡Buena suerte, {nombre_gladiador}!")
print("\n--- INICIO DEL COMBATE ---")

while vida_gladiador > 0 and vida_enemigo > 0:
  if turno_gladiador:
    print("\n--- TURNO GLADIADOR ---")
    print(f"{nombre_gladiador}: {vida_gladiador} HP")
    print(f"Enemigo: {vida_enemigo} HP")
    print(f"Pociones: {pociones}")

    opcion = input(MENU)
    
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
      print("Error: ingresa un número entre 1 y 3.")
      opcion = input("Opción: ")
      
    opcion = int(opcion)

    match opcion:
      case 1:
        if vida_enemigo < 20:
          dano_final = dano_base_gladiador * multiplicador_golpe_critico
          print("¡Golpe crítico!")
        else:
          dano_final = dano_base_gladiador

        vida_enemigo -= dano_final
        print(f"¡Atacaste al enemigo por {dano_final} puntos de daño!")

      case 2:
        print("¡Inicias una ráfaga de golpes!")

        for i in range(3):
          vida_enemigo -= dano_rafaga_gladiador
          print(f"Golpe conectado por {dano_rafaga_gladiador} puntos de daño.")
          if i < 2:
            time.sleep(0.5)

      case 3:
        if pociones > 0:
          if vida_gladiador + curacion <= 100:
            vida_gladiador += curacion
            pociones -= 1
            print(f"Bebiste una poción y recuperaste {curacion} puntos de vida.")
          else:
            exceso = vida_gladiador + curacion - 100
            vida_gladiador = 100
            pociones -= 1
            print(f"Bebiste una poción y recuperaste {curacion - exceso} puntos de vida.")
        else:
          print("¡No quedan pociones!")

    turno_gladiador = False
    time.sleep(1)

  else:
    print("\n--- TURNO ENEMIGO ---")

    vida_gladiador -= dano_base_enemigo

    print(f"¡El enemigo te atacó por {dano_base_enemigo} puntos de daño!")

    turno_gladiador = True
    time.sleep(1)

if vida_gladiador > 0:
  print("\n--- VICTORIA ---")
  print(f"El gladiador {nombre_gladiador} ha ganado la batalla.")
else:
  print("\n--- DERROTA ---")
  print("Has caído en combate.")