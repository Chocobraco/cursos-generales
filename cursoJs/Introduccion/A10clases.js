/*
    Estructura de una clase
    -Definicion
    -Propiedades: la calse contiene variables. Dentro de una clase se llama 
    propiedades.
    -Constructor: metodo especial para inicializar un objeto creado a partir
    de una clase.
    -Métodos: funciones que dentro de una clase se llaman metodos.
*/

class Usuario{
    tipo ='usuario';

    constructor(nombre, apellido){
        this.nombre = nombre;
        this.apellido = apellido;

        console.log('Nuevo usuario registrado!');

        obtenerNombreCompleto(){
            return `${this.nombre} ${this.apellido}`;
        }
    }

}

const usuario = new Usuario('Javier', 'Galan');
console.log(usuario.obtenerNombreCompleto);

const usuario2 = new Usuario('Alejandro', 'Alba');
console.log(usuario2.obtenerNombreCompleto);