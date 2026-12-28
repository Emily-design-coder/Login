from flask import Flask, render_template, request, redirect, url_for, flash

import sqlite3

app = Flask(__name__)

@app.route('/logout')
def logout():
    name = ''
    id = ''
    msg = 'Loged out successfully!'
    return render_template('login.html', name=name, id=id, msg=msg)