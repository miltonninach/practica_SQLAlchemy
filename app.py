from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///libreria.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

libro_genero = db.Table(
    'libro_genero',

    db.Column(
        'libro_id',
        db.Integer,
        db.ForeignKey('libros.id'),
        primary_key=True
    ),

    db.Column(
        'genero_id',
        db.Integer,
        db.ForeignKey('generos.id'),
        primary_key=True
    )
)

class Autor(db.Model):

    __tablename__ = 'autores'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    nacionalidad = db.Column(
        db.String(100),
        nullable=False
    )

    # RELACION 1-N
    libros = db.relationship(
        'Libro',
        back_populates='autor',
        cascade='all, delete-orphan'
    )

    def __repr__(self):

        return f"Autor('{self.nombre}', '{self.nacionalidad}')"


class Libro(db.Model):

    __tablename__ = 'libros'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    titulo = db.Column(
        db.String(150),
        nullable=False
    )

    anio = db.Column(
        db.Integer,
        nullable=False
    )

    # FOREIGN KEY
    autor_id = db.Column(
        db.Integer,
        db.ForeignKey('autores.id')
    )

    # RELACION MUCHOS A UNO
    autor = db.relationship(
        'Autor',
        back_populates='libros'
    )

    # RELACION N-M
    generos = db.relationship(
        'Genero',
        secondary=libro_genero,
        back_populates='libros'
    )

    def __repr__(self):

        return f"Libro('{self.titulo}', {self.anio})"

class Genero(db.Model):

    __tablename__ = 'generos'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    # RELACION N-M
    libros = db.relationship(
        'Libro',
        secondary=libro_genero,
        back_populates='generos'
    )

    def __repr__(self):

        return f"Genero('{self.nombre}')"


def init_db():

    with app.app_context():

        db.create_all()

        print("Base de datos creada")


def insertar_datos():

    with app.app_context():

        # AUTORES
        autor1 = Autor(
            nombre="Gabriel Garcia Marquez",
            nacionalidad="Colombiano"
        )

        autor2 = Autor(
            nombre="Isaac Asimov",
            nacionalidad="Ruso-Estadounidense"
        )

        autor3 = Autor(
            nombre="Mario Vargas Llosa",
            nacionalidad="Peruano"
        )

        # GENEROS
        genero1 = Genero(nombre="Ficcion")
        genero2 = Genero(nombre="Ciencia")
        genero3 = Genero(nombre="Historia")
        genero4 = Genero(nombre="Tecnologia")

        # LIBROS
        libro1 = Libro(
            titulo="Cien Años de Soledad",
            anio=1967,
            autor=autor1
        )

        libro2 = Libro(
            titulo="Cronica de una Muerte Anunciada",
            anio=1981,
            autor=autor1
        )

        libro3 = Libro(
            titulo="Fundacion",
            anio=1951,
            autor=autor2
        )

        libro4 = Libro(
            titulo="Yo Robot",
            anio=1950,
            autor=autor2
        )

        libro5 = Libro(
            titulo="La Ciudad y los Perros",
            anio=1963,
            autor=autor3
        )

        # ASOCIAR GENEROS
        libro1.generos.append(genero1)

        libro2.generos.append(genero1)
        libro2.generos.append(genero3)

        libro3.generos.append(genero2)

        libro4.generos.append(genero2)
        libro4.generos.append(genero4)

        libro5.generos.append(genero1)
        libro5.generos.append(genero3)

        # GUARDAR
        db.session.add_all([
            autor1, autor2, autor3,
            genero1, genero2, genero3, genero4,
            libro1, libro2, libro3, libro4, libro5
        ])

        db.session.commit()

        print("Datos insertados")

def consultar_datos():

    with app.app_context():

        print("\nAUTORES Y SUS LIBROS")

        autores = Autor.query.all()

        for autor in autores:

            print(f"\n{autor.nombre}")

            for libro in autor.libros:

                print(f"{libro.titulo}")


        print("\nGENEROS Y SUS LIBROS")

        generos = Genero.query.all()

        for genero in generos:

            print(f"\n{genero.nombre}")

            for libro in genero.libros:

                print(f"{libro.titulo}")

def actualizar_datos():

    with app.app_context():

        print("\nACTUALIZANDO LIBRO")

        libro = Libro.query.filter_by(id=1).first()

        if libro:

            libro.titulo = "Cien Años de Soledad - Edicion Especial"

            db.session.commit()

            print("Libro actualizado")

        else:

            print("Libro no encontrado")



def eliminar_datos():

    with app.app_context():

        print("\nELIMINANDO AUTOR")

        autor = Autor.query.filter_by(id=1).first()

        if autor:

            db.session.delete(autor)

            db.session.commit()

            print("Autor eliminado en cascada")

        else:

            print("Autor no encontrado")


if __name__ == '__main__':
    init_db()
    insertar_datos()
    consultar_datos()
    actualizar_datos()
    consultar_datos()
    eliminar_datos()
    consultar_datos()