package com.unirfp.intermedio

class Programmer(name:String, age:Int): Persona(name, age){
    override fun work() {
        println("Esta persona está programando")
    }

    override fun goToWork() {
        println("Esta persona va al trabajo")
    }


}