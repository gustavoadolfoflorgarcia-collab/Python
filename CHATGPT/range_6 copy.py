nombre = input("Ingresa tu nombre ")
n = int(input("Cuantas veces quieres repetir tu nombre? "))
for i in range(n):
    print(f"{nombre} {i+1}")