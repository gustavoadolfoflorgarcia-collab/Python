nombre = input("Ingresa tu nombre: ")
comienzo = int(input("Desde que numero quieres comenzar: "))
fin = int(input("Hasta que numero quieres llegar: "))
salto = int(input("De cuanto en cuanto quieres avanzar: "))
for i in range(comienzo, fin, salto):
    print(f"Repeticion {i} {nombre}")

    