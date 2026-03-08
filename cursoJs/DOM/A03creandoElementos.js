const agregarCaja = () =>{
    /**
     * 1. Creamos el elemento.
     * createElement: Recibe como parametro una cadena de texto con la etiqueta
     * que queremos crear
     */

    const nuevaCaja = document.createElement('div');

    /**
     * 2. Agregamos texto y atributos
     */

    nuevaCaja.innerText = 'Nueva caja';
    nuevaCaja.setAttribute('id', 'nuevo-id');
    nuevaCaja.setAttribute('class', 'caja activa');

    /**
     * 3.Agregamos el elemento al DOM
     */
    const contenedor = document.getElementsById('contenedor1');

    /**
     * 4. appendChild() - agrega elemento al final 
     */
    // contenedor.appendChild(nuevaCaja);

    /**
     * 5. .insertAdjacentElement() - agrega elemento 
     *  -afterbegin: como primer elemento
     *  -beforebegin: antes del elemento padre
     *  -beforeend - como ultimo elemento
     *  -afterend: despues del elemento padre
     */
    //contenedor.insertAdjacentElement('afterbegin', nuevaCaja);

    /**
     * .replaceWith(): nos permite remplazaer el elemento por otro
     */ 
    document.querySelector('#contenedor1 .caja').replaceWith(nuevaCaja);


}