from wtforms import Form, StringField
from wtforms import EmailField
from wtforms import validators
from wtforms import IntegerField, PasswordField, FloatField

class userForm(Form):
    user = StringField('Usuario', [validators.DataRequired(message='Campo requerido')])
    password = PasswordField('Contraseña', [validators.DataRequired(message='Campo requerido')])
