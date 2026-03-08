//nos permiten hacer varias comprobaciones

/*
 * && AND 
        --> 
 * || NOT 
 * ! OR --> invierte el valor, si es positivo, lo hace negativo
*/

const nombre = "Javier";
const edad = 18;
const tieneEntrada = true;
const tienepermiso = true;

//si tiene mas de 18 y tiene entrada = true
const permitirAcceso = (edad >= 18  && tieneEntrada);
console.log("Acceso permitido al concierto: " + permitirAcceso);

const permitirAccesoNot = (edad >= 18  && tieneEntrada) || (tienepermiso);
console.log("Acceso permitido al concierto: " + permitirAcceso);