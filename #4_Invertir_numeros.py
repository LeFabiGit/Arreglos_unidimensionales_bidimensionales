# Programa para invertir el orden de 6 números en una lista

numeros = []
invertida = []

print("Ingresa 6 números enteros:")

# Guardamos los 6 números en la lista original
for i in range(6):
  num = int(input(f"Número {i + 1}: "))
  numeros.append(num)

# Recorremos la lista desde la última posición (5) hasta la primera (0)
for i in range(5, -1, -1):
  invertida.append(numeros[i])

# Mostramos los resultados
print("\nLista original:", numeros)
print("Lista invertida:", invertida)