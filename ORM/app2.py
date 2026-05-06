# Relaciones 1 - N con ORM
from flask import Flask

from flask_sqlalchemy import SQLAlchemy

app= Flask (__name__)

# Configuracion de SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI']= "sqlite:///blog.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Declaracion para usar SQLAlchemy
db = SQLAlchemy(app)

#Definicion de modelos
class User(db.Model):
    __tablename__="users"
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False, unique=True)
    
    
    posts = db.relationship('Post', back_populates='user', cascade="all, delete-orphan")
    

# Mostrar los valores que tiene las diferentes propiedades
    def __repr__(self):
        return f"Usuario(name='{self.name}', email='{self.email}')"

class Post(db.Model):
    __tablename__="posts"
    id = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    #Llave foranea
    user_id = db.Column(db.Integer,db.ForeignKey('users.id'))


    user = db.relationship('User', back_populates='posts')
    
    
# Mostrar los valores que tiene las diferentes propiedades
    def __repr__(self):
        return f"POST: title:{self.title} user: {self.user.name} email: {self.user.email} "
    
      
 #Funcion para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")
        
#Operaciones CRUD
def insert_data():
    with app.app_context():  
        #Instanciacion de objetos de tipo User
        user1 = User(name="Bethy Cari", email="mercedespaco@gmail.com")
        user2 = User(name= "Arely Valencia", email="arelyvalencia@gmail.com")
        user3 = User(name="Abdiel Paco", email="abdielpaco@gmail.com")

        #Crear objeto de entrada
        post1 = Post(title="Primer post de Bethy",
                     content="Primera publicacion de Bethy",
                     user=user1)
        post2 = Post(title="Segundo post de Bethy",
                     content="Segunda publicacion de Bethy",
                     user=user1)
        post3 = Post(title="Primer post de Arely",
                     content="Entrada uno de Arely",
                     user=user2)
        post4 = Post(title="Primera entrada de Abdiel",
                     content="Entrada uno de Abdiel",
                     user=user3)
        db.session.add_all([user1,user2,user3,post1,post2,post3,post4])
        db.session.commit()
        print("Usuarios y entradas insertadas")



def query_data():
    with app.app_context():
        print("\nListado de usuarios y sus publicacion")
        #obtener todos los registros
        users = User.query.all()
        for user in users:
            print(user)
            for post in user.posts:
                print(post)

def update_data():
    with app.app_context():
    #Actualizar post
        print("\nActualizando una publicacion")
        post = Post.query.filter_by(id=3).first()
        if post:
            post.content = "Entrada ACTUALIZADA de Arely"
            db.session.commit()
            print("\nEntrada actualizada exitosamente")


def delete_data():
    #Eliminar un usuario y sus publicaciones
    with app.app_context():
        print("\n Eliminar usuarios en cascada")
        user = User.query.filter_by(id=1).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("\n Usuario eliminado")
        else:
            print("\nUsuario no encontrado")
  
if __name__ == "__main__":
    #init_db()
    #insert_data()
    # update_data()
    delete_data()
    query_data()
