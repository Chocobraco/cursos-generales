//https://developer.mozilla.org/en-US/docs/Web/Events#event_listing


const boton1 = document.getElementById('boton1');
const primeraCaja = document.querySelector('.caja');

boton1.addEventListener('click', (e) => {
    primeraCaja.classList.toggle('activa');
});

/*
    Agregando el evento a multiples elementos
    Podemos agregar el evento a multiples elementos recorriendolos mediante un ciclo.
    Nota: Esta no es la forma mas optima
*/

const cajas = document.querySelectorAll('.caja');
cajas.forEach((caja) => {
    caja.addEventListener('click', (e) =>{
        console.log(`has hecho clic en la:  ${e.target.innerHTML}`);
    });
});