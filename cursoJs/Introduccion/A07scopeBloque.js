/* Block Scope / alcance de tipo bloque
    -pertenecen las variables declaradas son const o let dentro de un bloque{}
    -soolo podemos acceder a ellas dentro de un bloque
*/

/*const edad = 19;
let accesoPermitido = false;
if(edad >= 18){
    const accesoPermitido = true;
    console.log(accesoPermitido);
}
console.log(accesoPermitido);*/

/*const edad = 19;
if(edad >= 18){
    const accesoPermitido = true;

    if(true){
        console.log(accesoPermitido);
    }
    
    const miFuncion = () => {
        console.log(accesoPermitido);
    }
    miFuncion;
}
const accesoPermitido = 'SI';
console.log(accesoPermitido);
*/

if(true){
    var nombre = 'Carlos';
    
}
console.log(nombre);