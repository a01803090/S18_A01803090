temp = [20, 30, 21, 26, 27, 31, 36]

suma = sum(temp)
promedio = suma / 7

print("Promedio:", promedio)

for t in temp:
    if t > promedio:
        print(t, "sobre la media")
    else:
        print(t, "bajo la media")


#ejercicio 2
alumnos = ["Luis", "Ana", "Pedro", "María", "Juan"]
calificaciones = [85, 60, 45, 90, 70]

promedio = (85 + 60 + 45 + 90 + 70) / 5
print("Promedio:", promedio)

reprobados = []
for i in range(5):
    if calificaciones[i] < 70:
        reprobados.append(alumnos[i])
print("Reprobados:", reprobados)

aprobados = 5 - len(reprobados)
porcentaje = (aprobados * 100) / 5
print("Porcentaje aprobados:", porcentaje, "%")

#ejercicio 3
compras = ["pan", "leche", "huevos"]

for i in range(len(compras)):
    print("¿Ya compraste", compras[i], "? (si/no)")
    respuesta = input()
    if respuesta == "si":
        compras[i] = compras[i] + " (comprado)"

print("Lista final:")
for item in compras:
    print(item)

#ejercicio 4
numeros = [8, 3, 15, 2, 10, 7]

print("El más grande es:", max(numeros))

print("El más chico es:", min(numeros))

print("Ordenados:", sorted(numeros))

#ejercicio 5
numeros = [1,2,3,4,5,6,7,8,9]

pares = []
impares = []

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Pares:", pares)
print("Impares:", impares)

#ejercicio 6
usuarios = ["Ana", "Luis", "Pedro"]

nuevo = input("Escribe un nombre de usuario: ")

if nuevo in usuarios:
    print("Ese nombre ya existe, escribe otro")
    nuevo = input("Escribe un nombre de usuario diferente: ")

if nuevo not in usuarios:
    usuarios.append(nuevo)
    print("Listo, lo agregué:", nuevo)

print("Usuarios actuales:", usuarios)