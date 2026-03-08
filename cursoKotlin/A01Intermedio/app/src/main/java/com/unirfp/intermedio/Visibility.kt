package com.unirfp.intermedio

class Visibility {
    var name: String? = null

    fun sayMyName(){
        name?.let{
            println("my nombre es: $it")
        } ?: run{
            println("no tengo nombre")
        }
    }
}

class VisibilityTwo{

}