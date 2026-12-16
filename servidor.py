#!/usr/bin/env python3
"""Servidor local para ver a landing: entrega o vídeo "em pedaços" (Range / 206),
que é o que o navegador precisa para repetir o vídeo em loop.

Uso:  python3 servidor.py        (abre em http://localhost:8080)
      python3 servidor.py 9000   (outra porta)
"""
import os
import re
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class RangeHandler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      '.webm': 'video/webm', '.mp4': 'video/mp4',
                      '.avif': 'image/avif', '.webp': 'image/webp', '.js': 'text/javascript'}

    def send_head(self):
        path = self.translate_path(self.path)
        rng = self.headers.get('Range')
        if not rng or os.path.isdir(path) or not os.path.isfile(path):
            return super().send_head()
        m = re.match(r'bytes=(\d*)-(\d*)', rng)
        size = os.path.getsize(path)
        if not m:
            return super().send_head()
        start, end = m.group(1), m.group(2)
        if start == '':                      # "bytes=-500": os últimos 500 bytes
            start, end = max(0, size - int(end)), size - 1
        else:
            start, end = int(start), (int(end) if end else size - 1)
        if start >= size:
            self.send_error(416, 'Range Not Satisfiable')
            return None
        end = min(end, size - 1)
        f = open(path, 'rb')
        f.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(end - start + 1))
        self.send_header('Accept-Ranges', 'bytes')
        self.end_headers()
        self._remaining = end - start + 1
        return f

    def copyfile(self, source, outputfile):
        remaining = getattr(self, '_remaining', None)
        if remaining is None:
            return super().copyfile(source, outputfile)
        try:
            while remaining > 0:
                chunk = source.read(min(64 * 1024, remaining))
                if not chunk:
                    break
                outputfile.write(chunk)
                remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass  # o navegador cancelou o pedaço; normal com vídeo
        finally:
            self._remaining = None

    def end_headers(self):
        if not self.headers.get('Range'):
            self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    print(f'Landing em http://localhost:{port}  (Ctrl+C para parar)')
    ThreadingHTTPServer(('localhost', port), RangeHandler).serve_forever()
