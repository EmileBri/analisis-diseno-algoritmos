const romanos = {
  I: 1,
  V: 5,
  X: 10,
  L: 50,
  C: 100,
  D: 500,
  M: 1000,
};

let r = "XVI";
let total = 0;

for (let i = 0; i < r.length; i++) {
  let actual = r[i];
  let siguiente = r[i + 1];
  let valoractual = romanos[actual];
  let valorsiguiente = romanos[siguiente];

  if (valoractual < valorsiguiente) {
    total -= valoractual;
  } else {
    total += valoractual;
  }
}

console.log(total);
