//NAMED IMPORTS
// import {nombre as nombreImportado, obtenerPosts} from './A01namedExports';
// console.log('Mi nombre es: ' + nombreImportado);
// console.log(obtenerPosts);

//NAMESPACE IMPORTS
// import * as datos from './A01namedExports';
// console.log(datos.nombre);
// console.log(datos.obtenerPosts);

//Default imports
// import obtenerUsuario from './A02defaultExports';
// console.log(obtenerUsuario());

//empty Imports
import './A02emptyExports';
import {correo} from './A02emptyExports';
console.log(correo);