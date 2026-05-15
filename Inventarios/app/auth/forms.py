from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo


class RegistroForm(FlaskForm):
    dni      = StringField('DNI', validators=[DataRequired(), Length(min=8, max=8)])
    nombre   = StringField('Nombre', validators=[DataRequired(), Length(max=80)])
    apellido = StringField('Apellido', validators=[DataRequired(), Length(max=80)])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    confirm  = PasswordField('Confirmar contraseña', validators=[DataRequired(), EqualTo('password', message='Las contraseñas no coinciden')])
    submit   = SubmitField('Registrarse')


class LoginForm(FlaskForm):
    dni      = StringField('DNI', validators=[DataRequired(), Length(min=8, max=8)])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    submit   = SubmitField('Ingresar')