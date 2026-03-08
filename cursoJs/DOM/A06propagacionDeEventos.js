const contenedor1 = document.getElementById('contenedor1');
contenedor1.addEventListener('click', (e) =>{
    console.log('has hecho click en el contenedor');
});

const primeraCaja = document.querySelector('.caja');
primeraCaja.addEventListener('click', (e) =>{
    e.stopPropagation(); //solo en elemento hijo
    console.log('has hecho click en la caja');
});