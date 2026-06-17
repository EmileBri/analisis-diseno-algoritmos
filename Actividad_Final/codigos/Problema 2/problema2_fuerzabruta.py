# el archivo .txt donde estan los datos
archivo_de_entrada = 'entrada.txt'


def cargar_datos(nombre_archivo):
    # saca el limite de peso y la lista de vacas del archivo
    try:
        with open(nombre_archivo, 'r') as f:
            lineas = f.readlines()

        limite_peso = int(lineas[0].strip())

        vacas = []
        # lee las vacas desde la tercera linea
        for linea in lineas[2:]:
            if linea.strip():
                partes = linea.strip().split()
                peso = int(partes[0])
                produccion = int(partes[1])
                vacas.append((peso, produccion))

        return limite_peso, vacas

    except FileNotFoundError:
        print(f"Error: el archivo {nombre_archivo} no se encuentra.")
        return None, None
    except Exception as e:
        print(f"hubo un error al leer: {e}")
        return None, None


def solucion_greedy(limite_peso, vacas):
    # el greedy elige las vacas mejores primero
    vacas_con_relacion = []
    for i, (peso, produccion) in enumerate(vacas):
        relacion = produccion / peso if peso > 0 else float('inf')
        vacas_con_relacion.append((relacion, peso, produccion, i + 1))

    # ordena de la mejor relacion a la peor
    vacas_ordenadas = sorted(vacas_con_relacion, key=lambda x: x[0], reverse=True)

    peso_actual = 0
    produccion_total = 0
    vacas_elegidas = []

    print("Proceso Greedy (el mas rapido pero no siempre el mejor)")

    for relacion, peso, produccion, indice in vacas_ordenadas:
        if peso_actual + peso <= limite_peso:
            # si cabe, se la lleva
            peso_actual += peso
            produccion_total += produccion
            vacas_elegidas.append(indice)
            print(f"vaca {indice} (peso {peso}, prod {produccion}) entra. peso: {peso_actual}")
        else:
            # si no cabe, la deja
            print(f"vaca {indice} (peso {peso}) no cabe. peso: {peso_actual}")

    print("\nResultado Greedy")
    return produccion_total, vacas_elegidas, peso_actual


def solucion_fuerza_bruta(limite_peso, vacas):
    # revisa todas las posibles combinaciones, esto asegura el optimo
    max_produccion = 0
    mejor_seleccion = []
    mejor_peso = 0

    num_vacas = len(vacas)

    print("\nProceso Fuerza Bruta (lento pero el optimo)")
    print(f"revisando 2^{num_vacas} = {2 ** num_vacas} combinaciones")

    # itera por cada combinacion (el i es como una mascara de bits)
    for i in range(1 << num_vacas):
        peso_actual = 0
        produccion_actual = 0
        seleccion_actual = []

        # revisa que vacas estan en la combinacion actual
        for j in range(num_vacas):
            if (i >> j) & 1:  # si el bit esta prendido, se elige la vaca
                peso, produccion = vacas[j]
                peso_actual += peso
                produccion_actual += produccion
                seleccion_actual.append(j + 1)

        # si es valida y es mejor que la mejor, la guarda
        if peso_actual <= limite_peso:
            if produccion_actual > max_produccion:
                max_produccion = produccion_actual
                mejor_seleccion = seleccion_actual
                mejor_peso = peso_actual

    print("revisando todas las combinaciones... listo")

    print("\nResultado Fuerza Bruta")
    return max_produccion, mejor_seleccion, mejor_peso


# ejecucion principal
if __name__ == "__main__":

    # carga los datos del archivo
    limite_peso, vacas = cargar_datos(archivo_de_entrada)

    if limite_peso is not None:
        print(f"limite del camion: {limite_peso}")
        print(f"vacas (peso, prod): {vacas}\n")

        # 1. soluciona con el greedy
        prod_greedy, sel_greedy, peso_greedy = solucion_greedy(limite_peso, vacas)

        print("\nSolucion Greedy")
        print(f"produccion maxima (greedy): {prod_greedy} litros/dia")
        print(f"vacas elegidas: {sel_greedy}")
        print(f"peso total: {peso_greedy} de {limite_peso}\n")

        # 2. soluciona con fuerza bruta (el resultado optimo)
        prod_bruta, sel_bruta, peso_bruta = solucion_fuerza_bruta(limite_peso, vacas)

        print("\nSolucion Fuerza Bruta (Optima)")
        print(f"produccion maxima (fuerza bruta): {prod_bruta} litros/dia")
        print(f"vacas elegidas: {sel_bruta}")
        print(f"peso total: {peso_bruta} de {limite_peso}")