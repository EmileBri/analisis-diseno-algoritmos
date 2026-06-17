import time
import matplotlib.pyplot as plt

# Nombre del archivo con los datos
ARCHIVO_ENTRADA = 'entrada.txt'


def cargar_datos(nombre_archivo):
    try:
        with open(nombre_archivo, 'r') as f:
            lineas = f.readlines()

        limite_peso = int(lineas[0].strip())
        vacas = []

        for linea in lineas[2:]:
            if linea.strip():
                partes = linea.strip().split()
                peso = int(partes[0])
                produccion = int(partes[1])
                vacas.append((peso, produccion))

        return limite_peso, vacas
    except Exception as e:
        print(f"Error leyendo datos: {e}")
        return None, None


def greedy_sin_prints(limite_peso, vacas):
    # Algoritmo greedy
    vacas_con_relacion = []
    for i, (peso, produccion) in enumerate(vacas):
        relacion = produccion / peso if peso > 0 else float('inf')
        vacas_con_relacion.append((relacion, peso, produccion))

    vacas_ordenadas = sorted(vacas_con_relacion, key=lambda x: x[0], reverse=True)

    peso_actual = 0
    produccion_total = 0

    for relacion, peso, produccion in vacas_ordenadas:
        if peso_actual + peso <= limite_peso:
            peso_actual += peso
            produccion_total += produccion

    return produccion_total


def fuerza_bruta_sin_prints(limite_peso, vacas):
    # Algoritmo fuerza bruta
    max_produccion = 0
    num_vacas = len(vacas)

    for i in range(1 << num_vacas):
        peso_actual = 0
        produccion_actual = 0

        for j in range(num_vacas):
            if (i >> j) & 1:
                peso, produccion = vacas[j]
                peso_actual += peso
                produccion_actual += produccion

        if peso_actual <= limite_peso:
            if produccion_actual > max_produccion:
                max_produccion = produccion_actual

    return max_produccion


if __name__ == "__main__":
    # carga de datos
    limite, vacas = cargar_datos(ARCHIVO_ENTRADA)

    if limite is not None:
        print(f"--- Iniciando 31 pruebas de rendimiento ({len(vacas)} vacas) ---")

        tiempos_greedy = []
        tiempos_fuerza_bruta = []

        # ejecucion repetitiva (31 veces)
        for i in range(31):
            # Medicion Greedy
            t0 = time.perf_counter_ns()
            greedy_sin_prints(limite, vacas)
            t1 = time.perf_counter_ns()
            tiempos_greedy.append(t1 - t0)

            # medicion fuerza bruta
            t0 = time.perf_counter_ns()
            fuerza_bruta_sin_prints(limite, vacas)
            t1 = time.perf_counter_ns()
            tiempos_fuerza_bruta.append(t1 - t0)

        # 3. impresion de resultados en terminal
        print("\nResultados Greedy (nanosegundos):")
        print(tiempos_greedy)
        print(f"Promedio Greedy: {sum(tiempos_greedy) / len(tiempos_greedy):.2f} ns")

        print("\nResultados Fuerza Bruta (nanosegundos):")
        print(tiempos_fuerza_bruta)
        print(f"Promedio FB: {sum(tiempos_fuerza_bruta) / len(tiempos_fuerza_bruta):.2f} ns")

        print("\nGenerando graficos (ignorando outliers extremos)...")

        # generacion de graficos lado a lado
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        # grafico 1: Greedy
        # ocultamos los puntos extremos que rompen la escala
        ax1.boxplot(tiempos_greedy, patch_artist=True, showfliers=False,
                    boxprops=dict(facecolor="#87CEEB"))  # Azul cielo
        ax1.set_title('Rendimiento Greedy (Voraz)\n(Sin Outliers)')
        ax1.set_ylabel('Tiempo (Nanosegundos)')
        ax1.set_xticklabels(['Greedy'])
        ax1.grid(True, linestyle='--', alpha=0.6)

        # grafico 2: fuerza bruta
        ax2.boxplot(tiempos_fuerza_bruta, patch_artist=True, showfliers=False,
                    boxprops=dict(facecolor="#F08080"))  # Rojo suave
        ax2.set_title('Rendimiento Fuerza Bruta\n(Sin Outliers)')
        ax2.set_ylabel('Tiempo (Nanosegundos)')
        ax2.set_xticklabels(['Fuerza Bruta'])
        ax2.grid(True, linestyle='--', alpha=0.6)

        plt.suptitle(f'Comparación de Tiempos - 31 Ejecuciones', fontsize=16)

        # ajuste automatico de margenes
        plt.tight_layout(rect=[0, 0.03, 1, 0.95])

        plt.show()