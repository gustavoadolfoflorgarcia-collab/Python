nombre = input("Ingresa tu nombre: ")
edad = int(input(("Ingresa tu edad: ")))
if edad >=65:
    print(f"{nombre}, tienes {edad} años, eres adulto mayor")
elif edad >=18:
    print(f"{nombre}, tienes {edad} años, eres adulto")
else:
    print(f"{nombre}, tienes {edad} años, eres menor de edad")
                
print("Edades confirmadas")