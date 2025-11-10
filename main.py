from flask import Flask, render_template
import os, platform
import psutil
import json

# Integrantes
print(f"Nomes: Leandro José da Silva Pavan, Lucas da Costa Paula, Renan Americo Herculano")

# Uso de CPU por núcleo
print(f"CPU: {psutil.cpu_percent(percpu=True)}")

# Memória
print(f"Memória Usada: {psutil.virtual_memory().used / 1024 ** 2, "MB"}")

# PID do processo
print(f"PID: {os.getpid()}")

# S.O
print(f"Sistema Operacional: {platform.platform()}")

APP = Flask(__name__)


@APP.route("/")
def home():
    return("Trabalho de SO")

@APP.get("/info")
def info():
    return json.dumps([
        {
            'Integrantes': [
                'Leandro José da Silva Pavan',
                'Lucas da Costa Paula',
                'Renan Americo Herculano'
            ]
        }
    ])

@APP.get("/metricas")
def metricas():
    return json.dumps([
        {
            'CPU': [
                psutil.virtual_memory().used / 1024 ** 2, "MB"
            ],
            'Memória Usada': [
                psutil.virtual_memory().used / 1024 ** 2, "MB"
            ],
            'PID': [
                os.getpid()
            ],
            'Sistema Operacional': [
                platform.platform()
            ]
        }
    ])

if __name__ == "__main__":
    APP.run(debug=True)