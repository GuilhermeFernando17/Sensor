from flask import Flask, render_template, request
import datetime
import logging

# http://127.0.0.1:5000/
app = Flask(__name__)

# Desliga os logs do servidor
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/log", methods=["POST"])
def log():
    print(f"{datetime.datetime.now()} Aproximação detectada no sensor!")
    return "ok"

if __name__ == "__main__":
    app.run(debug=True)
