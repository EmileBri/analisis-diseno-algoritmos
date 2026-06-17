let cadena = "Amad a la dama";

let simplificada = cadena.replaceAll(" ", "").toLowerCase();
let pinvertida = "";

for (let i = simplificada.length - 1; i >= 0; i--) {
  const s = simplificada[i];
  pinvertida += s;
}

if (pinvertida === simplificada) {
  console.log(cadena + ", es un palindromo");
} else {
  console.log(cadena + ", no es un palindromo");
}