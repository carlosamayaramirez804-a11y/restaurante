from flask import Flask, render_template, request, redirect, url_for
from paginas.rutas import paginas_bp # Importamos tu Blueprint
import mysql.connector
import os

app = Flask(__name__)



app.register_blueprint(paginas_bp)




 

if __name__ == '__main__':
    app.run(debug=True)