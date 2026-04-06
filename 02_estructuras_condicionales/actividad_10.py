HEMISFERIOS = ["norte", "sur"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

hemisferio = input("Ingrese el hemisferio en el que se encuentra (norte/sur): ").lower()
mes = input("Ingrese el mes actual: ").lower()
dia = input("Ingrese el día actual: ")

if hemisferio not in HEMISFERIOS:
  print("El hemisferio ingresado no es válido.")
elif mes not in MESES:
  print("El mes ingresado no es válido.")
elif not dia.isdigit():
  print("El día ingresado no es válido.")
else:
  dia = int(dia)
  if dia < 1 or dia > 31:
    print("El día ingresado no es válido.")
  elif (dia >= 21 and mes == MESES[11]) or mes in MESES[0:2] or (dia <= 20 and mes == MESES[2]):
    if hemisferio == HEMISFERIOS[0]:
      print("Invierno")
    elif hemisferio == HEMISFERIOS[1]:
      print("Verano")
  elif (dia >= 21 and mes == MESES[2]) or mes in MESES[3:5] or (dia <= 20 and mes == MESES[5]):
    if hemisferio == HEMISFERIOS[0]:
      print("Primavera")
    elif hemisferio == HEMISFERIOS[1]:
      print("Otoño")
  elif (dia >= 21 and mes == MESES[5]) or mes in MESES[6:8] or (dia <= 20 and mes == MESES[8]):
    if hemisferio == HEMISFERIOS[0]:
      print("Verano")
    elif hemisferio == HEMISFERIOS[1]:
      print("Invierno")
  elif (dia >= 21 and mes == MESES[8]) or mes in MESES[9:11] or (dia <= 20 and mes == MESES[11]):
    if hemisferio == HEMISFERIOS[0]:
      print("Otoño")
    elif hemisferio == HEMISFERIOS[1]:
      print("Primavera")
