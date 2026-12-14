# Actividad 2: Suma de elementos en un arreglo unidimensional

lista_numeros = []
total = 0

print("--- Suma de 5 números enteros ---")

# Ciclo para pedir y guardar los 5 datos
for i in range(5):
  valor = int(input("Escribe un número entero: "))
  lista_numeros.append(valor)

# Ciclo para recorrer la lista por índice y sumar
for i in range(len(lista_numeros)):
  total = total + lista_numeros[i]

# Mostrar resultados
print("\nLos números guardados son:", lista_numeros)
print("La suma total de los elementos es:", total)