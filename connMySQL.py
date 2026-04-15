import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="usuario",
    password="contraseña",
    database="base_de_datos"
)
if conn.is_connected():
    print("Conexión exitosa a la base de datos MySQL")
conn.close()

