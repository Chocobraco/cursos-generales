/*
    getElementById:
        -Nos permite obtener un elemento en base a su atributo id
*/
// const contenedor1 = document.getElementById('contenedor1');
// console.log(contenedor1);

/* 
    children
        -Nos permite obtener los elementos hijos
*/
// console.log(contenedor1.children);

/*
    parentElement
        -Nos permite obtener el elemento padre de un elemento
*/
// console.log(contenedor1.parentElement);

/*
    getElementByTagName
        -Nos permite obtener una coleccion de elementos en base a la etiqueta.
        Nota: devuelve una coleccion html. Una coleccion no es un arreglo.
*/
// const div = document.getElementsByTagName('div');
// console.log(div);
// console.log(`Tenemos ${div.length} divs en la pagina`);

/*
    getElementByClassName
        -Nos permite obtener una coleccion de elementos en base a su clase css
        Nota: devuelve una coleccion html. 
*/

// const contenedores = document.getElementsByClassName('contenedor');
// console.log(contenedores);

/*
    querySelector()
        -Nos devuelve el primer elemento que coincida con un selector estilo css.
        nota: devuelve nodelist
*/
// const caja = document.querySelector('#contenedor1 .caja');
// console.log(caja);

/*
    querySelector()
        -Nos permite obtener una coleccion de elementos en base a un selector estilo css.
        nota: devuelve nodelist
*/
// const cajas = document.querySelectorAll('#contenedor1 .caja');
// console.log(cajas);

// cajas.forEach((cajas) =>{
//     console.log(cajas);
// });

/*
    closest
        -Nos permite buscar de adentro a afuera en busca de un elemento
*/
// const ultimaCaja = document.querySelector('#contenedor2 .caja:last-child');
// console.log(ultimaCaja);
// console.log(ultimaCaja.closest('.contenedor-principal'));

/*
    Podemos encadenar todos los metodos para obtener elementos
*/
const contenedor2 = document.getElementById('contenedor2');
console.log(contenedor2.querySelectorAll('.caja'))


