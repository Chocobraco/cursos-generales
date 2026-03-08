package com.unirfp.intermedio

//es una clase que solo guarda datos
data class Worker(val name: String="", val age: Int=0, val work: String=""){
    var lastWork: String = ""
}
