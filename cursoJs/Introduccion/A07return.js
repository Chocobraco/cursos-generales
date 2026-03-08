const operacion = (tipo, num1, num2) => {
    //console.log(num1 + num2)
    let resultado;

    if(tipo === 'suma'){
        resultado = num1 + num2;
        
    } else if(tipo === 'resta'){
        resultado = num1 - num2;
        
    }return resultado;
};

const miVariable = operacion('suma', 100, 25);
console.log(miVariable);