#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Py.Rev web launcher: serve this folder over localhost so Pyodide can run.
Double-click start_web.bat on Windows, or run: python serve.py
"""
import http.server, socketserver, webbrowser, os, threading, time, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get('PYREV_PORT', '8765'))

class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
        '.mjs': 'application/javascript', '.js': 'application/javascript',
        '.json': 'application/json', '.wasm': 'application/wasm', '.zip': 'application/zip'}
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=HERE, **kw)
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def log_message(self, fmt, *args):
        pass

class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True

def main():
    os.chdir(HERE)
    url = f'http://127.0.0.1:{PORT}/index.html'
    if os.environ.get('PYREV_NO_BROWSER') != '1':
        threading.Timer(0.7, lambda: webbrowser.open(url)).start()
    print(f'Py.Rev 网页版已启动：{url}  （关闭本窗口即可停止）', flush=True)
    with Server(('127.0.0.1', PORT), Handler) as srv:
        try: srv.serve_forever()
        except KeyboardInterrupt: pass

if __name__ == '__main__':
    main()
