const arreglo = ['Texto', 456.1, false, {propiedad : 'valor'}, [1,2,3]];
console.log(arreglo);

const amigos = ['Alejandro', 'Manuel', 'Cesar'];
console.log(amigos[0]);

const colores = [];
colores[0] = 'Rojo';
colores[1] = 'Verde';
colores[3] = 'Blanco';
console.log(colores);

//uso de propiedades de los array
console.log("El array colores tiene: " + colores.length + " colores");

//uso de metodos de los array
colores.push('Azul'); //añado al final del array este color
console.log(colores);