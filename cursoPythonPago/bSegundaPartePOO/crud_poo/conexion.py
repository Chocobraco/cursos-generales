#AQUI SE PONE TO LO QUE TENGA QUE VER CON LA BBDD

import mysql.connector
from mysql.connector import Error


#conectar con mysql
class Dao():
    def __init__(self):
        try:
            self.conexion = mysql.connector.connect(
                host="localhost",
                port=3306,
                user="javier",
                passwd="javier",
                database="crud_poo_python"
            )
            print("Conectado a la base de datos")
        except Error as e:
            print(f"No se puedo conectar con la bbdd. Error: {e}")

    def listarClientes(self):
        if self.conexion.is_connected():
            try:
                cliente=self.conexion.cursor() #cursor es una palabra clave
                cliente.execute("SELECT * FROM clientes ORDER BY codigo ASC")
                resultado=cliente.fetchall() #guarda en una lista,tupla,directorio
                return resultado
            except Error as e:
                print(f"No se puedo conectar con la bbd. Error: {e}")

    def mostrarClientes(self, nombre):
        if self.conexion.is_connected():
            try:
                cliente=self.conexion.cursor()
                sql = ("SELECT * FROM clientes WHERE nombre = %s")
                cliente.execute(sql, (nombre,))
                resultado=cliente.fetchall()
                return resultado
            except Error as e:
                print(f"No se puedo conectar con la bbd. Error: {e}")

    def insertarCliente(self, nombre, ap, am, creditos):
        filas=0
        if self.conexion.is_connected():
            try:
                cliente=self.conexion.cursor()
                sql = ("INSERT INTO clientes (nombre, ap, am, creditos) VALUES (%s, %s, %s, %s)")
                valores = (nombre, ap, am, creditos)
                cliente.execute(sql, valores)
                self.conexion.commit()
                filas+=1
                if filas > 0:
                    print("Cliente insertado correctamente")
                else:
                    print("No se puedo insertar cliente en la bbd")
            except Error as e:
                print(f"No se puedo conectar con la bbd. Error: {e}")

    def actualizarCliente(self, nombre, creditos):
        filas = 0
        if self.conexion.is_connected:
            try:
                cliente = self.conexion.cursor()
                sql = "UPDATE clientes SET creditos=%s WHERE nombre=%s"
                cliente.execute(sql, (creditos, nombre))
                self.conexion.commit()
                filas += 1
                if filas > 0:
                    print(f"Usuario con nombre: {nombre} ha sido actualizado correctamente")
                else:
                    print(f"Error al insertar el cliente")
            except Error as e:
                print(f"No se ha podido conectar a la bbdd. Error: {e}")

    def borrarCliente(self, nombre):
        filas = 0
        if self.conexion.is_connected():
            try:
                cliente = self.conexion.cursor()
                sql = "DELETE FROM clientes WHERE nombre=%s"
                cliente.execute(sql, (nombre,))
                self.conexion.commit()
                filas += 1
                if filas > 0:
                    print("Cliente registrado correctamente")
                else:
                    print("No se puedo insertar cliente en la bbd")
            except Error as e:
                print(f"No se puedo borrar con la bbd. Error: {e}")

