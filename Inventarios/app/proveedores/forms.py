# app/proveedores/forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Optional

class ProveedorForm(FlaskForm):
    nombre    = StringField('Nombre',    validators=[DataRequired(), Length(max=150)])
    telefono  = StringField('Teléfono',  validators=[Optional(), Length(max=20)])
    direccion = TextAreaField('Dirección', validators=[Optional()])
    submit    = SubmitField('Guardar')

class EmptyForm(FlaskForm):
    pass