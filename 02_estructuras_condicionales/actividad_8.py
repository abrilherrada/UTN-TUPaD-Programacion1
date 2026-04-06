nombre = input("Ingrese su nombre: ")
opcion = input("""Ingrese una opción:
1. Si quiere su nombre en mayúsculas. Por ejemplo: PEDRO.
2. Si quiere su nombre en minúsculas. Por ejemplo: pedro.
3. Si quiere su nombre con la primera letra mayúscula. Por ejemplo: Pedro.""")

match opcion:
  case "1":
    print(nombre.upper())
  case "2":
    print(nombre.lower())
  case "3":
    print(nombre.title())
  case _:
    print("Opción inválida")