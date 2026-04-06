MENU = """
  Elija una opción:
    1. Reservar turno
    2. Cancelar turno
    3. Ver agenda del día
    4. Ver resumen general
    5. Cerrar sistema
  Opción: """
MENU_DIA = """
  Ingrese el día:
    1. Lunes
    2. Martes
  Opción: """

lunes_1 = ""
lunes_2 = ""
lunes_3 = ""
lunes_4 = ""
martes_1 = ""
martes_2 = ""
martes_3 = ""

nombre_operador = input("Ingrese su nombre: ").strip().title()

while not nombre_operador.isalpha():
    print("Nombre inválido. Por favor, ingrese solo letras.")
    nombre_operador = input("Ingrese su nombre: ").strip().title()

print(f"¡Hola, {nombre_operador}!")

opcion = None

while opcion != 5:
  opcion = input(MENU)

  while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
    print("Opción inválida. Por favor, ingrese un número válido.")
    opcion = input("Opción: ")

  opcion = int(opcion)

  match opcion:
    case 1:
      dia = input(MENU_DIA)

      while not dia.isdigit() or int(dia) != 1 and int(dia) != 2:
        print("Opción inválida. Por favor, ingrese un número válido.")
        dia = input("Opción: ")

      dia = int(dia)

      nombre_paciente = input("Ingrese el nombre del paciente: ").strip().title()

      while not nombre_paciente.isalpha():
        print("Nombre inválido. Por favor, ingrese solo letras.")
        nombre_paciente = input("Ingrese el nombre del paciente: ").strip().title()
      
      if dia == 1:
        t1 = lunes_1
        t2 = lunes_2
        t3 = lunes_3
        t4 = lunes_4
      else:
        t1 = martes_1
        t2 = martes_2
        t3 = martes_3
        t4 = None

      if nombre_paciente != t1 and nombre_paciente != t2 and nombre_paciente != t3 and (nombre_paciente != t4 if t4 is not None else True):
        if t1 == "":
          t1 = nombre_paciente
          print(f"Turno reservado para {nombre_paciente}.")
        elif t2 == "":
          t2 = nombre_paciente
          print(f"Turno reservado para {nombre_paciente}.")
        elif t3 == "":
          t3 = nombre_paciente
          print(f"Turno reservado para {nombre_paciente}.")
        elif t4 is not None and t4 == "":
          t4 = nombre_paciente
          print(f"Turno reservado para {nombre_paciente}.")
        else:
          print("No hay turnos disponibles.")
      else:
        print("El paciente ya tiene un turno el día seleccionado.")
      
      if dia == 1:
        lunes_1 = t1
        lunes_2 = t2
        lunes_3 = t3
        lunes_4 = t4
      else:
        martes_1 = t1
        martes_2 = t2
        martes_3 = t3

    case 2:
      dia = input(MENU_DIA)

      while not dia.isdigit() or int(dia) != 1 and int(dia) != 2:
        print("Opción inválida. Por favor, ingrese un número válido.")
        dia = input("Opción: ")

      dia = int(dia)

      nombre_paciente = input("Ingrese el nombre del paciente: ").strip().title()

      while not nombre_paciente.isalpha():
        print("Nombre inválido. Por favor, ingrese solo letras.")
        nombre_paciente = input("Ingrese el nombre del paciente: ").strip().title()

      if dia == 1:
        t1 = lunes_1
        t2 = lunes_2
        t3 = lunes_3
        t4 = lunes_4
      else:
        t1 = martes_1
        t2 = martes_2
        t3 = martes_3
        t4 = None
      
      if nombre_paciente == t1:
        t1 = ""
        print(f"Turno cancelado para {nombre_paciente}.")
      elif nombre_paciente == t2:
        t2 = ""
        print(f"Turno cancelado para {nombre_paciente}.")
      elif nombre_paciente == t3:
        t3 = ""
        print(f"Turno cancelado para {nombre_paciente}.")
      elif t4 is not None and nombre_paciente == t4:
        t4 = ""
        print(f"Turno cancelado para {nombre_paciente}.")
      else:
        print("El paciente no tiene un turno el día seleccionado.")
      
      if dia == 1:
        lunes_1 = t1
        lunes_2 = t2
        lunes_3 = t3
        lunes_4 = t4
      else:
        martes_1 = t1
        martes_2 = t2
        martes_3 = t3

    case 3:
      dia = input(MENU_DIA)

      while not dia.isdigit() or int(dia) != 1 and int(dia) != 2:
        print("Opción inválida. Por favor, ingrese un número válido.")
        dia = input("Opción: ")

      dia = int(dia)
      
      if dia == 1:
        print(f"""
        Turnos del lunes:
          1. {"(libre)" if lunes_1 == "" else lunes_1}
          2. {"(libre)" if lunes_2 == "" else lunes_2}
          3. {"(libre)" if lunes_3 == "" else lunes_3}
          4. {"(libre)" if lunes_4 == "" else lunes_4}""")
      else:
        print(f"""
        Turnos del martes:
          1. {"(libre)" if martes_1 == "" else martes_1}
          2. {"(libre)" if martes_2 == "" else martes_2}
          3. {"(libre)" if martes_3 == "" else martes_3}""")

    case 4:
      turnos_ocupados_lunes = (lunes_1 != "") + (lunes_2 != "") + (lunes_3 != "") + (lunes_4 != "")
      turnos_ocupados_martes = (martes_1 != "") + (martes_2 != "") + (martes_3 != "")
      turnos_libres_lunes = 4 - turnos_ocupados_lunes
      turnos_libres_martes = 3 - turnos_ocupados_martes

      if turnos_ocupados_lunes > turnos_ocupados_martes:
        dia_mas_ocupado = "lunes"
      elif turnos_ocupados_martes > turnos_ocupados_lunes:
        dia_mas_ocupado = "martes"
      else:
        dia_mas_ocupado = "lunes y martes"

      print(f"Turnos ocupados del lunes: {turnos_ocupados_lunes}")
      print(f"Turnos libres del lunes: {turnos_libres_lunes}")
      print(f"Turnos ocupados del martes: {turnos_ocupados_martes}")
      print(f"Turnos libres del martes: {turnos_libres_martes}")
      print(f"El día con más turnos ocupados es: {dia_mas_ocupado}")

    case 5:
      print("Saliendo del sistema...")

print("Gracias por usar el sistema de gestión de turnos.")