let matriz = [
  [4, 2, 7],
  [1, 9, 3],
  [5, 6, 8],
];

function elementoM(m) {
  let matrix = [];

  for (let i = 0; i < m.length; i++) {
    for (let j = 0; j < m[i].length; j++) {
      matrix.push(m[i][j]);
    }
  }

  matrix.sort();

  return matrix[matrix.length - 1];
}

console.log(
  "El elemento mayor de la matriz bidimensional es: " + elementoM(matriz)
);
