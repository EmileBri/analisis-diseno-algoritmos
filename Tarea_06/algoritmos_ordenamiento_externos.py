import time
import random
import pandas as pd
import numpy as np
from typing import List, Callable
import sys
import os
import signal
from contextlib import contextmanager
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "sample_data"

# Configurar límite de recursión para Quicksort con arreglos grandes
sys.setrecursionlimit(1000000)

class ExcepcionTiempoExcedido(Exception):
    """Excepción personalizada para manejar timeout"""
    pass

@contextmanager
def limite_tiempo(segundos):
    """
    Context manager para limitar el tiempo de ejecución de una función
    """
    def manejador_senal(signum, frame):
        raise ExcepcionTiempoExcedido("Tiempo excedido")
    
    signal.signal(signal.SIGALRM, manejador_senal)
    signal.alarm(segundos)
    try:
        yield
    finally:
        signal.alarm(0)

class ComparadorAlgoritmos:
    """
    Clase principal para comparar algoritmos de ordenamiento
    """
    
    def __init__(self):
        # Arreglos de datos para pruebas
        self.arreglo_datos1 = None
        self.arreglo_datos2 = None
        self.arreglo_datos4 = None
        # Diccionario para almacenar tiempos de ejecución
        self.tiempos_ejecucion = {}
    
    def verificar_archivos(self):
        """Verifica que los archivos existan y muestra información detallada"""
        archivos = {
            "data.csv": str(DATA_DIR / "data.csv"),
            "data2.csv": str(DATA_DIR / "data2.csv"),
            "data4.csv": str(DATA_DIR / "data4.csv"),
        }
        
        print("VERIFICACIÓN DETALLADA DE ARCHIVOS")
        print("=" * 50)
        
        for nombre, ruta in archivos.items():
            if os.path.exists(ruta):
                tamaño = os.path.getsize(ruta)
                # Leer primera línea para contar columnas
                with open(ruta, 'r') as archivo:
                    primera_linea = archivo.readline().strip()
                    elementos = primera_linea.split(',')
                    cantidad_elementos = len(elementos)
                
                print(f"  {nombre}:")
                print(f"    Tamaño archivo: {tamaño:,} bytes")
                print(f"    Elementos en primera línea: {cantidad_elementos:,}")
                print(f"    Muestra primeros 5 elementos: {elementos[:5]}")
            else:
                print(f"  {nombre}: NO ENCONTRADO")
        print("=" * 50)
    
    def cargar_archivo_una_linea(self, ruta_archivo: str) -> List[int]:
        """Carga un archivo CSV que tiene todos los elementos en una sola línea"""
        try:
            print(f"Cargando {ruta_archivo}...")
            
            # Leer la primera línea completa
            with open(ruta_archivo, 'r') as archivo:
                primera_linea = archivo.readline().strip()
            
            # Dividir por comas y convertir a enteros
            elementos_str = primera_linea.split(',')
            arreglo = [int(elemento) for elemento in elementos_str]
            
            print(f"  Elementos cargados: {len(arreglo):,}")
            print(f"  Muestra primeros 5: {arreglo[:5]}")
            print(f"  Muestra últimos 5: {arreglo[-5:]}")
            
            return arreglo
            
        except Exception as error:
            print(f"Error cargando {ruta_archivo}: {error}")
            return []
    
    def cargar_archivo_grande_una_linea(self, ruta_archivo: str) -> List[int]:
        """Carga un archivo CSV grande que tiene todos los elementos en una sola línea"""
        try:
            print(f"Cargando {ruta_archivo} (archivo grande una línea)...")
            
            # Leer la primera línea completa
            with open(ruta_archivo, 'r') as archivo:
                primera_linea = archivo.readline().strip()
            
            # Dividir por comas y convertir a enteros
            elementos_str = primera_linea.split(',')
            arreglo = [int(elemento) for elemento in elementos_str]
            
            print(f"  Elementos cargados: {len(arreglo):,}")
            print(f"  Muestra primeros 5: {arreglo[:5]}")
            print(f"  Muestra últimos 5: {arreglo[-5:]}")
            
            return arreglo
            
        except Exception as error:
            print(f"Error cargando {ruta_archivo}: {error}")
            return []

    def generar_datos_prueba(self, cantidad: int) -> List[int]:
        """Genera datos de prueba aleatorios si los archivos no existen"""
        print(f"Generando datos de prueba con {cantidad:,} elementos...")
        return [random.randint(1, 1000000) for _ in range(cantidad)]

    def cargar_datos(self):
        """Carga todos los archivos de datos necesarios"""
        print("\n" + "=" * 60)
        print("CARGANDO ARCHIVOS DE DATOS")
        print("=" * 60)
        
        self.verificar_archivos()
        print()
        
        # Cargar archivos (todos en una línea)
        self.arreglo_datos1 = self.cargar_archivo_una_linea(str(DATA_DIR / "data.csv"))
        self.arreglo_datos2 = self.cargar_archivo_una_linea(str(DATA_DIR / "data2.csv"))
        self.arreglo_datos4 = self.cargar_archivo_grande_una_linea(str(DATA_DIR / "data4.csv"))
        
        # Tamaños esperados basados en la descripción
        tamaño_esperado_data1 = 50000     # Ajustar según verificación real
        tamaño_esperado_data2 = 50000    # Ajustar según verificación real  
        tamaño_esperado_data4 = 1000000  # 1 millón de elementos
        
        # Generar datos de prueba si es necesario
        if not self.arreglo_datos1 or len(self.arreglo_datos1) < tamaño_esperado_data1:
            print(f"Generando datos de prueba para data1 ({tamaño_esperado_data1:,} elementos)...")
            self.arreglo_datos1 = self.generar_datos_prueba(tamaño_esperado_data1)
        
        if not self.arreglo_datos2 or len(self.arreglo_datos2) < tamaño_esperado_data2:
            print(f"Generando datos de prueba para data2 ({tamaño_esperado_data2:,} elementos)...")
            self.arreglo_datos2 = self.generar_datos_prueba(tamaño_esperado_data2)
            
        if not self.arreglo_datos4 or len(self.arreglo_datos4) < tamaño_esperado_data4:
            print(f"Generando datos de prueba para data4 ({tamaño_esperado_data4:,} elementos)...")
            self.arreglo_datos4 = self.generar_datos_prueba(tamaño_esperado_data4)
        
        print("\n" + "=" * 60)
        print("RESUMEN FINAL DE DATOS CARGADOS")
        print("=" * 60)
        print(f"Data1: {len(self.arreglo_datos1):,} elementos")
        print(f"Data2: {len(self.arreglo_datos2):,} elementos") 
        print(f"Data4: {len(self.arreglo_datos4):,} elementos")
        
        # Verificación detallada de completitud
        print("\nVERIFICACIÓN DE COMPLETITUD:")
        tamaños_esperados = {
            "data1.csv": tamaño_esperado_data1,
            "data2.csv": tamaño_esperado_data2,
            "data4.csv": tamaño_esperado_data4
        }
        
        archivos_cargados = {
            "data1.csv": self.arreglo_datos1,
            "data2.csv": self.arreglo_datos2,
            "data4.csv": self.arreglo_datos4
        }
        
        for nombre, arreglo in archivos_cargados.items():
            esperado = tamaños_esperados[nombre]
            actual = len(arreglo)
            if actual >= esperado:
                print(f"  ✓ {nombre}: COMPLETO - {actual:,} elementos")
            else:
                print(f"  ✗ {nombre}: INCOMPLETO - {actual:,} de {esperado:,} elementos")
        
        print("=" * 60)

    # ========== ALGORITMOS DE ORDENAMIENTO ==========

    def ordenamiento_seleccion(self, arreglo: List[int]) -> List[int]:
        """
        Ordenamiento por Selección - Complejidad O(n²)
        Encuentra el mínimo y lo coloca en la posición correcta
        """
        arreglo_copia = arreglo.copy()
        n = len(arreglo_copia)
        
        for i in range(n):
            indice_minimo = i
            # Buscar el elemento mínimo en el resto del arreglo
            for j in range(i + 1, n):
                if arreglo_copia[j] < arreglo_copia[indice_minimo]:
                    indice_minimo = j
            # Intercambiar el elemento mínimo con la posición actual
            arreglo_copia[i], arreglo_copia[indice_minimo] = arreglo_copia[indice_minimo], arreglo_copia[i]
        
        return arreglo_copia

    def ordenamiento_insercion(self, arreglo: List[int]) -> List[int]:
        """
        Ordenamiento por Inserción - Complejidad O(n²)
        Construye el arreglo ordenado un elemento a la vez
        """
        arreglo_copia = arreglo.copy()
        
        for i in range(1, len(arreglo_copia)):
            elemento_actual = arreglo_copia[i]
            j = i - 1
            # Mover elementos mayores que el actual hacia la derecha
            while j >= 0 and arreglo_copia[j] > elemento_actual:
                arreglo_copia[j + 1] = arreglo_copia[j]
                j -= 1
            # Insertar el elemento en su posición correcta
            arreglo_copia[j + 1] = elemento_actual
        
        return arreglo_copia

    def ordenamiento_burbuja(self, arreglo: List[int]) -> List[int]:
        """
        Ordenamiento Burbuja - Complejidad O(n²)
        Intercambia elementos adyacentes si están en orden incorrecto
        """
        arreglo_copia = arreglo.copy()
        n = len(arreglo_copia)
        
        for i in range(n):
            intercambiado = False
            # Últimos i elementos ya están en su lugar
            for j in range(0, n - i - 1):
                if arreglo_copia[j] > arreglo_copia[j + 1]:
                    # Intercambiar elementos adyacentes
                    arreglo_copia[j], arreglo_copia[j + 1] = arreglo_copia[j + 1], arreglo_copia[j]
                    intercambiado = True
            # Si no hubo intercambios, el arreglo ya está ordenado
            if not intercambiado:
                break
        
        return arreglo_copia

    def ordenamiento_mergesort(self, arreglo: List[int]) -> List[int]:
        """
        Mergesort - Complejidad O(n log n)
        Algoritmo divide y vencerás que divide y fusiona
        """
        def fusionar(izquierda: List[int], derecha: List[int]) -> List[int]:
            """Fusiona dos subarreglos ordenados en uno"""
            resultado = []
            i = j = 0
            # Comparar elementos de ambos subarreglos
            while i < len(izquierda) and j < len(derecha):
                if izquierda[i] <= derecha[j]:
                    resultado.append(izquierda[i])
                    i += 1
                else:
                    resultado.append(derecha[j])
                    j += 1
            # Agregar elementos restantes
            resultado.extend(izquierda[i:])
            resultado.extend(derecha[j:])
            return resultado
        
        def dividir_y_ordenar(arr: List[int]) -> List[int]:
            """Función recursiva para dividir y ordenar"""
            if len(arr) <= 1:
                return arr
            medio = len(arr) // 2
            izquierda = dividir_y_ordenar(arr[:medio])
            derecha = dividir_y_ordenar(arr[medio:])
            return fusionar(izquierda, derecha)
        
        return dividir_y_ordenar(arreglo.copy())

    def ordenamiento_quicksort(self, arreglo: List[int]) -> List[int]:
        """
        Quicksort - Complejidad O(n log n) en promedio
        Algoritmo divide y vencerás con pivote
        """
        def particion(arr: List[int], bajo: int, alto: int) -> int:
            """Particiona el arreglo alrededor del pivote"""
            pivote = arr[alto]
            i = bajo - 1
            for j in range(bajo, alto):
                if arr[j] <= pivote:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            # Colocar el pivote en su posición correcta
            arr[i + 1], arr[alto] = arr[alto], arr[i + 1]
            return i + 1
        
        def ordenar_rapido(arr: List[int], bajo: int, alto: int):
            """Función recursiva de Quicksort"""
            if bajo < alto:
                indice_particion = particion(arr, bajo, alto)
                # Ordenar recursivamente los subarreglos
                ordenar_rapido(arr, bajo, indice_particion - 1)
                ordenar_rapido(arr, indice_particion + 1, alto)
        
        arreglo_copia = arreglo.copy()
        if len(arreglo_copia) <= 1:
            return arreglo_copia
        ordenar_rapido(arreglo_copia, 0, len(arreglo_copia) - 1)
        return arreglo_copia

    def ordenamiento_heapsort(self, arreglo: List[int]) -> List[int]:
        """
        Heapsort - Complejidad O(n log n)
        Utiliza una estructura de heap (montículo) para ordenar
        """
        def heapificar(arr: List[int], n: int, i: int):
            """Convierte el subarreglo en un heap"""
            mas_grande = i
            izquierda = 2 * i + 1
            derecha = 2 * i + 2
            
            # Encontrar el mayor entre raíz, hijo izquierdo y derecho
            if izquierda < n and arr[izquierda] > arr[mas_grande]:
                mas_grande = izquierda
            if derecha < n and arr[derecha] > arr[mas_grande]:
                mas_grande = derecha
            # Si el mayor no es la raíz, intercambiar y seguir heapificando
            if mas_grande != i:
                arr[i], arr[mas_grande] = arr[mas_grande], arr[i]
                heapificar(arr, n, mas_grande)
        
        arreglo_copia = arreglo.copy()
        n = len(arreglo_copia)
        
        # Construir heap máximo
        for i in range(n // 2 - 1, -1, -1):
            heapificar(arreglo_copia, n, i)
        
        # Extraer elementos uno por uno del heap
        for i in range(n - 1, 0, -1):
            arreglo_copia[i], arreglo_copia[0] = arreglo_copia[0], arreglo_copia[i]
            heapificar(arreglo_copia, i, 0)
        
        return arreglo_copia

    def ordenamiento_shellsort(self, arreglo: List[int]) -> List[int]:
        """
        Shellsort - Complejidad depende de la secuencia de gaps
        Mejora del ordenamiento por inserción con gaps
        """
        arreglo_copia = arreglo.copy()
        n = len(arreglo_copia)
        gap = n // 2
        
        while gap > 0:
            # Realizar ordenamiento por inserción con el gap actual
            for i in range(gap, n):
                temp = arreglo_copia[i]
                j = i
                while j >= gap and arreglo_copia[j - gap] > temp:
                    arreglo_copia[j] = arreglo_copia[j - gap]
                    j -= gap
                arreglo_copia[j] = temp
            gap //= 2
        
        return arreglo_copia

    def ordenamiento_radixsort(self, arreglo: List[int]) -> List[int]:
        """
        Radixsort - Complejidad O(nk) donde k es el número de dígitos
        Ordena por dígitos individuales usando Counting Sort
        """
        def counting_sort_por_digito(arr: List[int], exponente: int):
            """Counting Sort para un dígito específico"""
            n = len(arr)
            salida = [0] * n
            contador = [0] * 10
            
            # Contar ocurrencias de cada dígito
            for i in range(n):
                indice = (arr[i] // exponente) % 10
                contador[indice] += 1
            
            # Calcular posiciones acumulativas
            for i in range(1, 10):
                contador[i] += contador[i - 1]
            
            # Construir arreglo de salida
            for i in range(n - 1, -1, -1):
                indice = (arr[i] // exponente) % 10
                salida[contador[indice] - 1] = arr[i]
                contador[indice] -= 1
            
            return salida
        
        arreglo_copia = arreglo.copy()
        
        if not arreglo_copia:
            return arreglo_copia
        
        # Encontrar el número máximo para saber la cantidad de dígitos
        maximo = max(arreglo_copia)
        exponente = 1
        # Aplicar Counting Sort para cada dígito
        while maximo // exponente > 0:
            arreglo_copia = counting_sort_por_digito(arreglo_copia, exponente)
            exponente *= 10
        
        return arreglo_copia

    def medir_tiempo_ejecucion(self, algoritmo: Callable, arreglo: List[int], 
                             nombre_algoritmo: str, nombre_archivo: str) -> float:
        """
        Mide el tiempo de ejecución con timeout de 60 segundos
        Retorna el tiempo en milisegundos o infinito si hay timeout
        """
        try:
            # Calentamiento: ejecutar una vez sin medir (solo si no es muy grande)
            if len(arreglo) <= 100000:
                algoritmo(arreglo)
            
            # Medir tiempo con timeout
            tiempo_inicio = time.perf_counter_ns()
            
            try:
                with limite_tiempo(60):  # 60 segundos timeout
                    resultado = algoritmo(arreglo)
            except ExcepcionTiempoExcedido:
                print(" [TIEMPO EXCEDIDO] ", end="")
                return float('inf')
            
            tiempo_fin = time.perf_counter_ns()
            
            tiempo_nanosegundos = tiempo_fin - tiempo_inicio
            
            # Verificar que el arreglo esté correctamente ordenado
            esta_ordenado = all(resultado[i] <= resultado[i + 1] for i in range(len(resultado) - 1))
            if not esta_ordenado:
                print(" [NO ORDENADO] ", end="")
            
            return tiempo_nanosegundos / 1_000_000  # Convertir a milisegundos
            
        except MemoryError:
            print(" [ERROR DE MEMORIA] ", end="")
            return float('inf')
        except Exception as error:
            print(f" [ERROR: {str(error)[:20]}] ", end="")
            return float('inf')

    def ejecutar_pruebas(self):
        """Ejecuta todas las pruebas con timeout de 60 segundos"""
        algoritmos = {
            "Seleccion": self.ordenamiento_seleccion,
            "Insercion": self.ordenamiento_insercion,
            "Burbuja": self.ordenamiento_burbuja,
            "Mergesort": self.ordenamiento_mergesort,
            "Quicksort": self.ordenamiento_quicksort,
            "Heapsort": self.ordenamiento_heapsort,
            "Shellsort": self.ordenamiento_shellsort,
            "Radixsort": self.ordenamiento_radixsort
        }
        
        archivos = {
            "data1.csv": self.arreglo_datos1,
            "data2.csv": self.arreglo_datos2,
            "data4.csv": self.arreglo_datos4
        }
        
        numero_ejecuciones = 31
        
        print(f"\n" + "="*60)
        print(f"INICIANDO PRUEBAS - {numero_ejecuciones} EJECUCIONES")
        print("TIEMPO LÍMITE: 60 segundos por ejecución")
        print("="*60)
        
        for nombre_archivo, arreglo in archivos.items():
            if not arreglo:
                print(f"Saltando {nombre_archivo} - arreglo vacío")
                continue
                
            print(f"\n" + "="*50)
            print(f"PROCESANDO: {nombre_archivo} ({len(arreglo):,} elementos)")
            print("="*50)
            
            for nombre_algoritmo, algoritmo in algoritmos.items():
                print(f"  {nombre_algoritmo:12}: ", end="")
                
                # Determinar número de ejecuciones según complejidad y tamaño
                ejecuciones_reales = numero_ejecuciones
                n = len(arreglo)
                
                # Para algoritmos O(n²) con datos grandes, reducir ejecuciones
                if n > 1000 and nombre_algoritmo in ["Seleccion", "Insercion", "Burbuja"]:
                    if n > 10000:
                        ejecuciones_reales = 1
                    else:
                        ejecuciones_reales = 3
                    print(f"[{ejecuciones_reales} ejecuciones] ", end="")
                elif n > 100000:
                    ejecuciones_reales = 11
                
                tiempos = []
                tiempos_validos = 0
                
                for ejecucion in range(ejecuciones_reales):
                    tiempo_ms = self.medir_tiempo_ejecucion(algoritmo, arreglo, nombre_algoritmo, nombre_archivo)
                    
                    if tiempo_ms != float('inf'):
                        tiempos.append(tiempo_ms)
                        tiempos_validos += 1
                        print(f".", end="")
                    else:
                        break  # Si hay timeout, detener más ejecuciones
                
                # Procesar resultados
                if tiempos_validos == 0:
                    # Todos los intentos fallaron
                    self.tiempos_ejecucion[f"{nombre_algoritmo}_{nombre_archivo}"] = {
                        'promedio': float('inf'),
                        'minimo': float('inf'),
                        'maximo': float('inf'),
                        'desviacion': 0,
                        'ejecuciones_exitosas': 0
                    }
                    print(f" | TODAS LAS EJECUCIONES FALLARON")
                else:
                    # Calcular estadísticas con 4 decimales
                    tiempo_min = min(tiempos)
                    tiempo_max = max(tiempos)
                    tiempo_promedio = sum(tiempos) / len(tiempos)
                    desviacion = (sum((x - tiempo_promedio) ** 2 for x in tiempos) / len(tiempos)) ** 0.5
                    
                    # Guardar resultados
                    self.tiempos_ejecucion[f"{nombre_algoritmo}_{nombre_archivo}"] = {
                        'promedio': tiempo_promedio,
                        'minimo': tiempo_min,
                        'maximo': tiempo_max,
                        'desviacion': desviacion,
                        'ejecuciones_exitosas': tiempos_validos
                    }
                    
                    if tiempos_validos < ejecuciones_reales:
                        print(f" | Prom: {tiempo_promedio:10.4f} ms | Exitosas: {tiempos_validos}/{ejecuciones_reales}")
                    else:
                        print(f" | Prom: {tiempo_promedio:10.4f} ms | Min: {tiempo_min:8.4f} | Max: {tiempo_max:8.4f}")

    def generar_reporte_detallado(self):
        """Genera un reporte completo y detallado de los resultados"""
        print("\n" + "="*100)
        print("REPORTE DETALLADO DE TIEMPOS DE EJECUCIÓN (milisegundos)")
        print("="*100)
        
        archivos = ["data1.csv", "data2.csv", "data4.csv"]
        algoritmos = ["Seleccion", "Insercion", "Burbuja", "Mergesort", 
                     "Quicksort", "Heapsort", "Shellsort", "Radixsort"]
        
        # Tabla principal
        print(f"\n{'Algoritmo':<12} {'Data1':<16} {'Data2':<16} {'Data4':<16} {'Estado':<12}")
        print("-" * 80)
        
        for algoritmo in algoritmos:
            fila = f"{algoritmo:<12}"
            
            for archivo in archivos:
                clave = f"{algoritmo}_{archivo}"
                if clave in self.tiempos_ejecucion:
                    datos = self.tiempos_ejecucion[clave]
                    if datos['promedio'] == float('inf'):
                        fila += f" {'TIEMPO EXCEDIDO':<15}"
                    else:
                        fila += f" {datos['promedio']:<15.4f}"
                else:
                    fila += f" {'NO EJECUTADO':<15}"
            
            # Determinar estado general
            timeouts = sum(1 for archivo in archivos 
                          if f"{algoritmo}_{archivo}" in self.tiempos_ejecucion 
                          and self.tiempos_ejecucion[f"{algoritmo}_{archivo}"]['promedio'] == float('inf'))
            
            if timeouts == len(archivos):
                fila += f" {'TIMEOUT TODOS':<12}"
            elif timeouts > 0:
                fila += f" {'TIMEOUT PARCIAL':<12}"
            else:
                fila += f" {'COMPLETADO':<12}"
            
            print(fila)
        
        # Resultados de los más rápidos (excluyendo timeouts)
        print("\n" + "="*60)
        print("ALGORITMOS MÁS RÁPIDOS POR ARCHIVO (excluyendo timeouts)")
        print("="*60)
        
        for archivo in archivos:
            mejor_algoritmo = None
            mejor_tiempo = float('inf')
            
            for algoritmo in algoritmos:
                clave = f"{algoritmo}_{archivo}"
                if (clave in self.tiempos_ejecucion and 
                    self.tiempos_ejecucion[clave]['promedio'] != float('inf')):
                    
                    tiempo = self.tiempos_ejecucion[clave]['promedio']
                    if tiempo < mejor_tiempo:
                        mejor_tiempo = tiempo
                        mejor_algoritmo = algoritmo
            
            if mejor_algoritmo:
                print(f"  {archivo}: {mejor_algoritmo} - {mejor_tiempo:.4f} ms")
            else:
                print(f"  {archivo}: TODOS LOS ALGORITMOS TIEMPO EXCEDIDO")

def main():
    """Función principal del programa"""
    print("COMPARADOR DE ALGORITMOS DE ORDENAMIENTO")
    print("=========================================\n")
    
    comparador = ComparadorAlgoritmos()
    
    # Paso 1: Cargar datos
    comparador.cargar_datos()
    
    # Paso 2: Ejecutar pruebas
    comparador.ejecutar_pruebas()
    
    # Paso 3: Generar reporte
    comparador.generar_reporte_detallado()
    
    print("\n" + "="*60)
    print("PRUEBAS COMPLETADAS")
    print("="*60)

if __name__ == "__main__":
    main()