//Nos permite tomar los elementos de un array u objeto y llevarlos a otro sitio

// const frutas = ['Manzana', 'Pera', 'Piña', 'Melon'];
// const comidaFavorita = ['Pizza', 'Sushi', ...frutas];
// console.log('spred: ' + comidaFavorita);

// const datosLogin = {
//     correo: 'correo@correo.com',
//     password: '123'
//   };
  
//   const usuario = {
//     nombre: 'Carlos',
//     ...datosLogin,
//     edad: 27
//   };
  
// console.log(usuario);

//PARAMETROS Rest
/*
 * Permite que una funcion contenga un numero indefinido de argumentos
Los argumentos extra que encuentre, los convierte a un array
 */

// const registrarUsuario = (nombre, correo, ...datosAdicionales) => {
//     console.log(nombre, correo, datosAdicionales);
//   };
  
//   registrarUsuario('Carlos', 'correo@correo.com');
//   registrarUsuario('Alejandro', 'alex@correo.com', 28, 'España');


//DESTRUCTURACION DE OBJETOS
/*
  -Nos permite obtener elementos o propiedades de un array u objeto y guardarlo
  en una variable
*/

const amigos = ['Alejandro', 'Cesar', 'Manuel'];
// const primerAmigo = amigos[0];
const [primerAmigo, segundoAmigo, tercerAmigo] = amigos;
console.log(segundoAmigo);

const persona = {
  nombre: 'Carlos',
  edad: 27,
  pais: 'Mexico',
};
const {nombre, pais} = persona;
console.log(nombre, pais);

const mostrarEdad = ({nombre, edad}) => {
  console.log(`${nombre} tiene ${edad} años`);
}
mostrarEdad(persona);