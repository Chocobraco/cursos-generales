package com.unirfp.intermedio

class MyNestedAndInnerClasses {
    /*
    Clase anidada: una clase puede contener una clase dentro
    Clase interna:
     */
    private val one = 1

    private fun returnOne() : Int{
        return one
    }

    //clase anidada
    class MyNestedClass{
        fun sum(first:Int, second:Int) : Int{
            return first + second
        }
    }

    //clase interna
    inner class MyInnerClass{
        fun sumTwo(number:Int) : Int {
            return number + one + returnOne()
        }
    }
}