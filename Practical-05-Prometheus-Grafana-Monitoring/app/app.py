from flask import Flask, Response, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUESTS = Counter(
    'demo_app_http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

LATENCY = Histogram(
    'demo_app_request_duration_seconds',
    'Request duration in seconds',
    ['endpoint']
)

@app.before_request
def start_timer():
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    if request.path != '/metrics':
        REQUESTS.labels(
            request.method, request.path, response.status_code
        ).inc()

        LATENCY.labels(request.path).observe(
            time.time() - request.start_time
        )
    return response

@app.route('/')
def home():
    return 'DevOps Lab 3 - Prometheus Monitoring is Running!'

@app.route('/health')
def health():
    return {'status': 'healthy'}

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
