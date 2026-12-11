"""Small educational HTTP API with JSON logs and Prometheus metrics."""
import json
import logging
import os
import re
import threading
import time
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger('meow-lab')
PROJECT = 'MeowMarket DevOps Lab'
PRODUCTS = {1: {'id': 1, 'name': 'Cat food', 'price': 12.0}, 2: {'id': 2, 'name': 'Cat toy', 'price': 5.0}}
lock = threading.Lock()
counts = defaultdict(int)
durations = defaultdict(float)

def log(level, **fields):
    logger.log(level, json.dumps({'level': logging.getLevelName(level), 'application': PROJECT, **fields}))

def metrics():
    with lock:
        lines = ['# HELP meow_http_requests_total Completed HTTP requests.', '# TYPE meow_http_requests_total counter']
        for (route, status), count in sorted(counts.items()):
            lines.append(f'meow_http_requests_total{{route="{route}",status="{status}"}} {count}')
        lines += ['# HELP meow_http_duration_seconds_sum Total request duration in seconds.', '# TYPE meow_http_duration_seconds_sum counter']
        for route, duration in sorted(durations.items()):
            lines.append(f'meow_http_duration_seconds_sum{{route="{route}"}} {duration:.9f}')
        lines += ['# HELP meow_http_duration_seconds_count Number of timed requests.', '# TYPE meow_http_duration_seconds_count counter']
        for route in sorted(durations):
            lines.append(f'meow_http_duration_seconds_count{{route="{route}"}} {sum(n for (r, _), n in counts.items() if r == route)}')
    return '\n'.join(lines) + '\n'

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass  # structured log is emitted below instead

    def do_GET(self):
        started = time.monotonic()
        path = urlsplit(self.path).path
        if path == '/metrics':
            self.respond(200, metrics().encode(), 'text/plain; version=0.0.4; charset=utf-8')
            return
        route, status = 'unmatched', 404
        result = {'error': 'Not found'}
        if path == '/':
            route, status, result = '/', 200, {'application': PROJECT, 'endpoints': ['/products', '/health']}
        elif path == '/health':
            route, status, result = '/health', 200, {'status': 'healthy', 'application': PROJECT}
        elif path == '/products':
            route, status, result = '/products', 200, list(PRODUCTS.values())
        elif re.fullmatch(r'/products/[0-9]{1,9}', path):
            route = '/products/:id'
            product = PRODUCTS.get(int(path.rsplit('/', 1)[1]))
            if product:
                status, result = 200, product
        elif path == '/demo/error' and os.getenv('DEMO_ERRORS') == '1':
            route, status, result = '/demo/error', 500, {'error': 'Intentional lab error'}
        elapsed = time.monotonic() - started
        with lock:
            counts[(route, status)] += 1
            durations[route] += elapsed
        level = logging.ERROR if status >= 500 else logging.WARNING if status >= 400 else logging.INFO
        log(level, route=route, status=status, duration_ms=round(elapsed * 1000, 3))
        self.respond(status, json.dumps(result).encode(), 'application/json')

    def respond(self, status, body, content_type):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    log(logging.INFO, event='server_started', port=8000)
    ThreadingHTTPServer(('0.0.0.0', 8000), Handler).serve_forever()
