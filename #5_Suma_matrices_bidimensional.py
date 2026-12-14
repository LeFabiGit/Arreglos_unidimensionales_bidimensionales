# Programa para sumar dos matrices de 2x2

matriz1 = []
matriz2 = []
suma_matriz = []

# Pedimos los datos de la primera matriz
print("Ingresa los números para la Matriz 1 (2x2):")
for i in range(2):
  fila = []
  for j in range(2):
    num = int(input(f"Fila {i + 1}, Columna {j + 1}: "))
    fila.append(num)
  matriz1.append(fila)

# Pedimos los datos de la segunda matriz
print("\nIngresa los números para la Matriz 2 (2x2):")
for i in range(2):
  fila = []
  for j in range(2):
    num = int(input(f"Fila {i + 1}, Columna {j + 1}: "))
    fila.append(num)
  matriz2.append(fila)

# Sumamos las dos matrices posición por posición
for i in range(2):
  fila_suma = []
  for j in range(2):
    resultado = matriz1[i][j] + matriz2[i][j]
    fila_suma.append(resultado)
  suma_matriz.append(fila_suma)

# Mostramos el resultado en forma de tabla
print("\nLa matriz resultante de la suma es:")
for fila in suma_matriz:
  print(fila)