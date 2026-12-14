# Programa para calcular la transpuesta de una matriz 3x3

matriz = []
transpuesta = []

print("Ingresa los 9 números para la matriz de 3x3:")

# Llenamos la matriz original de 3x3
for i in range(3):
  fila = []
  for j in range(3):
    num = int(input(f"Fila {i + 1}, Columna {j + 1}: "))
    fila.append(num)
  matriz.append(fila)

# Calculamos la transpuesta intercambiando filas por columnas
for i in range(3):
  fila_transpuesta = []
  for j in range(3):
    # Tomamos el elemento [j][i] en lugar de [i][j]
    fila_transpuesta.append(matriz[j][i])
  transpuesta.append(fila_transpuesta)

# Mostramos la matriz original
print("\nMatriz original:")
for fila in matriz:
  print(fila)

# Mostramos la matriz transpuesta
print("\nMatriz transpuesta:")
for fila in transpuesta:
  print(fila)