/* 
    JSON
    JavaScript Object Notation
*/

/*
* Tipos de datos que podemos usar en JSON:
* - cadena de texto
* - numeros
* - objetos (en formato JSON)
* - arreglos
* - booleanos
* - null

* Tipos de datos que NO podemos usar en JSON:
* - funciones
* - objetos de fecha
* - undefined
*/

const datos = `
    {
        "id" : 1,
        "nombre" : "javier",
        "apellido" : "galan",
        "suscriptor_activo" : true,
        "posts" : [
            {
                "id" : 1,
                "titulo" : "titulo del primer post",
                "texto" : "texto del primer post ... "
            },
            {
                "id" : 2,
                "titulo" : "titulo del segundo post",
                "texto" : "texto del segundo post ... "
            }
        ]
    }
`;

/*
 * Parse()
 * le pasamos una cadena de texto con formato JSON y nos devuelve objeto tipo js
*/

const objeto = JSON.parse(datos);
console.log(objeto.nombre);


/*
 * stringify()
 * le pasamos una un objeto js y nos devuelve una cadena de texto con objeto en formato JSON
*/

const usuario = {
    nombre : 'Carlos',
    correo: 'correo@correo.com',
    coloresFavoritos:['azul', 'rojo', 'negro']
}

console.log(JSON.stringify(usuario));
