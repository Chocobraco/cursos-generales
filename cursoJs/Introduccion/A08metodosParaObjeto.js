const usuario = {
    nombre: 'Carlos',
    edad: 27,
    amigos: ['Alex', 'Cesar', 'Manuel'],
    saludo: () => {
        console.log('Hola!');
    },
};

/*
    -Metodos propios: los objetos pueden tener metodos personalizados
*/
usuario.saludo();

/*
    -Object.keys(): nos devuelve un array con las llaves (keys) del objeto
*/
const resultados =  Object.keys(usuario);
console.log('.Object.keys(): ' + resultados);

/*
    -Object.values(): nos devuelve un array con las valores (values) del objeto
*/
const resultadosValor =  Object.values(usuario);
console.log('.Object.values(): ' + resultadosValor);

/*
    -Object.entries(): nos devuelve un array con las llabes y valores del objeto
*/
const resultadosEntries =  Object.entries(usuario);
console.log('.Object.entries(): ' + resultadosEntries);
console.log(`El objeto tiene ${resultados.length} propiedades`);