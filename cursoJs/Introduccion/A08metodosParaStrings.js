/*
    .length: devuelve el numero de caracteres de una cadena de texto
*/
const texto = 'Hola me llamo Javier';
console.log('.length: ' + texto.length);

/*
    .indexOf() - .lastIndexOf: devuelve el index del primer / ultimo char
*/
console.log('.indexOf(): ' + texto.indexOf('J'));
console.log('.lastIndexOf(): ' + texto.lastIndexOf('o'));

/*
    - .slice() (devuelve un fragmento de una cadena de texto.)
        -1ºparametros: index desde donde queremos cortar
        -2ºparametros: (opcional) -index hasta donde queremos cortar
*/
const index = texto.indexOf('m');
const lastIndex = texto.lastIndexOf('J');
console.log('.slice(): ' + texto.slice(index));
console.log('.slice(): ' + texto.slice(index, lastIndex));

/*
 * replace() - Devuelve una cadena de texto en donde reemplaza un valor por otro.
 * 1er parámetro - el texto que queremos reemplazar
 * 2do parámetro - el texto que queremos poner
 */

console.log('.replace: ' + texto.replace('Javier', 'Arturo'));

/*
 * .split() - Convierte una cadena de texto en un arreglo.
 * Tenemos que especificar donde cortar cada elemento.
 * 1er parámetro - el carácter que funcionará como separador.
 */

console.log('.split(): ' + texto.split('-'));

/*
 * .toUpperCase() .toLowerCase()
 * Devuelve una cadena de texto de puras minúsculas/mayúsculas.
 */

console.log(texto.toUpperCase());
console.log(texto.toLowerCase());