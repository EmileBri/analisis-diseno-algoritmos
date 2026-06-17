let palabra1 = "hola";
let palabra2 = "aloh";
let esAnagrama = true;

let letras1 = palabra1.split("");
let letras2 = palabra2.split("");

if (palabra1 === palabra2 || letras1.length != letras2.length) {
  esAnagrama = false;
  console.log(
    "palabras iguales o de diferente tamaño no son un anagrama" +
      ", esAnagrama = " +
      esAnagrama
  );
} else {
  let arreglo1 = letras1;
  let arreglo2 = letras2;

  for (let i = 0; i < arreglo1.length - 1; i++) {
    for (let j = 0; j < arreglo1.length - 1 - i; j++) {
      if (arreglo1[j] > arreglo1[j + 1]) {
        let auxiliar = arreglo1[j];

        arreglo1[j] = arreglo1[j + 1];

        arreglo1[j + 1] = auxiliar;
      }
    }
  }

  for (let i = 0; i < arreglo2.length - 1; i++) {
    for (let j = 0; j < arreglo2.length - 1 - i; j++) {
      if (arreglo2[j] > arreglo2[j + 1]) {
        let auxiliar = arreglo2[j];

        arreglo2[j] = arreglo2[j + 1];

        arreglo2[j + 1] = auxiliar;
      }
    }
  }

  let palabraOrdenada1 = arreglo1.join("");
  let palabraOrdenada2 = arreglo2.join("");

  if (palabraOrdenada1 == palabraOrdenada2) {
    console.log(
      `${palabra1} y ${palabra2} son anagramas` + ", esAnagrama = " + esAnagrama
    );
  } else {
    esAnagrama = false;
    console.log(
      `${palabra1} y ${palabra2} no son anagramas` + ", esAnagrama = " + esAnagrama
    );
  }
}
