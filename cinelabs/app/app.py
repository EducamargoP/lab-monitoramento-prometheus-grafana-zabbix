cat << 'EOF' > app.py
from flask import Flask, jsonify
import time
import random
import psutil

app = Flask(__name__)
request_count = 0

@app.route('/')
def home():
    global request_count
    request_count += 1
    return jsonify({
        "project": "CineLabs Monitoring Simulation",
        "status": "online",
        "catalog": ["DevOps Chronicles", "Zabbix & Prometheus Masterclass"]
    })

@app.route('/metrics')
def metrics():
    cpu_usage = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    return f"""
# HELP cinelabs_requests_total Total de requisicoes HTTP no CineLabs
# TYPE cinelabs_requests_total counter
cinelabs_requests_total {request_count}

# HELP cinelabs_cpu_percent Uso de CPU da simulacao
# TYPE cinelabs_cpu_percent gauge
cinelabs_cpu_percent {cpu_usage}

# HELP cinelabs_memory_bytes Memoria utilizada em bytes
# TYPE cinelabs_memory_bytes gauge
cinelabs_memory_bytes {memory.used}
""", 200, {'Content-Type': 'text/plain; charset=utf-8'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
EOF
