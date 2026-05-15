import os
import unicodedata
from flask import render_template, redirect, url_for, flash, current_app
from flask_login import login_required

from . import productos_bp
from .forms import ProductoForm, DesactivarForm
from app.extensions import db
from app.models import Producto


def limpiar_nombre(texto):
    normalizado = unicodedata.normalize('NFKD', texto)
    return ''.join(c for c in normalizado if not unicodedata.combining(c))


def guardar_imagen(archivo, nombre_producto):
    extension      = archivo.filename.rsplit('.', 1)[1].lower()
    nombre_limpio  = limpiar_nombre(nombre_producto).strip().lower().replace(' ', '_')
    nombre_archivo = f"{nombre_limpio}.{extension}"
    ruta           = os.path.join(current_app.root_path, 'static', 'uploads', nombre_archivo)
    archivo.save(ruta)
    return nombre_archivo

@productos_bp.route('/productos')
@login_required
def listar():
    productos       = Producto.query.filter_by(activo=True).all()
    form_desactivar = DesactivarForm()
    return render_template('productos/lista.html', productos=productos, form_desactivar=form_desactivar)

@productos_bp.route('/productos/registrar', methods=['GET', 'POST'])
@login_required
def registrar():
    form = ProductoForm()
    if form.validate_on_submit():
        existe = Producto.query.filter_by(nombre=form.nombre.data).first()
        if existe:
            flash('Ya existe un producto con ese nombre.', 'danger')
            return render_template('productos/registrar.html', form=form)

        imagen_url = None
        if form.imagen.data:
            imagen_url = guardar_imagen(form.imagen.data, form.nombre.data)

        producto = Producto(
            nombre        = form.nombre.data,
            descripcion   = form.descripcion.data,
            categoria     = form.categoria.data,
            marca         = form.marca.data,
            precio_compra = form.precio_compra.data,
            moneda        = form.moneda.data,
            imagen_url    = imagen_url
        )
        db.session.add(producto)
        db.session.commit()
        flash('Producto registrado exitosamente.', 'success')
        return redirect(url_for('productos.listar'))

    return render_template('productos/registrar.html', form=form)


@productos_bp.route('/productos/<int:id>/desactivar', methods=['POST'])
@login_required
def desactivar(id):
    producto = Producto.query.get_or_404(id)
    producto.activo = False
    db.session.commit()
    flash(f'Producto "{producto.nombre}" desactivado.', 'warning')
    return redirect(url_for('productos.listar'))