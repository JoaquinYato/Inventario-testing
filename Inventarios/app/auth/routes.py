from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash

from . import auth_bp
from .forms import RegistroForm, LoginForm
from app.extensions import db
from app.models import Trabajador


@auth_bp.route('/registro', methods=['GET', 'POST'])
def registro():
    form = RegistroForm()
    if form.validate_on_submit():
        # Verificar que el DNI no esté registrado
        existe = Trabajador.query.filter_by(dni=form.dni.data).first()
        if existe:
            flash('El DNI ya está registrado.', 'danger')
            return render_template('auth/registro.html', form=form)

        trabajador = Trabajador(
            dni           = form.dni.data,
            nombre        = form.nombre.data,
            apellido      = form.apellido.data,
            password_hash = generate_password_hash(form.password.data)
        )
        db.session.add(trabajador)
        db.session.commit()
        flash('Cuenta creada exitosamente. Inicia sesión.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/registro.html', form=form)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        trabajador = Trabajador.query.filter_by(dni=form.dni.data).first()

        if not trabajador or not check_password_hash(trabajador.password_hash, form.password.data):
            flash('DNI o contraseña incorrectos.', 'danger')
            return render_template('auth/login.html', form=form)

        if not trabajador.activo:
            flash('Tu cuenta está desactivada.', 'warning')
            return render_template('auth/login.html', form=form)

        login_user(trabajador)
        return redirect(url_for('main.dashboard'))

    return render_template('auth/login.html', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))