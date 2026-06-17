let palabra1 = "hola";
let palabra2 = "aloh";
let esAnagrama = true;

if (palabra1.length !== palabra2.length) esAnagrama = false;
else {
    let contador = {};
    for (let i = 0; i < palabra1.length; i++) {
        contador[palabra1[i]] = (contador[palabra1[i]] || 0) + 1;
        contador[palabra2[i]] = (contador[palabra2[i]] || 0) - 1;
    }
    for (let key in contador) {
        if (contador[key] !== 0) {
            esAnagrama = false;
            break;
        }
    }
}

console.log(esAnagrama);
