# app/inventario/routes.py
from flask import render_template, redirect, url_for, flash
from flask_login import login_required
from . import inventario_bp
from .forms import MovimientoForm
from ..models import Producto, Proveedor, MovimientoStock
from ..extensions import db

@inventario_bp.route('/')
@login_required
def index():
    movimientos = MovimientoStock.query\
        .order_by(MovimientoStock.fecha.desc())\
        .all()
    return render_template('inventario/index.html', movimientos=movimientos)

@inventario_bp.route('/registrar', methods=['GET', 'POST'])
@login_required
def registrar():
    form = MovimientoForm()

    form.producto_id.choices = [
        (p.id, p.nombre) for p in Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    ]
    form.proveedor_id.choices = [(0, '— Ninguno —')] + [
        (p.id, p.nombre) for p in Proveedor.query.filter_by(activo=True).order_by(Proveedor.nombre).all()
    ]

    if form.validate_on_submit():
        producto = Producto.query.get_or_404(form.producto_id.data)
        cantidad = form.cantidad.data

        if form.tipo.data == 'salida':
            # Stock en 0
            if producto.stock == 0:
                flash(f'"{producto.nombre}" no tiene stock disponible.', 'danger')
                return render_template('inventario/form.html', form=form)

            # Stock insuficiente
            if cantidad > producto.stock:
                flash(f'Stock insuficiente. Stock actual: {producto.stock}', 'danger')
                return render_template('inventario/form.html', form=form)

        # Actualizar stock
        if form.tipo.data == 'entrada':
            producto.stock += cantidad
        else:
            producto.stock -= cantidad

        db.session.commit()
        flash('Movimiento registrado correctamente.', 'success')
        return redirect(url_for('inventario.index'))

    return render_template('inventario/form.html', form=form)