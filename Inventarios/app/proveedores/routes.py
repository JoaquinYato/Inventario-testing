# app/proveedores/routes.py
from flask import render_template, redirect, url_for, flash
from flask_login import login_required
from flask_wtf import FlaskForm
from . import proveedores_bp
from .forms import ProveedorForm
from ..models import Proveedor
from ..extensions import db

class EmptyForm(FlaskForm):
    pass

@proveedores_bp.route('/')
@login_required
def index():
    proveedores = Proveedor.query.order_by(Proveedor.nombre).all()
    form = EmptyForm()
    return render_template('proveedores/index.html', proveedores=proveedores, form=form)

@proveedores_bp.route('/agregar', methods=['GET', 'POST'])
@login_required
def agregar():
    form = ProveedorForm()
    if form.validate_on_submit():
        existe = Proveedor.query.filter_by(nombre=form.nombre.data).first()
        if existe:
            flash('Ya existe un proveedor con ese nombre.', 'danger')
            return render_template('proveedores/form.html', form=form)

        proveedor = Proveedor(
            nombre    = form.nombre.data,
            telefono  = form.telefono.data or None,
            direccion = form.direccion.data or None
        )
        db.session.add(proveedor)
        db.session.commit()
        flash('Proveedor registrado correctamente.', 'success')
        return redirect(url_for('proveedores.index'))

    return render_template('proveedores/form.html', form=form)

@proveedores_bp.route('/<int:id>/desactivar', methods=['POST'])
@login_required
def desactivar(id):
    proveedor = Proveedor.query.get_or_404(id)
    proveedor.activo = False
    db.session.commit()
    flash(f'Proveedor "{proveedor.nombre}" desactivado.', 'warning')
    return redirect(url_for('proveedores.index'))
