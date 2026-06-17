# el archivo .txt donde estan los datos
ARCHIVO_ENTRADA = 'entrada.txt'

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
    # calcula la relacion (litros/peso) para cada vaca
    for i, (peso, produccion) in enumerate(vacas):
        # si el peso es 0, es infinita, si no, es produccion / peso
        relacion = produccion / peso if peso > 0 else float('inf')
        vacas_con_relacion.append((relacion, peso, produccion, i + 1))  # guarda tambien el indice original

    # ordena de la mejor relacion (mayor) a la peor (menor)
    vacas_ordenadas = sorted(vacas_con_relacion, key=lambda x: x[0], reverse=True)

    peso_actual = 0
    produccion_total = 0
    vacas_elegidas = []

    print("Proceso Greedy (elige la mejor vaca que quepa en cada paso)")

    for relacion, peso, produccion, indice in vacas_ordenadas:
        if peso_actual + peso <= limite_peso:
            # si cabe, se la lleva y actualiza contadores
            peso_actual += peso
            produccion_total += produccion
            vacas_elegidas.append(indice)
            print(f"vaca {indice} (peso {peso}, prod {produccion}) entra. peso actual: {peso_actual}")
        else:
            # si no cabe, la ignora
            print(f"vaca {indice} (peso {peso}) no cabe. peso actual: {peso_actual}")

    print("\nResultado Greedy")
    return produccion_total, vacas_elegidas, peso_actual


# ejecucion principal
if __name__ == "__main__":

    # carga los datos del archivo
    limite_peso, vacas = cargar_datos(ARCHIVO_ENTRADA)

    if limite_peso is not None:
        print(f"limite del camion: {limite_peso}")
        print(f"vacas (peso, prod): {vacas}\n")

        # soluciona con el greedy
        prod_greedy, sel_greedy, peso_greedy = solucion_greedy(limite_peso, vacas)

        print("\nSolucion Final Greedy")
        print(f"produccion maxima: {prod_greedy} litros/dia")
        print(f"vacas elegidas: {sel_greedy}")
        print(f"peso total usado: {peso_greedy} de {limite_peso}")