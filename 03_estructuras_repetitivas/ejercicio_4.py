import random

MENU = """
  Elige una opción:
    1. Forzar cerradura
    2. Hackear panel
    3. Descansar
  Opción: """

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contador_forzar = 0
bloqueado_por_alarma = False

nombre_agente = input("Ingresa tu nombre: ").strip().title()

while not nombre_agente.isalpha():
  print("El nombre debe contener solo letras.")
  nombre_agente = input("Ingresa tu nombre: ").strip().title()

print(f"¡Hola, agente {nombre_agente}!")
print("¿Podrás abrir la bóveda a tiempo?")
print("¡Buena suerte!")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado_por_alarma:
  print("-----------------------------------------------------")
  print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
  print(f"Alarma: {"activada" if alarma else "desactivada"}")
  print(f"Energía disponible: {energia}")
  print(f"Tiempo disponible: {tiempo}", end="\n")

  opcion = input(MENU)

  while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
    print("Opción inválida. Por favor, ingresa un número entre 1 y 3.")
    opcion = input("Opción: ")

  opcion = int(opcion)

  match opcion:
    case 1:
      contador_forzar += 1

      if contador_forzar == 3:
        alarma = True
        print("Intentaste forzar la cerradura demasiadas veces.")
        print("La cerradura se trabó... ¡y se activó la alarma!", end="\n")

      if energia < 40 and not alarma:
        print("Estás cansado. Hay riesgo de que te equivoques y suene la alarma.")
        numero = input("Ingresa un número entre 1 y 3: ")

        while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
          print("Número inválido.")
          numero = input("Ingresa un número entre 1 y 3: ")

        numero = int(numero)

        if numero == 3:
          alarma = True
          print("Cometiste un error al forzar la cerradura ¡y se activó la alarma!", end="\n")
        else:
          print("Te salvaste por poco.", end="\n")

      if not alarma:
        cerraduras_abiertas += 1
        print("¡Lo lograste!")
        print(f"Cerradura {cerraduras_abiertas}/3 abierta.", end="\n")
        

      energia -= 20
      tiempo -= 2
      print("Forzar cerraduras es agotador y consume tiempo...")
      print("-20 de energía")
      print("-2 de tiempo", end="\n")

    case 2:
      contador_forzar = 0

      print("Descifrando el código...")

      for i in range(4):
        codigo_actual = len(codigo_parcial)
        codigo_parcial += random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
        if codigo_actual < 4:
          print(f"¡Descubriste el dígito {i + 1} del código!")
          print(f"Código parcial: {codigo_parcial}", end="\n")
        elif 4 <= codigo_actual < 8:
          print(f"¡Descubriste el dígito {i + 5} del código!")
          print(f"Código parcial: {codigo_parcial}", end="\n")
        else:
          print(f"¡Descubriste el último dígito del código!")
          print(f"Código: {codigo_parcial}", end="\n")

      if len(codigo_parcial) >= 8:
        cerraduras_abiertas += 1
        codigo_parcial = ""
        print("¡Código completo!")
        print(f"Cerradura {cerraduras_abiertas}/3 abierta.", end="\n")

      energia -= 10
      tiempo -= 3
      print("Descifrar códigos es agotador y consume tiempo...")
      print("-10 de energía")
      print("-3 de tiempo", end="\n")

    case 3:
      contador_forzar = 0

      print("Descansando...")
      print("Descansaste y recuperaste energía.")

      if energia + 15 <= 100:
        energia += 15
        print("+15 de energía", end="\n")
      else:
        exceso = energia + 15 - 100
        energia = 100
        print(f"+{15 - exceso} de energía (máximo alcanzado)", end="\n")

      if alarma:
        energia -= 10
        print("La alarma está activa y eso te afectó el descanso.")
        print("-10 de energía", end="\n")

      tiempo -= 1
  
  if alarma and tiempo <= 3:
    bloqueado_por_alarma = True

if cerraduras_abiertas == 3:
  print("VICTORIA: ¡Felicidades! Lograste abrir la bóveda y salir a tiempo.")
elif tiempo <= 0:
  print("DERROTA: No lograste abrir la bóveda a tiempo.")
elif energia <= 0:
  print("DERROTA: Te quedaste sin energía.")
elif bloqueado_por_alarma:
  print("DERROTA: La alarma se activó y ya casi no queda tiempo. El sistema se bloqueó.")