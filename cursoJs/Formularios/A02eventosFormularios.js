const formulario = document.forms['formulario-donacion'];

/*
    Evento submit
    Nos permite detectar cuando el usuario intenta enviar el formulario
*/

formulario.addEventListener('submit', (e) => {
    e.preventDefault();
    console.log('Enviando datos')
})

/*
    Evento changed
    Nos permite detectar cuando hay un cambio en el valor de un input, select o textarea
    Se ejecuta cuando cambiamos el valor del input y damos click fuera
*/

formulario.pais.addEventListener('changed', (e) => {
    console.log('El pais cambió');
    console.log('El nuevo valor es: ' + e.target.value);
})

formulario['cantidad-5'].addEventListener('changed', (e) => console.log('La cantidad cambió'));
formulario['cantidad-10'].addEventListener('changed', (e) => console.log('La cantidad cambió'));


/*
    Evento Focus
    Nos permite detectar cuando un input recibe el foco de atención
*/

formulario.correo.addEventListener('focus', (e) =>{
    console.log('el input correo ahora es el foco de atencion');
})

/*
    Evento Blur
    Nos permite detectar cuando un input pierde el foco de atención.
*/
formulario.correo.addEventListener('blur', (e) =>{
    console.log('el input correo ya no es el foco de atencion');
})

/*
    Evento keydown
    Nos permite detectar cuando una tecla es presionada sobre un input
*/

formulario.correo.addEventListener('keydown', (e) => {
    console.log(e.key);
})

/*
    Evento keyup
    Se ejecuta cuando una tecla es levantada al escribir sobre un input
*/

formulario.correo.addEventListener('keyup', (e) => {
    console.log(e.key);
})