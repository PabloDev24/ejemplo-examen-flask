from flask import Flask, render_template, request
from flask import flash
from flask_wtf.csrf import CSRFProtect
import forms

app = Flask(__name__)
app.secret_key='clave secreta'

csrf=CSRFProtect(app)


@app.route("/")
def index():
    return render_template("index.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = forms.userForm(request.form)
    if request.method == 'POST' and form.validate():
        print("Usuario: {}".format(form.user.data))
        print("Contraseña: {}".format(form.password.data))
    return render_template('login.html', form=form)
    


if __name__ == '__main__':
    csrf.init_app(app)
    app.run(debug=True)