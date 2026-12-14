# Programa para contar números pares e impares en una lista

numeros = []
pares = 0
impares = 0

print("Ingresa 10 números enteros:")

# Pedimos los 10 números y los guardamos en la lista
for i in range(10):
  num = int(input(f"Ingresa el número {i + 1}: "))
  numeros.append(num)

# Recorremos la lista para revisar cada número
for n in numeros:
  if n % 2 == 0:
    pares = pares + 1
  else:
    impares = impares + 1

# Mostramos los resultados
print("\nLos números que ingresaste fueron:", numeros)
print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)