let A = [1, 0, 0, 1];
let B = [1, 1, 1, 1];
let S = [];

let Abinario = A.join('');
let Bbinario = B.join('');

let Adecimal = parseInt(Abinario, 2);
let Bdecimal = parseInt(Bbinario, 2);

let Sdecimal = Adecimal + Bdecimal;

let Sbinario = Sdecimal.toString(2);

S = Sbinario.split('');

console.log(S);