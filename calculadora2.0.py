def calculadora(operador):
    if operador == 1:
     resultado1 = 2 + 2
     return resultado1
    elif operador ==2:
      resultado2 = 4 - 2
      return resultado2
    elif operador == 3:
      resultado3 = 2 * 3
      return resultado3
    elif operador == 4:
      resultado4 = 8 / 2
      return resultado4
    elif operador == 5:
      resultado5 = 2**4
      return resultado5
    elif operador == 6:
      resultado6 = 10 % 3
      return resultado6
    elif operador >= 7:
      resultado7 = 5//2
      return resultado7
    else:
      return "opcion no valida"
operador = int(input("elija una operador matemático: 1 = suma, 2 = resta, 3 = multiplicacion, 4 division, 5 = potenciación, 6 = modular, 7 = division entera: "))
print(calculadora(operador))