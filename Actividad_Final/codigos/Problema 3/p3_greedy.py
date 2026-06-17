import time

# algoritmo greedy (vecino mas cercano)
# la idea es ir siempre al lugar que quede mas cerca

def buscar_ruta_greedy(matriz_dist, lista_lugares):
    num_lugares = len(matriz_dist)

    # arreglo para ver si ya pasamos por ahi
    visitados = [False] * num_lugares

    # empezamos en el nodo 0
    lugar_actual = 0
    camino = [lugar_actual]
    visitados[lugar_actual] = True
    distancia_total = 0

    print(f"comenzando recorrido en: {lista_lugares[lugar_actual]}")

    # iteramos para visitar el resto de lugares
    for _ in range(num_lugares - 1):
        mas_cercano = -1
        dist_minima = float('inf')

        # checamos cual destino queda mas cerca
        for vecino in range(num_lugares):
            if not visitados[vecino] and matriz_dist[lugar_actual][vecino] > 0:
                if matriz_dist[lugar_actual][vecino] < dist_minima:
                    dist_minima = matriz_dist[lugar_actual][vecino]
                    mas_cercano = vecino

        # si encontramos uno nos movemos
        if mas_cercano != -1:
            visitados[mas_cercano] = True
            camino.append(mas_cercano)
            distancia_total += dist_minima

            print(f" yendo a {lista_lugares[mas_cercano]} ({dist_minima} km)")

            # actualizamos posicion
            lugar_actual = mas_cercano

    # regresamos al inicio
    origen = camino[0]
    dist_retorno = matriz_dist[lugar_actual][origen]
    distancia_total += dist_retorno
    camino.append(origen)

    print(f" regreso a {lista_lugares[origen]} ({dist_retorno} km)")

    return camino, distancia_total


# datos
nombres = [
    "1. TV Azteca", "2. Don Fito", "3. Fac. Ingenieria", "4. Cinepolis", "5. Zoologico",
    "6. Lienzo Charro", "7. Cruz Roja", "8. C. Oncologico", "9. ISSSTE", "10. Museo Historia",
    "11. Soriana Verde", "12. Paseo Pedro J.", "13. Polyforum", "14. TU DESTINO"
]

matriz = [
    [0, 6.04, 6.82, 2.97, 7.73, 7.82, 6.17, 7.04, 4.18, 4.4, 3.95, 6.02, 1.99, 4.99],
    [6.04, 0, 2.49, 5.69, 4.03, 4.29, 6.8, 3.81, 5.24, 1.63, 5.12, 2.85, 5.15, 3.98],
    [6.82, 2.49, 0, 5.28, 1.51, 1.81, 5.16, 1.39, 4.31, 3.1, 4.28, 1.02, 6.61, 2.68],
    [2.97, 5.69, 5.28, 0, 5.74, 5.7, 3.19, 4.98, 1.35, 4.31, 1.23, 4.31, 4.44, 2.78],
    [7.73, 4.03, 1.51, 5.74, 0, 0.31, 4.67, 0.73, 4.51, 4.52, 4.57, 1.76, 7.87, 2.98],
    [7.82, 4.29, 1.81, 5.7, 0.31, 0, 4.49, 0.77, 4.48, 4.75, 4.53, 1.92, 8.04, 2.99],
    [6.17, 6.8, 5.16, 3.19, 4.67, 4.49, 0, 4.08, 2.18, 6.02, 2.4, 4.23, 7.47, 2.84],
    [7.04, 3.81, 1.39, 4.98, 0.73, 0.77, 4.08, 0, 3.77, 4.05, 3.83, 1.19, 7.26, 2.23],
    [4.18, 5.24, 4.31, 1.35, 4.51, 4.48, 2.18, 3.77, 0, 4.14, 0.23, 3.3, 5.31, 1.65],
    [4.4, 1.63, 3.1, 4.31, 4.52, 4.75, 6.02, 4.05, 4.14, 0, 3.96, 2.87, 3.66, 3.25],
    [3.95, 5.12, 4.28, 1.23, 4.57, 4.53, 2.4, 3.83, 0.23, 3.96, 0, 3.26, 5.11, 1.64],
    [6.02, 2.85, 1.02, 4.31, 1.76, 1.92, 4.23, 1.19, 3.3, 2.87, 3.26, 0, 6.13, 1.67],
    [1.99, 5.15, 6.61, 4.44, 7.87, 8.04, 7.47, 7.26, 5.31, 3.66, 5.11, 6.13, 0, 5.56],
    [4.99, 3.98, 2.68, 2.78, 2.98, 2.99, 2.84, 2.23, 1.65, 3.25, 1.64, 1.67, 5.56, 0]
]

# ejecucion
print("calculando ruta con greedy...")
ruta_final, kms = buscar_ruta_greedy(matriz, nombres)

print(" ")
print(f"distancia total: {round(kms, 2)} km")
print("ruta:", " -> ".join([nombres[i] for i in ruta_final]))