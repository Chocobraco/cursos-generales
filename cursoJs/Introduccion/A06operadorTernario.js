const boleto = 'vip';

/*let codigoDeAcceso;

if(boleto === 'vip'){
    codigoDeAcceso = 'VIP-123-456';
}else{
    codigoDeAcceso = 'REGULAR-456-789';
}
console.log(codigoDeAcceso);*/

const codigoDeAcceso = (boleto === 'vip') ? 'VIP-123':'REGULAR-456';
console.log(codigoDeAcceso);

boleto === 'vip' 
? 
console.log('tu boletoes de tipo VIP') 
: 
console.log('tu boletoes de tipo REGULAR');