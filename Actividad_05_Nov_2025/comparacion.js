// comparacion-ordenamiento.js
function bubbleSort(arr) {
    const n = arr.length;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
            }
        }
    }
    return arr;
}

function insertionSort(arr) {
    for (let i = 1; i < arr.length; i++) {
        const key = arr[i];
        let j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
    return arr;
}

function countingSortForRadix(arr, exp) {
    const n = arr.length;
    const output = new Array(n).fill(0);
    const count = new Array(10).fill(0);
    
    for (let i = 0; i < n; i++) {
        const index = Math.floor(arr[i] / exp) % 10;
        count[index]++;
    }
    
    for (let i = 1; i < 10; i++) {
        count[i] += count[i - 1];
    }
    
    for (let i = n - 1; i >= 0; i--) {
        const index = Math.floor(arr[i] / exp) % 10;
        output[count[index] - 1] = arr[i];
        count[index]--;
    }
    
    for (let i = 0; i < n; i++) {
        arr[i] = output[i];
    }
}

function radixSort(arr) {
    if (arr.length === 0) return arr;
    const maxNum = Math.max(...arr);
    let exp = 1;
    while (Math.floor(maxNum / exp) > 0) {
        countingSortForRadix(arr, exp);
        exp *= 10;
    }
    return arr;
}

function binSort(arr) {
    if (arr.length === 0) return arr;
    
    const min = Math.min(...arr);
    const max = Math.max(...arr);
    const range = max - min + 1;
    
    const bins = Array.from({ length: range }, () => []);
    
    for (let i = 0; i < arr.length; i++) {
        const binIndex = arr[i] - min;
        bins[binIndex].push(arr[i]);
    }
    
    let index = 0;
    for (let i = 0; i < range; i++) {
        for (let j = 0; j < bins[i].length; j++) {
            arr[index++] = bins[i][j];
        }
    }
    return arr;
}

function medirTiempo(algoritmo, arr) {
    const arrCopia = [...arr];
    const inicio = process.hrtime.bigint();
    algoritmo(arrCopia);
    const fin = process.hrtime.bigint();
    return Number(fin - inicio) / 1000000;
}

function calcularEstadisticas(tiempos) {
    const sorted = [...tiempos].sort((a, b) => a - b);
    const suma = tiempos.reduce((a, b) => a + b, 0);
    const promedio = suma / tiempos.length;
    const mediana = sorted.length % 2 === 0 
        ? (sorted[sorted.length / 2 - 1] + sorted[sorted.length / 2]) / 2
        : sorted[Math.floor(sorted.length / 2)];
    
    const frecuencias = {};
    tiempos.forEach(t => frecuencias[t] = (frecuencias[t] || 0) + 1);
    const moda = Object.keys(frecuencias).reduce((a, b) => frecuencias[a] > frecuencias[b] ? a : b);
    
    return {
        media: promedio,
        mediana: mediana,
        moda: parseFloat(moda)
    };
}

const arreglo = [];
for (let i = 0; i < 100; i++) {
    arreglo.push(1000 - i);
}

console.log("Arreglo utilizado: [1000, 999, 998, ..., 901] (100 elementos decrecientes)");

const algoritmos = {
    'Bubble': bubbleSort,
    'Insertion': insertionSort,
    'Radix': radixSort,
    'Bin': binSort
};

const resultados = {};

for (const nombre in algoritmos) {
    resultados[nombre] = [];
}

for (let i = 0; i < 31; i++) {
    for (const [nombre, algoritmo] of Object.entries(algoritmos)) {
        const tiempo = medirTiempo(algoritmo, arreglo);
        resultados[nombre].push(tiempo);
    }
}

console.log("\nCOMPARACION DE TIEMPOS (ms)");
console.log("Algoritmo      Media       Mediana     Moda");
console.log("--------------------------------------------");

for (const [nombre, tiempos] of Object.entries(resultados)) {
    const stats = calcularEstadisticas(tiempos);
    console.log(`${nombre.padEnd(14)} ${stats.media.toFixed(4).padEnd(12)} ${stats.mediana.toFixed(4).padEnd(12)} ${stats.moda.toFixed(4)}`);
}

console.log("\nLISTAS COMPLETAS DE RESULTADOS:");
for (const [nombre, tiempos] of Object.entries(resultados)) {
    console.log(`\n${nombre}:`);
    console.log(tiempos.map(t => t.toFixed(4)).join(', '));
}