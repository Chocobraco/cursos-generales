import mysql.connector
from mysql.connector import Error

class DAO:
    def __init__(self):
        try:
            self.conexion=mysql.connector.connect(
                host="localhost",
                port=3306,
                user="javier",
                passwd="javier",
                db="crud_poo_python"
            )
            print("conexion establecida")
        except Error as ex:
            print(f"No se puede conectar a la bbdd. {ex}")

    def __str__(self):
        datos=self.consulta_clientes()
        aux=""
        for row in datos:
            aux=aux+str(row) + "\n"
        return aux

    def consulta_clientes(self):
        cur=self.conexion.cursor()
        cur.execute("SELECT * FROM clientes")
        datos=cur.fetchall()
        cur.close()
        return datos

    def insertar_cliente(self, codigo, nombre, ap, am, creditos):
        cur=self.conexion.cursor()
        sql=("INSERT INTO clientes(codigo, nombre, ap, am, creditos) VALUES(%s, %s, %s, %s, %s)")
        cur.execute(sql,(codigo, nombre, ap, am, creditos))
        n=cur.rowcount #==1 --> El elemento ha sido insertado
        self.conexion.commit()
        cur.close()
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

