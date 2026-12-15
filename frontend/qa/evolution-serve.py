"""Loopback-only rehearsal of the generated release headers and canonical documents."""
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlsplit

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('package',type=Path)
parser.add_argument('--port',type=int,default=4741)
parser.add_argument('--withdraw',type=Path)
args = parser.parse_args()
out=args.package.resolve()/'.vercel/output'
headers=json.loads((out/'config.json').read_text())['routes'][0]['headers']


class Server(SimpleHTTPRequestHandler):
    def __init__(self,*params,**kwargs):
        super().__init__(*params,directory=str(out/'static'),**kwargs)

    def handle_one_request(self):
        if args.withdraw and args.withdraw.exists():
            self.close_connection=True
            self.connection.close()
            return
        super().handle_one_request()

    def end_headers(self):
        for key,value in headers.items():
            # This loopback server is HTTP. WebKit also tries to upgrade localhost.
            self.send_header(key,value.replace('; upgrade-insecure-requests',''))
        if urlsplit(self.path).path=='/cartan-sw.js':
            self.send_header('Service-Worker-Allowed','/')
        super().end_headers()

    def log_message(self,format,*args):
        pass


ThreadingHTTPServer(('127.0.0.1',args.port),Server).serve_forever()
