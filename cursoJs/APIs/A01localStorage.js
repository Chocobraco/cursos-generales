document.getElementById('boton1').addEventListener('click', (e) =>{
    const nombre = prompt('Escribe tu nombre: ');

    window.localStorage.setItem('usuario', nombre);

});

if(window.localStorage.usuario){
    console.log('hoola ', window.localStorage.usuario)
}else{
    console.log('hola usuario anonimo' );
}

document.getElementById('boton2').addEventListener('click', (e) =>{
    window.localStorage.removeItem('usuario');

});