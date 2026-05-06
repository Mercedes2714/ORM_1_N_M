from flask import Flask

from flask_sqlalchemy import SQLAlchemy

app= Flask (__name__)


app.config['SQLALCHEMY_DATABASE_URI']= "sqlite:///tutorial.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#Definicion del modelo
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False, unique=True)
    
    # Mostrar los valores que tiene las diferentes propiedades
    def __repr__(self):
        return f"<user(name='{self.name}', email='{self.email}')"
    
#Funcion para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")


#Operaciones CRUD
def insert_user():
    with app.app_context():
        #Instanciacion de objetos de tipo User
        user1 = User(name="Bethy Cari", email="mercedespaco@gmail.com")
        user2 = User(name= "Arely Valencia", email="arelyvalencia@gmail.com")
        user3 = User(name="Abdiel Paco", email="abdielpaco@gmail.com")
        user4 = User(name="Abigail Valencia", email="abigailvalen@gmail.com")

        #adicion de objetos(registros en la tabla)
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)
        db.session.add(user4)

        #consolida los cambios en la base de datos
        db.session.commit()
        print("Usuarios insertados")


#Consultas a la base de datos
def query_users():
    with app.app_context():
        #consultar todo los registros de una tabla
        print("Listado de usuarios")
        users = User.query.all()
        for item in users:
            print(item)

        #Consultas que cumplan cierta condicion
        print("Listado de registros")
        filtrados = User.query.filter(User.id >= 2). all()
        for item in filtrados:
            print(item)
        
        
        #consulta de un solo usuario
        print("Obtener un solo registro")
        user = User.query.filter_by(id=1).first()
        if user:
            print(user)
        else:
            print("Usuario no encontrado")


def update_user():
    with app.app_context():
        print("\nActualizacion de un registro")
        user = User.query.filter_by(id=1).first()
        if user:
            user.name = "Mercedes Paco"
            user.email = "mercedescari@gmail.com"
            
            #consolida los cambios en la base de datos
            db.session.commit()
            print("Usuario actualizado: ", user)
        else:
            print("Usuario no encontrado")

def delete_user():
    with app.app_context():
        print("\nEliminacion de registros")
        user = User.query.filter_by(id=3).first()
        if user:
            db.session.delete(user)
            #consolidamos los cambios en la base de datos
            db.session.commit()
            print("Usuario eliminado satisfactoriamente")
        else:
            print("Usuario no encontrado")


if __name__ == "__main__":
    init_db()
    insert_user()
    query_users()
    update_user()
    delete_user()