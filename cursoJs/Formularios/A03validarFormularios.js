const formulario = document.getElementById('formulario-donacion');

formulario.addEventListener('submit', (e) =>{
    e.preventDefault();

    const datos = {
        correo: formulario.correo.value,
        pais: formulario.pais.value,
        donacion: formulario.donacion.value,
        fecha: formulario.fecha.value,
        terminos:formulario['terminos-y-condiciones'].checked,
    };

    if(!datos.correo.contains('@')){
        console.log('Correo invalido');
        return;
    }

    if(datos.pais === ''){
        console.log('Pais invalido');
        return; 
    }

    if(datos.donacion === ''){
        console.log('Selecciona una cantidad a donar');
        return;
    }

    if(datos.fecha === ''){
        console.log('Selecciona una fecha');
        return;
    }

    if(!datos.terminos){
        console.log('Acepte los terminos y las condiciones');
        return;
    }

    console.log(datos);
    console.log('Enviando datos...');


});