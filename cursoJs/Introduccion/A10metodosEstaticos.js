class Usuario{
    constructor(nombre, correo){
        this.nombre = nombre;
        this.correo = correo;
    }

    static borrar(id_usuario){
        console.log(`El usuario con el id: ${id_usuario} ha sido borrado
            de la bbdd.`);
    }

    static registrados = 1000;
}

// const usuario = new Usuario('Javier', 'javier@correo.com');
// console.log(usuario.borrarUsuario(1));
Usuario.borrar(1);
console.log(Usuario.registrados);