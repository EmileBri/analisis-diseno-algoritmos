let arreglo = [5, 3, 8, 4, 2];

for (let i = 0; i < arreglo.length - 1; i++) {
  for (let j = 0; j < arreglo.length - 1 - i; j++) {
    if (arreglo[j] > arreglo[j + 1]) {
      let auxiliar = arreglo[j];

      arreglo[j] = arreglo[j + 1];

      arreglo[j + 1] = auxiliar;
    }
  }
}

console.log(arreglo);
