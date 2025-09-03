def verificar(edad):
    if edad == 0:
     return "es un bebe"
    elif edad ==14:
      return "tiene derecho a palomitas"
    elif edad < 18:
      return "es menor de edad"
    elif edad >= 18:
      return "es mayor de edad"
edad = int(input("ingrese su edad: "))
print(verificar(edad))