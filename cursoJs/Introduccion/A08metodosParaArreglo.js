const colores = ['Rojo', 'Verde', 'Azul']

/*
    - .length (nos permite conocer la cantidad de elementos del array)
*/
console.log('.length');
console.log(colores.length);

/*
    - .toString() (nos permite transformar un array a una cadena de texto)
*/

//document.body.innerHTML = colores.toString();

/*
    - .join() (nos permite transformar un array a una cadena de texto
    y separar cada elemento)
*/
console.log('.join()');
console.log(colores.join('- -'));

/*
    - .sort() (nos permite ordenar un array de cadeans de texto, de forma
    alfabetica)
*/
const letras = ['c', 'j', 'a', 't', 'b'];
console.log('.sort()');
console.log(letras.sort());
console.log(letras.reverse());

/*
    - .reverse() (nos permite ordenar un array de cadeans de texto, de forma
    alfabetica)
*/
const numeros = [8, 10, 4, 23, 3];
console.log(numeros.sort());
console.log(numeros.reverse());

/*
    - .concat() (nos permite juntar dos arrays en uno solo)
*/

const array1 = [1,2,3];
const array2 = ['A', 'B', 'C'];
const array3 = array1.concat(array2);
console.log(array3);

/*
    - .push() (nos permite agregar un elemento al final de un arreglo)
*/

colores.push('Amarillo');
console.log('.push()');
console.log(colores);

/*
    - .pop() (nos permite eliminar el ulimo elemento de un array)
*/

colores.pop();
console.log('.pop()')
console.log(colores);

/*
    - .shift() (nos permite eliminar el primer elemento de un array y 
    recorre elementos)
*/
const dias = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo'];
console.log(dias);
const diaEliminado = dias.shift();
console.log(diaEliminado);
console.log(dias);

/*
    - .unshift() (agrega un elemento al inicio del array y empuja elementos)
*/
dias.unshift('Carlos');
console.log(dias);

/*
    - .splice() (nos permite insertar elementos a un array donde le especifiquemos.)
        -1º parametro: posicion donde queremos comenzar a insertar elementos
        -2º parametro: si queremos eliminar elementos del array desde la pos indicada.
        -resto parametros: elementos a insertar
*/
const amigos = ['Alejandro', 'Cesar', 'Manuel'];
amigos.splice(1, 1, 'Jose', 'Curro');
console.log(amigos);

/*
    - .slice() (nos permite copiar una parte de un array a otro.)
        -1ºparametros: posicon desde donde queremos copiar.
        -2ºparametros: hasta antes de que elemento copiar
*/
const frutas = ['Fresa', 'Manzana', 'Uva', 'Piña', 'Mango', 'Naranja', 'Melon'];
const frutasFavoritas = frutas.slice(1, 5);
console.log(frutasFavoritas);


