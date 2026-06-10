from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///peliculas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# CREAR LA BASE DE DATOS
db = SQLAlchemy(app)

# CREAMOS LA CLASE
Column = db.Column

class Pelicula(db.Model):
    __tablename__ = "peliculas"

    id = Column(db.Integer, primary_key=True)
    titulo = Column(db.String(100), nullable=False)
    genero = Column(db.String(50), nullable=False)
    calificacion = Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion,
        }


# CREAMOS LAS RUTAS
@app.route("/")
def home():
    return jsonify({
        "message": "Bienvenido al Sistema de Películas"
    })


# OBTENER TODAS LAS PELÍCULAS
@app.route("/peliculas", methods=["GET"])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([p.to_dict() for p in peliculas])


# OBTENER UNA PELÍCULA POR ID
@app.route("/peliculas/<int:id>", methods=["GET"])
def get_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if pelicula:
        return jsonify(pelicula.to_dict())
    else:
        return jsonify({"Error": "No existe la película solicitada"}), 400


# AGREGAR UNA PELÍCULA
@app.route("/peliculas", methods=["POST"])
def add_pelicula():
    data = request.get_json()

    nueva_pelicula = Pelicula(
        titulo=data["titulo"],
        genero=data["genero"],
        calificacion=data["calificacion"]
    )

    db.session.add(nueva_pelicula)
    db.session.commit()

    return jsonify(nueva_pelicula.to_dict()), 201


# ACTUALIZAR UNA PELÍCULA
@app.route("/peliculas/<int:id>", methods=["PUT"])
def update_pelicula(id):
    data = request.get_json()
    pelicula = Pelicula.query.get(id)

    if pelicula:
        pelicula.titulo = data.get("titulo")
        pelicula.genero = data.get("genero")
        pelicula.calificacion = data.get("calificacion")

        db.session.commit()

        return jsonify(pelicula.to_dict())
    else:
        return jsonify({"Error": "No existe la película solicitada"}), 400


# ELIMINAR UNA PELÍCULA
@app.route("/peliculas/<int:id>", methods=["DELETE"])
def delete_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if pelicula:
        db.session.delete(pelicula)
        db.session.commit()

        return jsonify({"message": "Película eliminada"})
    else:
        return jsonify({"Error": "Película no encontrada para eliminar"}), 400


# INICIAMOS LA APLICACIÓN
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)