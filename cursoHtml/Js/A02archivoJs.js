function ejecuta(){
    /*for(var i=0;i<=3;i++){
        document.getElementsByTagName("p")[i].onclick=saludo;
    }*/
    
    /*document.getElementById("importante").onclick=saludo;*/

    /*for(var i=0;i<=4;i++){
        var z = document.getElementsByClassName("importante")[0].onclick=saludo;
    }*/


    /*QUERY SELECTOR():
        *retorna el primer elemento que corresponde al grupo de selectores 
    *QUERY SELECTORALL():
        *retorna todos los elementos en forma de array
    */
   
   /*     document.querySelector(".importante").onclick=saludo;*/

   var elementos = document.querySelectorAll("#principal p, span");
   for(var i=0; i<elementos.length;i++){
    elementos[i].onclick=saludo;
   }
   
    
}

function saludo(){
    alert("que hay de nuevo?")
}

window.onload=ejecuta;