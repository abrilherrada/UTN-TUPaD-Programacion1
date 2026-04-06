edad = int(input("Ingrese su edad: "))

if 0 <= edad < 12:
  print("Es un niño.")
elif 12 <= edad < 18:
  print("Es un adolescente.")
elif 18 <= edad < 30:
  print("Es un adulto joven.")
elif edad >= 30:
  print("Es un adulto.")
else:
  print("Edad inválida.")