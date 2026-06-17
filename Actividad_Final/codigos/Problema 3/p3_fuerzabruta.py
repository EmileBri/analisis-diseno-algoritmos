import time

# fuerza bruta 
# uso poda para que no tarde tanto, si me paso del minimo me regreso

min_global = float('inf')
ruta_global = []


def run_fuerza_bruta(matriz):
    num = len(matriz)

    # false = no visitado
    visitados = [False] * num

    # empezamos en el 0
    visitados[0] = True

    print("iniciando busqueda exhaustiva...")

    # llamada recursiva
    buscar(0, visitados, [0], 0, matriz)

    return ruta_global, min_global


def buscar(lugar_act, visitados, ruta_act, costo_act, matriz):
    global min_global, ruta_global

    # poda: si ya llevamos mas distancia que el record, cortamos mejor
    if costo_act >= min_global:
        return

    # caso base: ya visitamos todos los lugares?
    if len(ruta_act) == len(matriz):
        # sumar regreso al inicio
        costo_reg = matriz[lugar_act][0]
        total = costo_act + costo_reg

        # checar si es nuevo record
        if total < min_global:
            min_global = total
            ruta_global = list(ruta_act)
        return

    # probar siguientes lugares
    for sig in range(len(matriz)):
        if not visitados[sig]:
            visitados[sig] = True

            nuevo_costo = costo_act + matriz[lugar_act][sig]
            buscar(sig, visitados, ruta_act + [sig], nuevo_costo, matriz)

            # backtrack
            visitados[sig] = False


# datos (misma matriz)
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

# ejecutar
t_inicio = time.time()

ruta, dist = run_fuerza_bruta(matriz)

t_fin = time.time()

# formato final
ruta_completa_idx = ruta + [ruta[0]]
nombres_ruta = [nombres[i] for i in ruta_completa_idx]

print(" ")
print("resultado final:")
print(" -> ".join(nombres_ruta))
print(f"distancia minima: {round(dist, 2)} km")
print(f"tiempo: {round(t_fin - t_inicio, 4)} segundos")