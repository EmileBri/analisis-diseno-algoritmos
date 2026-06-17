let numero = 6;
let primo = true;

for (let i = 2; i < numero; i++) {
  if (numero % i == 0) {
    primo = false;
    break;
  }
}

if (primo == true) {
  console.log("el numero " + numero + " es primo");
}
if (primo == false) {
  console.log("el numero " + numero + " no es primo");
}