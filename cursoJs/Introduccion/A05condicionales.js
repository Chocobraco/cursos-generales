//Estructura condicional

//ejemplo #1
/*
const usuario = {
    edad: 25,
    pais: 'Mexico',
    ticket: true,
};

if(usuario.edad >= 18){
    console.log('El usuairo es mayor de edad, puede entrar al concierto');
} else{
    console.log('el usuario es menor de edad, no puede entrar al concierto');
}*/

//Ejemplo #2 
/*
const usuario = {
    edad: 25,
    pais: 'Mexico',
    ticket: true,
};

if(usuario.edad >=18 && usuario.ticket){
    console.log('El usuairo es mayor de edad, y tiene un ticket, puede entrar al concierto');
}else{
    console.log('El usuairo es menor de edad, o no tiene ticket');
}*/

//Ejemplo #3 Anidando condicionales
/*
const usuario = {
    edad: 25,
    pais: 'Mexico',
    ticket: true,
};
if(usuario.edad >=18 ){
    if(usuario.ticket){
        console.log('El usuario es mayor de edad y tiene ticket.')
    } else{
        console.log('El usuario es mayor de edad y pero NO tiene ticket.')
    }
}else{
    console.log('El usuario es menor de edad');
}*/

//Ejemplo #4 elseIf
const usuario = {
    edad: 25,
    pais: 'Mexico',
    ticket: true,
};

if(usuario.pais === 'Mexico'){
    console.log('El usuario es mexicano');
}else if(usuario.pais === 'españa'){
    console.log('El usuario es español');
}else if(usuario.pais === 'alemania'){
    console.log('El usuario es aleman');
}else{
    console.log('El usuario es de otro pais');
}