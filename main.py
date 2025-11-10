from flask import Flask, render_template
import os, platform
import psutil
import json

APP = Flask(__name__)

@APP.route("/")
def home():
    return("Trabalho de SO")

@APP.get("/info")
def info():
    process = psutil.Process(os.getpid())
    pid = process.pid
    memoryInfo = process.memory_info()
    memUsage = round((memoryInfo.vms / (1024 * 1024)),2)
    cpuUsage = psutil.cpu_percent(interval=1)
    so = os.name
    return json.dumps([
        {
            'integrantes': [
                'Leandro José da Silva Pavan',
                'Lucas da Costa Paula',
                'Renan Herculano Americo'
            ]
        }
    ])

if __name__ == "__main__":
    APP.run(debug=True)