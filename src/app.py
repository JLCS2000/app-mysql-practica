from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "example"),
        database=os.environ.get("DB_NAME", "practica_db")
    )

@app.route("/")
def hola_mundo():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        cursor.close()
        conn.close()
        return f"<h1>Hola Mundo</h1><p>Conectado a MySQL version: {version[0]}</p>"
    except Exception as e:
        return f"<h1>Hola Mundo</h1><p>Error conectando a MySQL: {e}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
