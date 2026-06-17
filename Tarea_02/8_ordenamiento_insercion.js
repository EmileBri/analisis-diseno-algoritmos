let numeros = [31, 41, 59, 26, 41, 58];

for (let i = 1; i < numeros.length; i++) {
  let key = numeros[i];
  let j = i - 1;

  while (j >= 0 && numeros[j] > key) {
    numeros[j + 1] = numeros[j];
    j--;
  }
  numeros[j + 1] = key;
}

console.log(numeros);