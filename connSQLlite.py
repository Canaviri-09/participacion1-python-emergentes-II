import sqlite3
conn = sqlite3.connect('instituto.db')
#PARA ACTUALIZAR LA BASE DE DATOS: cursor.commit()
cursor = conn.cursor()
cursor.execute("SELECT * FROM estudiantes")

filas = cursor.fetchall()
for fila in filas:
    print(fila)
    
cursor.close()
conn.close()