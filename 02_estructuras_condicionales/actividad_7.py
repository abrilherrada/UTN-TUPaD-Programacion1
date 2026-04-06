frase = input("Ingrese una palabra o frase: ")
vocales = "aeiouAEIOU"

if frase[-1] in vocales:
  frase += "!"
  
print(frase)