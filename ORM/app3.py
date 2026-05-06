# Relaciones N - M con ORM
from flask import Flask

from flask_sqlalchemy import SQLAlchemy

app= Flask (__name__)

# Configuracion de SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI']= "sqlite:///school.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)

#Definicion de modelos n - m escenario (B)
#Tabla intermedia
student_course = db.Table(
    "student_course",
    db.Column("student_id",db.Integer,db.ForeignKey("students.id"), primary_key=True),
    db.Column("course_id",db.Integer,db.ForeignKey("courses.id"), primary_key=True)
)

class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String,nullable=False)
    
    courses = db.relationship("Course",secondary=student_course,back_populates="students")
    

def __repr__(self):
    return f"<Estudiante: nombre={self.name}>"   


class Course(db.Model):
    __tablename__ = "courses"
    id = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(100),nullable=False) 
    
    students = db.relationship("Student",secondary=student_course,back_populates="courses")
    
    def __repr__(self):
        return f"<Curso: titulo={self.title}>"



#Inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creadas exitosamente")

#Insertaar registross
def insert_data():
    with app.app_context():
        #crear estudiantes
        s1 = Student(name="Bruno Diaz")
        s2 = Student(name="Santiago Valencia")
        s3 = Student(name="Sofia Paco")
        
        #crear cursos
        c1 = Course(title="Python")
        c2 = Course(title="Javascript")
        c3 = Course(title="React")
        
        s1.courses.extend([c1,c2]) # Registro de Bruno a Python y Javascript
        s2.courses.append(c2) # Registro de Santiago a Javascript
        s3.courses.extend([c1,c3]) # Registro de Sofia a Python y React
        
        
        db.session.add_all([s1,s2,s3,c1,c2,c3])
        db.session.commit()
        print("Estudiantes y cursos insertados correctamente")

def query_data():
    with app.app_context():
        print("\nListado de estudiantes y cursos")
        students = Student.query.all()
        for s in students:
            print(f"\n{s.name} esta inscrito en: ")
            for c in s.courses:
                print(f"\n - {c.title}")
        
        print("\nListado de cursos y sus estudiantes")
        courses = Course.query.all()
        for c in courses:
            print(f"{c.title} tiene inscritos a: ")
            for s in c.students:
                print(f"\n - {s.name}")

#actualizacion de relaciones
def update_relations():
    with app.app_context():
        print("\n Agregamos un curso a un estudiante")
        estu = Student.query.filter_by(id=1).first()
        curso = Course.query.filter_by(id=2).first()
        
        if estu and curso:
            estu.courses.append(curso)
            db.session.commit()
            print("Inscripcion actualizada")

#eliminar inscripcion
def delete_relation():
    with app.app_context():
        print("\nEliminacion de la inscripcion de un curso")
        estu = Student.query.filter_by(id=1).first()
        curso = Course.query.filter_by(id=3).first()
        
        if estu and curso:
            estu.courses.remove(curso)
            db.session.commit()
            print("Se elimino la inscripcion")

if __name__ == "__main__":
    init_db()
    insert_data()
    update_relations()
    delete_relation()
    query_data()
