// a.

let libros_existentes = [
    { titulo: "Cien Años de Soledad", autor: "Gabriel García Márquez", editorial: "Editorial Sudamericana" },
    { titulo: "Don Quijote de la Mancha", autor: "Miguel de Cervantes", editorial: "Francisco de Robles" },
    { titulo: "1984", autor: "George Orwell", editorial: "Secker & Warburg" },
    { titulo: "Orgullo y Prejuicio", autor: "Jane Austen", editorial: "T. Egerton" },
    { titulo: "Crimen y Castigo", autor: "Fiódor Dostoyevski", editorial: "The Russian Messenger" },
    { titulo: "El Gran Gatsby", autor: "F. Scott Fitzgerald", editorial: "Charles Scribner’s Sons" },
    { titulo: "La Odisea", autor: "Homero", editorial: "Penguin Classics" },
    { titulo: "Matar a un Ruiseñor", autor: "Harper Lee", editorial: "J.B. Lippincott & Co." },
    { titulo: "Rayuela", autor: "Julio Cortázar", editorial: "Editorial Sudamericana" },
    { titulo: "Los Miserables", autor: "Victor Hugo", editorial: "A. Lacroix, Verboeckhoven & Cie" }
];


let editoriales = [
    { nombre: "Penguin Random House" },
    { nombre: "HarperCollins" },
    { nombre: "Macmillan Publishers" },
    { nombre: "Simon & Schuster" },
    { nombre: "Hachette Livre" },
    { nombre: "Grupo Planeta" },
    { nombre: "Scholastic Corporation" },
    { nombre: "Pearson Education" },
    { nombre: "Wiley" },
    { nombre: "Oxford University Press" },
    { nombre: "Cambridge University Press" },
    { nombre: "McGraw-Hill Education" },
    { nombre: "Springer Nature" },
    { nombre: "Elsevier" },
    { nombre: "Editorial Santillana" },
    { nombre: "Ediciones SM" },
    { nombre: "Editorial Anagrama" },
    { nombre: "Editorial Alianza" },
    { nombre: "Editorial Norma" },
    { nombre: "Fondo de Cultura Económica" },
    { nombre: "Siglo XXI Editores" },
    { nombre: "Editorial Sudamericana" },
    { nombre: "Tusquets Editores" },
    { nombre: "Editorial Planeta Mexicana" },
    { nombre: "Ediciones Paidós" },
    { nombre: "Ediciones Akal" },
    { nombre: "Editorial Sexto Piso" },
    { nombre: "RBA Libros" },
    { nombre: "Editorial Alfaguara" },
    { nombre: "Panini Comics" }
];

for (let editorial of editoriales) {
    let contador = 0;
    for (let libro of libros_existentes) {
        if (libro.editorial === editorial.nombre) {
            contador++;
        }
    }
    console.log(`La editorial ${editorial.nombre} tiene ${contador} libros en la biblioteca.`);
}

// b.

let tarjetasPrestamos = [
    { nombre: "Ana" },
    { nombre: "Juan" },
    { nombre: "Ana" },
    { nombre: "Carlos" },
    { nombre: "Juan" },
    { nombre: "Maria" },
    { nombre: "Pedro" },
    { nombre: "Ana" },
    { nombre: "Luis" },
    { nombre: "Maria" }
];

let nombresUnicos = new Set();
for (let tarjeta of tarjetasPrestamos) {
    nombresUnicos.add(tarjeta.nombre);
}
console.log(`Número de personas distintas: ${nombresUnicos.size}`);