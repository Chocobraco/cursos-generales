/* HERENCIA
        -Definicion: La herencia de clases nos va a permitir crear clases 
    tomando las propiedades y metodos de otras clases.

*/

class Usuario{
    constructor(usuario, pass){
        this.usuario = usuario;
        this.pass = pass;
    }

    obtenerPost(){
        const post = ['post1', 'post2'];
        return post;
    }
}

//herencia:
class Moderador extends Usuario{
    constructor(usuario, pass, permisos){
        super(usuario, pass);
        this.permisos = permisos;
    }
    borrarPost(id){
        if(this.permisos.includes('borrar')){
            console.log(`El post con el id ${id}ha sido borrado`);
        }else{
            console.log('No tienes los permisos para borrar post')
        }
    }
}

const usuario = new Usuario('Javier', '123');
console.log(usuario.obtenerPost);

const usuario2 = new Moderador('Luis', '567' ['borrar', 'editar']);
console.log(usuario.obtenerPost);
console.log(usuario2.permisos);
console.log(borrarPost(7));
