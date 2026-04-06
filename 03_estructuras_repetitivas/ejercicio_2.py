MENU = """
  Elija una opción:
    1. Ver estado de inscripción
    2. Cambiar clave
    3. Mostrar mensaje
    4. Salir
  Opción: """

usuario = "alumno"
clave = "python123"
intentos = 3
acceso_concedido = False

for i in range(intentos):
  print(f"Intento {i + 1}/{intentos}")
  entrada_usuario = input("Usuario: ")
  entrada_clave = input("Clave: ")

  if entrada_usuario == usuario and entrada_clave == clave:
    acceso_concedido = True
    break
  else:
    print("Error: credenciales inválidas.")

if acceso_concedido:
  print("Acceso concedido.")

  opcion = None

  while opcion != 4:
    opcion = input(MENU)

    while not opcion.isdigit() or int(opcion) not in (1, 2, 3, 4):
      if not opcion.isdigit():
        print("Error: ingrese un número válido.")
      else:
        print("Error: opción fuera de rango.")
      opcion = input("Opción: ")
    
    opcion = int(opcion)
    
    match opcion:
      case 1:
        print("Inscripto")

      case 2:
        nueva_clave = input("Ingrese la nueva clave: ")

        while len(nueva_clave) < 6:
          print("La clave debe tener al menos 6 caracteres.")
          nueva_clave = input("Ingrese la nueva clave: ")

        confirmacion = input("Confirme la nueva clave: ")

        while nueva_clave != confirmacion:
          print("Las claves no coinciden.")
          confirmacion = input("Confirme la nueva clave: ")

        clave = nueva_clave
        print("Clave cambiada correctamente.")

      case 3:
        print('"El pesimista ve la dificultad en cada oportunidad. El optimista ve la oportunidad en cada dificultad." — Winston Churchill.')

      case 4:
        print("Saliendo...")

  print("Sesión finalizada.")

else:
  print("Cuenta bloqueada.")