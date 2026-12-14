# Programa para encontrar el número mayor y menor en una lista

numeros = []

print("Ingresa 8 números enteros:")

# Guardamos los 8 números en la lista
for i in range(8):
  num = int(input(f"Número {i + 1}: "))
  numeros.append(num)

# Tomamos el primer número de la lista como referencia inicial
mayor = numeros[0]
menor = numeros[0]

# Recorremos la lista para ir comparando
for n in numeros:
  if n > mayor:
    mayor = n
  if n < menor:
    menor = n

# Mostramos los resultados
print("\nLos números que ingresaste son:", numeros)
print("El número mayor es:", mayor)
print("El número menor es:", menor)