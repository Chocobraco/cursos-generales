/*
    .toString()
*/
const numero = 10;
console.log('.toString(): ' + numero, typeof numero);

const texto = numero.toString();
console.log('.toString(): ' + texto, typeof texto);

/*
    .toFixed(): permite obtener un numero con la cantidad de decimales
*/
const numeroDecimal = 45.23432343;
console.log('.toFixed(): ' + numero.toFixed(2));

/*
    - parseInt(): intenta transformar un valor a un numero entero
*/
const num1 = parseInt(prompt('Escribe un numero: '));
const num2 = parseInt(prompt('Escribe un numero: '));
const suma = num1 + num2;
console.log('parseInt: ' + suma);

/*
    - parseFloat(): intenta transformar un valor a un numero decimal
*/
// const num1 = parseFloat(prompt('Escribe un numero: '));
// const num2 = parseFloat(prompt('Escribe un numero: '));
// const suma = num1 + num2;
// console.log('parseFloat: ' + suma);

/*
    - Math.random(): Genera un numero al azar entre 0 y 1.
*/
const numRandom = Math.random();
console.log('numRandom: ' + numRandom);

/*
    - Math.floor(): Redondea hacia abajo un numero
*/
console.log('math.floor: ' + Math.floor(10.99));

/*
    - Math.ceil(): Redondea hacia arriba un numero
*/
console.log('math.ceil: ' + Math.ceil(10.99));

/*
    - Math.round(): Redondea hacia el numero entero mas cercano
*/
console.log('math.round: ' + Math.round(10.99));