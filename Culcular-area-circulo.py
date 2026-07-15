import math 

#Paso 1 : Solicitar al usuario que ingrese el radio del circulo

radio = float(input("Ingrese el radio del círculo: "))

#Paso 2 : Calcular el area de un circulo utilizando la formula area = π * radio^2

area = math.pi * (radio**2)

#Paso 3 : Mostrar al usuario el area calculada

print("El área del círculo con radio", radio, "es:", area)