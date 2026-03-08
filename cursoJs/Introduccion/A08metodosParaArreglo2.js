/*
    - .indexOf(): (obtiene el primer index de un elemento.
    si no hay elemento, nos retorna -1).
*/
const nombres = ['Carlos', 'Rafael', 'Estefania', 'Rodrigo', 'Sara', 'Rafael',
    'Gema', 'Diana', 'Sara'];
// console.log('.indexOf');
// console.log(nombres.indexOf('Sara'));
// console.log(nombres.indexOf('Sergio'));

/*
    - .lastIndexOf(): (obtiene el ultimo index de un elemento.
    si no hay elemento, nos retorna -1).
*/
// console.log('.lastIndexOf()')
// console.log(nombres.lastIndexOf('Sara'));
// console.log(nombres.lastIndexOf('Sergio'));

/*
    - .forEach(): (nos permite ejecutar una funcion por cada elemento)
*/
// nombres.forEach( (nombreArray, index) => {
//     console.log(`hola ${nombreArray} (${index})`);
// }) ;

/*
    - .find(): (nos permite recorrer un array y devuelve el primer elemento que retorna)
*/
// const resultado = nombres.find((nombreArray) => {
//     if(nombreArray[0] === 'E'){
//         return nombreArray;
//     }
// });
// console.log(resultado);


/*
    - .map(): (nos permite ejecutar una funcion por cada elemento y crear un nuevo
    array en base a los resultados de esa funcion)
*/

// const nombresMayus = nombres.map((nombreArray) =>{
//     return nombreArray.toUpperCase();
// });

//el anterior codigo es igual al siguiene: 
const nombresMayus = nombres.map((nombresArray) => nombresArray.toUpperCase());
console.log(nombresMayus);

/*
    - .filter(): nos permite ejecutar una funcion por cada elemento y luego
    crear un array en base a los resultados de esa funcion (condicion)
*/

const nombres4Letras = nombres.filter((nombreArray) =>{
    if(nombreArray.length === 4){
        return nombreArray;
    } 
}
);
console.log('.filter(): ' + nombres4Letras);

/*
    .includes(): nos permite saber si el array contiene el elemento especificado
*/
console.log('.include(): ' + nombres.includes('Julio'));

/*
    .every(): nos permite ejecutar un condicional sobre cada elemento y nos
    devuelve true si TODOS los elementos cumplen la condicion
*/
const nombresValidos = nombres.every( (nombreArray) => {
    if(typeof nombreArray === 'string'){
        return true;
    }else{
        return false;
    }
});
console.log('.every(): ' + '¿Todos los nombres son validos? ' + nombresValidos);

/*
    .some(): nos permite ejecutar un condicional sobre cada elemento y nos
    devuelve true si ALGUN elemento cumple la condicion
    -Si hay algun valor valido, devuelve true, si no, no.
*/
const nombresValidos2 = nombres.some( (nombreArray) => {
    if(typeof nombreArray !== 'string'){
        return true;
    }else{
        return false;
    }
});
console.log('.some(): ' + '¿Todos los nombres son validos? ' + nombresValidos2);