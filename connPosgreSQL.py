import psycopg2

conn = psycopg2.connect(
    host="localhost",
    user="usuario",
    password="contraseña",
    database="base_de_datos"
)