/*
 * La diferencia entre array y objeto es que en los objetos podemos asignar
una propiedad y por tanto saber que estoy almacenando
*/

const personaArreglo = ['Carlos', 27, 'correo@correo.com', true, true];

const persona = {
    nombre: 'Carlos', 
    edad: 27, 
    correo: 'correo@correo.com', 
    suscripciones: {
        web: true,
        correo: true,
    },
    coloresFavoritos: ["Azul", "Negro", "Rosa"],
    saludo: function(){
        alert('Hola');
    }
}
console.log(persona);
console.log(persona.nombre);
console.log(persona['edad']);

const variable = 'correo';
console.log(persona[variable]);
console.log(persona.suscripciones.correo);

//agregar nuevos valores al objeto
persona.pais = 'España';
console.log(persona.pais);

//acceder a los metodos de un objeto
persona.saludo();