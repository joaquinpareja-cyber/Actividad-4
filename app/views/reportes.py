from flask import request
from app.extensions import db
from flask_appbuilder import BaseView, expose
from app.models.categoria import Categoria
from app.models.receta import Receta

class ReporteSimpleView(BaseView):

    @expose("/", methods=["GET", "POST"])
    def list(self):
        categorias = db.session.query(Categoria).all()
        categoria_seleccionada = None
        recetas = []

        if request.method == "POST":
            cat_id = request.form.get("cat_id")
            if cat_id:  # ✅ Si se selecciona una categoría específica
                categoria_seleccionada = db.session.query(Categoria).get(int(cat_id))
                recetas = db.session.query(Receta).filter_by(categoria_id=int(cat_id)).all()
            else:  # ✅ Si NO se selecciona nada, mostrar todas las recetas
                recetas = db.session.query(Receta).all()

        return self.render_template(
            "reportes.html",
            categorias=categorias,
            categoria_seleccionada=categoria_seleccionada,
            recetas=recetas
        )
