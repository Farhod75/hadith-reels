"""One-shot local receiver for collect.js results (agent #15).

collect.js POSTs its JSON to http://127.0.0.1:8765/ via page.request (Node side, no CORS).
Start this first (in the background), run the collector, then this exits after one POST.

  python scripts/comments/receive.py out/browser-comments.json --timeout 600
"""
import argparse, http.server, io, sys


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--timeout', type=int, default=600)
    a = ap.parse_args(argv)
    done = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
            io.open(a.out, 'wb').write(body)
            done['n'] = len(body)
            self.send_response(200); self.end_headers(); self.wfile.write(b'ok')

        def log_message(self, *args):
            pass

    srv = http.server.HTTPServer(('127.0.0.1', a.port), H)
    srv.timeout = a.timeout
    srv.handle_request()
    print('saved %d bytes to %s' % (done['n'], a.out) if done else 'timeout, nothing received')
    return 0 if done else 1


if __name__ == '__main__':
    sys.exit(main())
