import sqlite3

conn = sqlite3.connect('instituto.db')

conn.execute('''
    CREATE TABLE IF NOT EXISTS cursos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
''')

conn.execute ('''
    INSERT INTO cursos (descripcion, horas) 
    VALUES ('Java', 20), ('Física', 30), ('Química', 35), ('Matemáticas', 40)
''')

conn.commit()

#conn.execute("DROP TABLE IF EXISTS estudiantes")
conn.execute('''
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellido TEXT NOT NULL, 
        fecha_nacimiento DATE NOT NULL
)
''')

conn.execute ('''
    INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento) 
    VALUES ('Diana', 'Canaviri', '2001-09-11'),('Juan', 'Pérez', '2000-01-01'), ('María', 'Gómez', '1999-05-15'), ('Pedro', 'López', '2001-12-10')
''')

conn.commit()


conn.execute('''
    CREATE TABLE IF NOT EXISTS inscripciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
)
''')

conn.execute ('''
    INSERT INTO inscripciones (fecha, curso_id, estudiante_id) 
    VALUES ('2026-04-14', 1, 1),('2023-01-01', 2, 2), ('2023-01-01', 3, 3),('2023-01-01', 4, 4)
''')

conn.commit()

print ("\n Cursos:")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)

print ("\nEstudiantes:")
cursor = conn.execute("SELECT * FROM estudiantes")
for row in cursor:
    print(row)

print ("\nInscripciones:")
cursor = conn.execute('''SELECT * FROM inscripciones''')
for row in cursor:
    print(row)