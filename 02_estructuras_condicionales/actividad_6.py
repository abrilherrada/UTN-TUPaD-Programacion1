consumo = int(input("Ingrese su consumo mensual de energía eléctrica en kWh: "))

if 0 <= consumo < 150:
  print("Consumo bajo.")
elif 150 <= consumo <= 300:
  print("Consumo medio.")
elif consumo > 300:
  print("Consumo alto.")
  if consumo > 500:
    print("Considere medidas de ahorro energético.")
else:
  print("Consumo inválido.")