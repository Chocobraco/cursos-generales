import mysql.connector
from mysql.connector import Error

class DAO():
    def __init__(self):
        try:
            self.conexion=mysql.connector.connect(
                host="localhost",
                port=3306,
                user="javier",
                password="javier",
                database="crud_poo_python"
            )
            print("Conectado a la base de datos")
        except Error as error:
            print(f"Se ha producido un error: {error}")

    def __str__(self):
        datos=self.consulta_clientes()
        resultado=""
        for row in datos:
            resultado=resultado+str(row) + "\n"
        return resultado

    def consulta_clientes(self):
        cursor=self.conexion.cursor()
        cursor.execute("SELECT * FROM cliente")
        resultado=cursor.fetchall()
        cursor.close()
        return resultado

    def insertar_clientes(self, codigo, nombre,ap, am, creditos):
        cursor=self.conexion.cursor()
        sql=("INSERT INTO clientes(codigo, nombre, ap, am, creditos) VALUES(%s, %s, %s, %s, %s)")
        cursor.execute(sql,(codigo, nombre, ap, am, creditos))
        n=cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return n

    def elimina_cliente(self, codigo):
        cur=self.conexion.cursor()
        sql=("DELETE FROM clientes WHERE codigo=%s")
        cur.execute(sql,(codigo))
        n=cur.rowcount
        self.conexion.commit()
        cur.close()
        return n

    def modifica_clientes(self, nombre, ap, am, creditos, codigo):
        cur=self.conexion.cursor()
        sql=("UPDATE clientes SET (nombre=%s, ap=%s, am=%s, creditos=%s) WHERE codigo=%s")
        cur.execute(sql, (nombre, ap, am, creditos, codigo))
        n=cur.rowcount
        self.conexion.commit()
        cur.close()
        return n
