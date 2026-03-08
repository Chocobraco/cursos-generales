package com.unirfp.intermedio

open class Persona(name:String, age:Int) : Work(), Game{

    //cualquier clase tiene una superclase común "any"

    open fun work(){
        println("Esta persona está trabajando")
    }

    override fun goToWork() {
        println("Esta persona va al trabajo")
    }

    override val game: String = "Among us"

    override fun play() {
        println("Esta persona está jugando a: $game")
    }
}