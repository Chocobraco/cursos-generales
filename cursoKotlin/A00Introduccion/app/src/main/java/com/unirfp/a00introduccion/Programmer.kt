package com.unirfp.a00introduccion

class Programmer(val name: String,
                 val age: Int,
                 val languages: Array<Language>,
                 val friends: Array<Programmer>? = null) {
    enum class Language(){
        Python,
        Java,
        Js,
        C,
        Kotlin
    }

    fun code(){
        for(languaje in languages){
            println("Estoy programando en: $languaje")
        }
    }
}