proveedor = input("Cual es tu empresa de internet: ")
velocidad= int(input("Cual es la velocidad del internet: "))
if velocidad >= 100:
    print(f"Tu proveedor {proveedor} tiene excelente señal.")
elif velocidad >= 50:
    print(f"Tu proveedor {proveedor} tiene buena señal.")
elif velocidad >= 20:
    print(f"Tu proveedor {proveedor} tiene regular señal.")
elif velocidad < 20:
    print(f"Tu proveedor {proveedor} tiene mala señal.")
print(f"Tu proveedor  {proveedor} ha sido clasidicado correctamente")

