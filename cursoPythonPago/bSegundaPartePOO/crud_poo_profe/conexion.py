# Todo lo que tenga que ver con Base de Datos Mysql
# Conexiones, consultas etc

# pip install mysql-connector-python
import mysql.connector
from mysql.connector import Error


# conectadno con Mysql
class DAO():
    def __init__(self):
        try:
            self.conexion = mysql.connector.connect(
                host="localhost",
                port=3306,
                user="javier",
                password="javier",
                db="crud_poo_python"
            )
            print("Conectado con Exito")
        except Error as ex:
            print(f"No se pudo conectar con la Base de Datos error {ex}")

    def ListarClientesP(self):
        if self.conexion.is_connected():  # Estas Conectado
            try:
                cliente = self.conexion.cursor()  # Cursor es palabra clave
                cliente.execute("SELECT * FROM clientes ORDER BY codigo ASC")
                resultados = cliente.fetchall()  # Guardar en un Array Lista,tupla,directoris ["codigo","nom",etc]
                return resultados
            except Error as ex:
                print(f"No se pudo Lista Clientes Except {ex}")

    def registrarClientes(self, curso):
        if self.conexion.is_connected():
            try:
                cliente = self.conexion.cursor()
                sql = ("INSERT INTO clientes (codigo,nombre,ap,am,creditos) VALUES (%s,%s,%s,%s,%s)")
                cliente.execute(sql, curso)
                self.conexion.commit()  # ejeucta el código
                print("Registro guardado correctamente")
            except Error as ex:
                print(f"No se pudo Registrar Except {ex}")

    def actualizarCliente(self, clientes):
        if self.conexion.is_connected():
            try:
                cliente = self.conexion.cursor()
                sql = "UPDATE clientes SET nombre=%s, ap=%s , am=%s ,creditos=%s WHERE codigo=%s"
                cliente.execute(sql, clientes)
                self.conexion.commit()
                print("Registro Actualizado correctamente")
            except Error as ex:
                print(f"No se pudo Actualizar Except conexion {ex}")

    def EliminarCurso(self, curso_eliminar):
        # print(f"Datos Recibidos {curso}")
        if self.conexion.is_connected():
            try:
                cliente = self.conexion.cursor()
                print(f"Llego a conexion {curso_eliminar}")
                sql = f"DELETE FROM clientes where codigo={curso_eliminar}"
                cliente.execute(sql)
                self.conexion.commit()
                print("Registro Elimnado correctamente")
            except Error as ex:
                print(f"No se pudo Eliminar Except Conexion{ex}")

# ci=DAO()
# print(ci.ListarClientesP())