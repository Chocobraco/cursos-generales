package com.unirfp.a00introduccion

import android.os.Bundle
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets


        }

        //leccion1
        //variablesYConstantes()

        //leccion2
        //tiposDeDatos()

        //leccion3
        //sentenciaIf()

        //leccion4
        //sentenciaWhen()

        //leccion5
        //arrays()

        //leccion6
        //maps()

        //leccion7
        //loops()

        //leccion8
        //nullSafety()

        //leccion9
        //funciones()

        //leccion10
        clases()

    }

    private fun variablesYConstantes(){

        // Variables

        var myFirstVariable = "Hello Mundo!"
        println(myFirstVariable)

        myFirstVariable = "Bienvenido!!"
        println(myFirstVariable)

        var mySecondVariable = "Como estas?"
        println(mySecondVariable)

        mySecondVariable = myFirstVariable
        println(mySecondVariable)


        // Constantes. NO PUEDE MODIFICAR SU VALOR

        val myFirstConstant = "Vamos allá!"
        println(myFirstConstant)

        val mySecondConstant = myFirstVariable
        println(mySecondConstant)

    }

    /*
    Aqui voy a estudiar los tipos de datos en kotlin
     */
    private fun tiposDeDatos(){

        //String
        val myString = "hola!"
        val myString2 = "Que tal?"
        val myString3 = myString + " " + myString2

        //Enteros (Byte, Short, Int, Long)
        val myInt = 1
        val myInt2 = 2
        val myIntResultado = myInt + myInt2

        //Decimales (Float, Double)
        val myFloat = 2.6f
        val myDouble = 1.5
        val myDouble2 = 2.3
        val myDuubleResultado = myDouble + myDouble2

        //Boolean (Bool)
        val myBool = true

    }

    /*
    Aqui voy a estudiar la sentencia if en kotlin
     */
    private fun sentenciaIf(){
        val myNumber = 3

        /*
        OPERADORES CONDICIONALES
            > mayor que
            < menor que
            >= mayor o igual que
            <= menor o igual que
            == igualdad
            != desigualdad

        OPERADORES LOGICOS
            && operador "y" (debe cumplirse to')
            || operador "o" (debe cumplirse al menos 1)
            ! operador "no"
         */

        if(myNumber > 10){
            println("$myNumber es mayor que 10")
        } else if(myNumber < 10){
            println("$myNumber es menor que 10")
        } else{
            println("$myNumber es igual que 10")
        }
    }

    /*
    Aqui vamos a hablar de la sentencia when
     */
    fun sentenciaWhen(){
        //when con String
        val country = "España"

        when (country){
            "España", "Mexico", "Peru", "Colombia", "Argentina"-> {
                println("El idioma es español")
            } "EEUU" -> {
                println("El idioma es ingles")
            } else -> {
                println("No conozco el idioma")
            }
        }

        //when con Int
        val age = 10

        when (age){
            0, 1, 2 -> {
                println("Eres un bebé")
            } in 3..10 -> {
                println("Eres un niño")
            } in 11..17 -> {
                println("Eres un adolescente")
            } in 18..69 -> {
                println("Eres un adulto")
            } in 70..99 -> {
                println("Eres un anciano")
            } else -> {
                println("Y tú, qué eres?")
            }
        }
    }

    /*
    Aqui voy a estudiar los Arrays
     */
    fun arrays(){
        val name = "Javier"
        val surname = "Galan"
        val company = "UnirFp"
        val age = "27"

        //creacion de array
        val myArray = arrayListOf<String>()

        //añadir datos de uno en uno
        myArray.add(name)
        myArray.add(surname)
        myArray.add(company)
        myArray.add(age)

        println(myArray)

        //añadir un conjunto de datos
        myArray.addAll(listOf("Hola", "Bienvenido"))

        //acceso a los datos del array
        val myCompany = myArray[2] //accedo al dato company
        println(myCompany)

        //modificar datos del array
        myArray[5] = "Que tal"
        println(myArray)

        //eliminar datos del array
        myArray.removeAt(4)
        println(myArray)

        //recorrer los datos del array
        myArray.forEach{
            println(it) //it corresponde a cada dato del array
        }

        //Otras operaciones
        myArray.count() //para ver todos los elementos que tenemos en nuestro array

        myArray.clear() //para vaciar nuestro array

        myArray.first() //para acceder al primer elemento

        myArray.last() //para acceder al ultimo elemento

        myArray.sort() //para ordenar los elementos del array
    }

    /*
    Aqui voy a estudiar los mapas, tambien llamados diccionarios //similar a JSON
     */
    fun maps(){
        //Sintaxys
        var myMap : Map<String, Int> = mapOf()

        //mapOf() crea un nuevo mapa vacio y no se puede añadir nada, solo los iniciales
        //mutableMapOf() crea un nuevo mapa al que se le puede añadir nuevos elementos

        //añadir elementos
        myMap = mutableMapOf("Javier" to 1, "Pedro" to 2, "Jose" to 3)

        //añadir un solor valor
        myMap["Ana"] = 7
        myMap.put("Maria", 8)

        //actualizar dato
        myMap.put("Javier", 4)
        myMap["Javier"] = 5

        //acceso a un dato
        println(myMap["Javier"])

        //borrado de datos
        myMap.remove("Javier")
    }

    /*
    Aqui voy a estudiar los loops (bucles)
     */
    private fun loops(){
        //Bucles
        var myArray : List<String> = listOf("hola", "bienvenido", "me llamo javier")
        var myMap : MutableMap<String, Int> = mutableMapOf("javier" to 1, "pedro" to 2, "jose" to 3)

        //For
        for(myString in myArray){
            println(myString)
        }

        for(myElement in myMap){
            println("${myElement.key}-${myElement.value}")
        }

        //este for tiene en cuenta el 0
        for(x in 0..10){
            println(x)
        }

        //este for NO tiene en cuenta el 0
        for(x in 0 until 10){
            println(x)
        }

        //este for incrementa 2, es decir, coge de 2 en 2
        for(x in 0 .. 10 step 2){
            println(x)
        }

        //este for va de mas a menos
        for(x in 0 downTo 10 step 3){
            println(x)
        }

        val myNumericArray = (0..20)
        for(myNum in myNumericArray){
            println(myNum)
        }

        //WHILE
        var x = 0;

        while(x < 10){
            println(x)
            x++
        }
    }

    /*
    Aqui voy a estudiar seguridad contra nulos
     */
    fun nullSafety(){
        var myString = "JavierGalan"
        //myString = null Esto daria un error de compilacion

        //variable null safety
        var mySafetyString : String? = "JavierGalan null safety"
        mySafetyString = null
        println(mySafetyString)

        mySafetyString = "Que haces?"

        //quiero imprimir cuando mi variable no sea nula
        /*if (mySafetyString != null) {
            println(mySafetyString!!)
        } else {
            println(mySafetyString)
        }*/

        // Safe call
        println(mySafetyString?.length)

        mySafetyString?.let {
            println(it) //fuerzo a que mi variable no sea nula
        } ?: run{
            println(mySafetyString) //ejecuta cuando sea nulo
        }
    }

    /*
    Aqui voy a estudiar funciones
     */
    fun funciones(){
        sayHello()

        sayMyName("Jose")
        sayMyName("Pedro")

        sayMyNameAndAge("Javier", 27)
        sayMyNameAndAge("Aurora", 26)

        val result = sumTwoNumbers(5, 10)
        println(result)
        println(sumTwoNumbers(10, sumTwoNumbers(5, 5)))
    }

    //funcion simple
    fun sayHello(){
        print("hola")
    }

    //funcion con un parametro de entrada
    fun sayMyName(name: String){
        println("HOla, mi  nombre es: $name")
    }

    fun sayMyNameAndAge(name: String, edad: Int){
        println("HOla, mi  nombre es: $name y mi edad es: $edad")
    }

    //funciones con un valor de retorno
    fun sumTwoNumbers(firstNumber: Int, secondNumber: Int) : Int{
        //esta funcion recibe dos parametros de entrada
        // ) : Int es el tipo de valor que retorna
        val sum = firstNumber + secondNumber

        return sum
    }

    /*
    aqui voy a estudiar las clases
     */
    fun clases(){
        val Javier = Programmer("Javier", 27, arrayOf(Programmer.Language.C, Programmer.Language.Js))
        println(Javier.name)
        Javier.code()

        val sara = Programmer("SAra", 19, arrayOf(Programmer.Language.Kotlin, Programmer.Language.Python), arrayOf(Javier))
        println(sara.age)
        sara.code()
        println("${sara.friends?.first()} es amigo de ${sara.name}")
    }
}