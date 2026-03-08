/*
* API para trabajar con fechas
*
* Javascript expone su API para que podamos trabajar con fechas.
*
* https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date
*/

/*
 * Crear un objeto de fecha
 * Para poder trabajar con fechas primero tenemos que crear un objeto tipo fecha
*/

const fechaActual = new Date();
console.log(fechaActual);

const cumpleaños = new Date('1998-01-23T12:00:00');
console.log(cumpleaños);

/*
 * metodos para trabajar con fechas
*/

console.log(fechaActual.toString());
console.log(fechaActual.toDateString());
console.log(fechaActual.toTimeString());


const meses = fechaActual.getMonth();
const dias = fechaActual.getDay();
const año = fechaActual.getFullYear();


