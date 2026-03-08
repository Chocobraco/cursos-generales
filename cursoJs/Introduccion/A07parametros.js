/*
* -Parametros: los valores especificados en la definicion (nombre)
* -Argumentos: los valores que le pasamos a la funcion cuando lo invocamos.('carlos')
*/

const saludo = (nombre = 'amigo') => {
    console.log(`Hola ${nombre}!`);
}

saludo('carlos');
saludo('Alex');
saludo('Cesar');
saludo();


//Multiples parametros
const operacion = (tipo, num1, num2) => {
    //console.log(num1 + num2)
    
    if(tipo === 'suma'){
        console.log(num1 + num2);
    } else if(tipo === 'resta'){
        console.log(num1 - num2);
    }
};
operacion('suma', 2, 5);
operacion('resta', 2, 5);