package com.unirfp.intermedio

class Designer(name:String, age:Int, val lenguaje:String) : Persona(name, age) {
    override fun work() {
        println("Esta persona está diseñando")
        super.work()
    }
    fun sayLanguage(){
        println("Este diseñador usa: $lenguaje  ")
    }
}