var mivideo, reproducir, barra, progreso, maximo;

maximo=400;

function comenzar(){
    mivideo=document.getElementById("mivideo");
    reproducir=document.getElementById("reproducir");
    barra=document.getElementById("barra");
    progreso=document.getElementById("progreso");

    reproducir.addEventListener("click",clicando,false);

    barra.addEventListener("click", adelantando, false);
}

function clicando(){
    if((mivideo.paused==false) && (mivideo.ended==false)){
        mivideo.pause();
        reproducir.innerHTML="Play"
    }else{
        mivideo.play();
        reproducir.innerHTML="Pause";
        

        //quiero llamar a la funcion estado cada 30milisegundos para que la barra crezca
        bucle = setInterval(estado, 30)
    }
}

function estado(){
    if(mivideo.ended==false){
        var total = parseInt(mivideo.currentTime*maximo/mivideo.duration);
        //parseInt: traduce a numero entero lo  que hay entre parentesis
        //mivideo.currentTime: Nos devuelve el segundo en el que el video está (Pj: segundo 3.)
        //mivideo.duration: es el tiempo total que dura el video

        progreso.style.width = total + "px";
        //modifica el estilo de progreso, que tiene 0px y será un total de ancho + px
    }
}

function adelantando(posicion){
    if((mivideo.paused==false) && mivideo.ended==false){
        var ratonX=posicion.pageX-barra.offsetLeft;

        var nuevoTiempo=ratonX*mivideo.duration/maximo;

        mivideo.currentTime=nuevoTiempo;

        progreso.style.width=ratonX+"px";
    }
}

window.addEventListener("load",comenzar,false);