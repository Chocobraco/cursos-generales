/*
    FORMULARIOS

    Tenemos dos formas de acceder a los formularios
    - Mediante el objeto forms
    - Mediante métodos de DOM

*/

//mediante el objeto forms
//const seleccionarFormulario = document.forms['formulario-donacion']['correo'].value;

//mediante metodos DOM
//const correo = document.querySelector('#formulario-donacion [name="correo"]');

document.getElementById('btnEnviar').addEventListener('click', (e) => {
    e.preventDefault();

    //obtengo el correo
    const correo = document.querySelector('#formulario-donacion [name="correo"]');
    console.log(correo.value);

    //obtengo pais
    console.log(document.forms['formulario-donacion']['pais'].value);

    //obtengo cantidad
    const formulario = document.forms['formulario-donacion'];
    console.log(formulario['donacion'].value);

    //obtengo fecha
    console.log(formulario.fecha.value);

    //obtengo check
    console.log(formulario['terminos-y-condiciones'].checked);
});

