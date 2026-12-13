#!/usr/bin/env python3
"""
Tiny static web server for the WebGPU course (Python 3.8+, no dependencies).

WebGPU only works in secure contexts; http://localhost counts as secure,
file:// does not. Run this from anywhere:

    python3 serve.py              # http://localhost:8000
    python3 serve.py --port 9000
    python3 serve.py --open       # also open the guide in your default browser
"""
import argparse
import functools
import http.server
import os
import webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        '.html': 'text/html; charset=utf-8',
        '.js': 'text/javascript; charset=utf-8',
        '.mjs': 'text/javascript; charset=utf-8',
        '.wgsl': 'text/plain; charset=utf-8',
        '.svg': 'image/svg+xml',
        '.json': 'application/json',
    }

    def end_headers(self):
        # Always serve fresh files while you edit the examples.
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--port', type=int, default=8000)
    ap.add_argument('--host', default='127.0.0.1', help='use 0.0.0.0 to allow other devices (they will need HTTPS for WebGPU)')
    ap.add_argument('--open', action='store_true', help='open the course guide in a browser')
    args = ap.parse_args()

    handler = functools.partial(Handler, directory=ROOT)
    with http.server.ThreadingHTTPServer((args.host, args.port), handler) as srv:
        url = f'http://localhost:{args.port}/'
        print(f'Serving {ROOT}')
        print(f'  Course guide : {url}WebGPU-Course-Guide.html')
        print(f'  Week 1       : {url}code/001-hello-webgpu.html')
        print('Press Ctrl+C to stop.')
        if args.open:
            webbrowser.open(url + 'WebGPU-Course-Guide.html')
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print('\nbye')


if __name__ == '__main__':
    main()
