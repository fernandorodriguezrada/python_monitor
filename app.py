#!/usr/bin/env python3
from flask import Flask, jsonify
from monitor_bcv import obtener_tasas
from datetime import datetime

app = Flask(__name__)

@app.route("/api/tasas")
def tasas():
    datos = obtener_tasas()
    return jsonify({
        "dolar": datos["dolar"],
        "euro": datos["euro"],
        "moneda": "VES",
        "fuente": "Banco Central de Venezuela",
        "timestamp": datetime.now().isoformat(),
    })


@app.route("/api/status")
def status():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
