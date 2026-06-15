#Manipulacion de tipos de Datos numericos
x = (1)
y = ( 2.1)
z = (2j)

print(type (x))
print(type (y))
print(type (z))

y_entero = (int(y))
print(y_entero) # de float a int, trunca el siguiente digito
print(type(y_entero))

x_float = (float(x))
print (x_float) # le adiciona un punto cero a la derecha, para volverlo flotante
print (type(x_float))

entero = 5
flotante = 5.5

entero_complejo = complex(entero)
flotante_complejo = complex(flotante)

print(entero_complejo)
print(type(entero_complejo))
print(flotante_complejo)
print(type(flotante_complejo))

#//Numeros aleatorios//
import random

print(random.randrange(1,10)) #Tener presente que el randon es de 0 a 9//

# La función randint y randrange son parte del módulo random en Python, pero tienen diferencias clave.

# randint(a, b): genera un número entero aleatorio entre a y b, incluyendo ambos extremos. Por ejemplo, randint(1, 10) puede devolver cualquier número desde 1 hasta 10.
# randrange(start, stop[, step]): genera un número entero aleatorio entre start y stop, pero stop no está incluido. También puedes especificar un step para definir un intervalo. Por ejemplo, randrange(1, 10, 2) devolverá un número impar entre 1 y 9.
# ambas funciones son útiles dependiendo de cómo necesites restringir la aleatoriedad en tu código.
