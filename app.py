#Nombre: Ednovi Yhosiney Gutierrez Choquehuanca
import sqlite3
conn = sqlite3.connect("instituto.db")
conn.execute(
    """
    create table if not exists cursos(
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
    """
)
conn.execute(
    """
    create table if not exists estudiantes(
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    )
    
    """
)
conn.execute(
    """
    create table if not exists inscripciones(
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY(estudiante_id) REFERENCES estudiantes(id)
    )
    """
)
conn.execute(
    """
    insert into inscripciones(fecha,estudiante_id,curso_id)
    values('2024-10-31',1,2)
    """
)
conn.commit()

#conn.execute(
#   """
#    insert into cursos(descripcion,horas)
#    values('Python de 0 a Experto',40)
#    """
#)

#conn.execute(
#    """
#    insert into estudiantes(nombre, apellidos, fecha_nacimiento )
#    values('Bruno','Diaz','1980-12-20') 
#    """
#)
#conn.commit()
print("\nCursos")
cursor = conn.execute("select * from cursos")
for row in cursor:
    print(row)
print("\nEstudiantes")
cursor = conn.execute("select * from estudiantes")
for fila in cursor:
    print(fila)
print("\nInscripciones")
cursor = conn.execute("select * from inscripciones")
for fila in cursor:
    print(fila)