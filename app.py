
from flask import Flask, app, render_template, session, redirect, request, url_for

import cryptography
import data
import database_manager

app = Flask(__name__)
app.secret_key = 'g@ru45/656c#56d'


@app.route('/')
def main_page():
    return render_template("index.html")


@app.route('/register', methods=['GET', 'POST'])
def register_form():
    if request.method == 'POST':
        database_manager.add_info_to_database({
            "username": request.form.get("username"),
            "password": cryptography.hash_password(request.form.get("password"))
        })
        return redirect(url_for('main_page'))
    return render_template("register.html")


@app.route('/profile', methods=['GET', 'POST'])
def profile_form():
    if request.method == 'POST':
        session.pop(
            "username"
        )
        return redirect(url_for('main_page'))
    return render_template('profile.html')


@app.route('/login', methods=['GET', 'POST'])
def login_form():
    if request.method == 'POST':
        info = {
            "username": request.form.get("username"),
            "password": request.form.get("password")
        }
        user = database_manager.check_info(info)
        if user:
            if cryptography.verify_password(info["password"], user['password']):
                session.update({
                    "username": user['username']
                })
                return redirect(url_for('profile_form'))
            return render_template('login_form.html', message='Incorrect Password')
        return render_template('login_form.html', message='Incorrect Username.')
    return render_template("login_form.html")


@app.route('/logout')
def logout():
    session.pop('email', None)
    return redirect('/')


if __name__ == "__main__":
    app.run(
        debug=True
            )
