/* Alerta Regular*/
// alert('Hola Usuario');

/* Ventana de confirmacion: 
    - ventana donde el usuario puede aceptar o cancelar.
    -Retorna true/false dependiendo de la respuesta
*/ 
// const ingresar = () =>{
//     const accesoPermitido = confirm('¿Eres mayor de edad? ');
//     if(accesoPermitido){
//         alert('Bienvenido');
//     }else{
//         alert('A tus padres');
//     }
// }

/*
    Ventana Input
        -ventana donde el usuario puede introducir un valor
        -Retorna la cadena de texto con la respueta del usuario
*/
const saludo  = () => {
    const nombre = prompt('Escribe tu nombre: ');
    alert(`Bienvenido ${nombre}`);
}
