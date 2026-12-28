from flask import Flask, render_template, request, redirect, url_for, flash

import mysql.connector

app = Flask(__name__)

@app.route("/login", methods=['GET', 'POST'])
def login():
    msg=''
    if request.method == 'POST' and "username" in request.form and 'password' in request.form:
        username = request.form["username"]
        password = request.form["password"]
        mydb = mysql.conector.connect(
            host = "removemyql.com",
            user = "Rz8hqnldk4",
            password = "nd0wK03xe0",
            database = "Rz8hqnldk4"
        )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM LoginDetails WHER Name = %s AND Password = %s", (username, password))
        account = mycursor.fetchone()
        if account:
            print('Login Successful!')
            name = account[1]
            id = account[0]
            msg = "Logged in successfully!"
            print('Login Successfull!')
            return render_template('index.html', msg=msg, name=name, id=id)
        else:
            msg = 'Incorrect Credentials. Kindly Check'
            return render_template('login.html', msg=msg)
    else:
        return render_template('login.html')  