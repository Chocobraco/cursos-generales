console.log(window.location.href);
//es lo mismo
console.log('url: ', location.href); //retorna url de la pagina principal
console.log('hostname: ',location.hostname); //retorna hostname de la pagina principal
console.log('ruta: ',location.pathname); //retorna la ruta del archivo
console.log('protocolo: ',location.protocol); //retorna el protocolo

const cargarDocumento = () =>{
    location.assign('https://www.google.com')
};

const regresar = () =>{
    history.back();
}

const adelantar = () =>{
    history.forward();
}