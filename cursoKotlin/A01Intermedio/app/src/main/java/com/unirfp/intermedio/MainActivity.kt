package com.unirfp.intermedio

import android.os.Bundle
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.constraintlayout.helper.widget.MotionEffect.NORTH
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

typealias MyMapList = MutableMap<Int, ArrayList<String>>
typealias MyFun = (Int, String, MyMapList) -> Boolean

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        //leccion1
        //enumClases()

        //leccion2
        //nestedAndInnerClasses()

        //leccion3
        //classInheritance()

        //leccion4
        //interfaces()

        //leccion5: modificadores de visibilidad
        //visibilityModifiers()

        //leccion6: dataClases
        //dataClasses()

        //leccion7: alias
        //typeAlias()

        //leccion8: desectruturacion
        destructuringDeclarations()
    }

    //Leccion1: Enum Clases: su uso más principal es implementar enumeraciones type-safe
    enum class Direction(val dir:Int){
        NORTH(1), SOUTH(-1), EAST(1), WEST(-1);

        fun description() : String{
            return when (this) {
                NORTH -> "La dirección es NORTE"
                SOUTH -> "La dirección es SUR"
                EAST -> "La dirección es ESTE"
                WEST -> "La dirección es OESTE"
                else -> "No se que direccion es"
            }
        }
    }

    private fun enumClases(){
        //asignacion de valores
        var userDirection: Direction? = null
        println("Direccion: $userDirection")

        userDirection = Direction.NORTH
        println("Direccion: $userDirection")

        userDirection = Direction.EAST
        println("Direccion: $userDirection")

        //propiedades por defecto
        println("Propiedad name: ${userDirection.name}") //clave
        println("Propiedad name: ${userDirection.ordinal}") //posicion del valor

        //Funciones
        println(userDirection.description())

        //Inicializacion
        println(userDirection.dir)
    }

    //Leccion 2: Clases anidadas
    private fun nestedAndInnerClasses() {
        //clase anidada (nested)
        val myNestedClass = MyNestedAndInnerClasses.MyNestedClass()

        val sum = myNestedClass.sum(10, 5);
        println("El resultado de la suma es: $sum")

        val myInnerClass = MyNestedAndInnerClasses().MyInnerClass()
        val sumTwo = myInnerClass.sumTwo(10)
        println("El resultado de sumar dos es: $sumTwo")
    }

    //Leccion 3: Herencia de clases
    private fun classInheritance() {
        val person = Persona("Sara", 40)

        val programmer = Programmer("javier", 27)
        programmer.work()
        programmer.goToWork()

        val designer = Designer("Pedro", 30, "kotlin")
        designer.work()
        designer.sayLanguage()
    }

    //Leccion 4: Interfaces
    private fun interfaces() {
        val gamer = Persona("Javier", 20)
        gamer.play()
        gamer.stream()
    }

    //leccion 5
    private fun visibilityModifiers() {
        //el modificador PUBLIC nos permite visibilidad en cualquier parte de nuestra app
        //el modificador PRIVATE solo nos permite acceder a la propiedad dentro de la clase
        //el modificador PROTECTED actua como privado en otra clase y public en subclase
        //el modificador INTERNAL
        val visibility = Visibility()
        visibility.name="javier"
        visibility.sayMyName()
    }

    //leccion6

    private fun dataClasses() {
        val javier = Worker("Javier", 27, "Programador")
        javier.lastWork = "diseñador"

        val sara = Worker()

        //equals
        if(javier.equals(sara)){
            println("son iguales")
        } else{
            println("no son iguales")
        }

        //toString
        println(javier.toString())

        //copy
        val javier2 = javier.copy(age=50)
        println(javier.toString())
        println(javier2.toString())

        //componentN
        val(name, age) = sara
    }

    //leccion 7: Alias
    private var myMap: MyMapList = mutableMapOf()

    private fun typeAlias() {

        var myNewMap: MyMapList = mutableMapOf()
        myNewMap[1] = arrayListOf("Brais", "Moure")
        myNewMap[2] = arrayListOf("MoureDev", "by Brais Moure")

        var myMap = myNewMap
    }

    //leccion 8: destructuracion
    private fun destructuringDeclarations() {
        val (name, age, work) = Worker("javier", 34, "programador")
        val (name, age, work) = Worker("javier", 34, "programador")
    }
}
