from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from auth import Authenticator
from adresse_book import AdressBook
from contact import Contact

app = Flask(__name__)
app.secret_key = 'super_secret_key_student_project'

auth = Authenticator()
book = AdressBook()

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if auth.verify_credentials(username, password):
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('index'))
        else:
            flash("Identifiants incorrects", "error")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/')
def index():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    book.load_contacts()
    return render_template('index.html', contacts=book.contacts)

@app.route('/add', methods=['POST'])
def add():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    nom = request.form.get('nom', '').strip()
    email = request.form.get('email', '').strip()
    numero = request.form.get('numero', '').strip()
    try:
        new_contact = Contact(nom, email, numero)
        if book.add_contact(new_contact):
            flash("Contact ajouté avec succès", "success")
        else:
            flash("Ce contact existe déjà", "error")
    except AssertionError as e:
        flash(str(e), "error")
    return redirect(url_for('index'))

@app.route('/delete/<nom>', methods=['POST'])
def delete(nom):
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    if book.remove_contact(nom):
        flash("Contact supprimé", "success")
    else:
        flash("Contact introuvable", "error")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
