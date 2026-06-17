let n1 = 24;
let n2 = 30;

function mcd(a, b) {
  while (a != b) {
    if (a > b) {
      a -= b;
    } else {
      b -= a;
    }
  }
  return a; 
}

console.log(
  "El MCD de " + n1 + " y " + n2 + " es: " + mcd(n1, n2)
);
