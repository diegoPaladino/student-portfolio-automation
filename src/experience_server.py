"""Loopback-only Portfolio Experience. Run: python -m src.experience_server."""
import argparse
import json
import re
import sys
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from src import settings, observability as obs
from src.experience_auth import AccessStore
from src.portfolio_composition import output_root

PUBLIC_FILES={'/':'index.html','/app.js':'app.js','/app.css':'app.css','/decorations.js':'decorations.js',
              '/choreography.js':'choreography.js','/choreography.css':'choreography.css',
              '/art/registry.json':'art/registry.json',
              **{f'/art/{name}.webp':f'art/{name}.webp' for name in ('book','pinwheel','butterfly')},
              **{f'/art/environment/{name}.webp':f'art/environment/{name}.webp' for name in
                 ('hummingbird','bee','flower','grass','leaf','plane','balloon','cloud','sun','star','pencil')},
              **{f'/fonts/{name}.ttf':f'fonts/{name}.ttf' for name in ('fredoka','nunito','breeserif')}}
CSP="default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' blob:; connect-src 'self'; font-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; object-src 'none'"


def create_server(root=None, port=8787):
    store=AccessStore(root or output_root())
    public=settings.ROOT/'web'

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass  # Never log URLs, credentials, cookies or student content.

        def session(self):
            cookie=SimpleCookie()
            try: cookie.load(self.headers.get('Cookie','')[:4096])
            except Exception: return ''
            return cookie['portfolio_session'].value if 'portfolio_session' in cookie else ''

        def reply(self, status, body=b'', kind='application/json; charset=utf-8', cookie=None):
            self.send_response(status)
            self.send_header('Content-Type',kind)
            self.send_header('Content-Length',str(len(body)))
            self.send_header('Cache-Control','no-store')
            self.send_header('Referrer-Policy','no-referrer')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('X-Frame-Options','DENY')
            self.send_header('Content-Security-Policy',CSP)
            self.send_header('X-Robots-Tag','noindex, nofollow, noarchive')
            if cookie: self.send_header('Set-Cookie',cookie)
            if kind=='application/pdf': self.send_header('Content-Disposition','attachment; filename="portfolio-2026.pdf"')
            self.end_headers()
            try: self.wfile.write(body)
            except (BrokenPipeError,ConnectionResetError): pass

        def valid_host(self):
            return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'

        def do_GET(self):
            if not self.valid_host(): return self.reply(403,b'{}')
            parsed=urlsplit(self.path)
            if parsed.query: return self.reply(404,b'{}')
            path=parsed.path
            if path=='/api/challenge':
                challenge=store.challenge(self.client_address[0])
                return self.reply(200 if challenge else 429,json.dumps(challenge or {}).encode())
            if path in PUBLIC_FILES:
                file=public/PUBLIC_FILES[path]
            elif re.fullmatch(r'/art/(?:[a-z0-9_-]+/)?[a-z0-9_-]+\.(?:webp|png|svg)',path):
                # Operator-reviewed registry assets only; no arbitrary directory serving.
                try:
                    registry=json.loads((public/'art/registry.json').read_text(encoding='utf-8'))
                    allowed={a.get('src') for a in registry['assets']}
                    allowed.update(part.get('src') for a in registry['assets'] for part in a.get('parts',[]))
                except (OSError,ValueError,KeyError,TypeError):return self.reply(404,b'{}')
                if path not in allowed:return self.reply(404,b'{}')
                file=(public/path.lstrip('/')).resolve()
                if not file.is_relative_to((public/'art').resolve()):return self.reply(404,b'{}')
            elif path.startswith('/api/'):
                authorized=store.authorize(self.session())
                if not authorized: return self.reply(401,b'{"error":"Acesso indisponivel."}')
                if path=='/api/manifest': name='manifest.json'
                elif path.startswith('/api/resource/'):
                    name=path[len('/api/resource/'):]
                    if not re.fullmatch(r'(?:[0-9a-f]{64}\.webp|portfolio\.pdf)',name): return self.reply(404,b'{}')
                else: return self.reply(404,b'{}')
                folder=store.root/'releases'/authorized['subject']/authorized['active_release']
                try:
                    allowed=json.loads((folder/'complete.json').read_text(encoding='utf-8'))['files']
                except (OSError,ValueError,KeyError): return self.reply(503,b'{}')
                if name not in allowed: return self.reply(404,b'{}')
                file=folder/name
                if not file.resolve().is_relative_to(folder.resolve()): return self.reply(404,b'{}')
            else: return self.reply(404,b'{}')
            try: body=file.read_bytes()
            except OSError: return self.reply(404,b'{}')
            if path=='/api/manifest':
                # Shared decoration settings apply to all immutable releases without rewriting evidence/PDFs.
                from src.artistic_layer import shared_layers
                try:
                    data=json.loads(body)
                    layers=shared_layers()
                    for module in data['modules']:
                        if module['project'] in layers: module['artistic_layer']=layers[module['project']]
                    body=json.dumps(data,ensure_ascii=False).encode('utf-8')
                except (OSError,ValueError,KeyError,TypeError):
                    return self.reply(503,b'{}')
            kind={'.webp':'image/webp','.pdf':'application/pdf','.json':'application/json',
                  '.html':'text/html','.css':'text/css','.js':'text/javascript','.ttf':'font/ttf','.png':'image/png','.svg':'image/svg+xml'}.get(file.suffix,'application/octet-stream')
            if file.suffix=='.js': kind='text/javascript; charset=utf-8'
            if file.suffix in ('.html','.css','.json'): kind+='; charset=utf-8'
            return self.reply(200,body,kind)

        def do_POST(self):
            if not self.valid_host(): return self.reply(403,b'{}')
            expected=f'http://127.0.0.1:{self.server.server_port}'
            if self.headers.get('Origin')!=expected or self.headers.get('Content-Type')!='application/json':
                return self.reply(403,b'{}')
            try:
                length=int(self.headers.get('Content-Length','0'))
                if not 0<length<=4096: return self.reply(413,b'{}')
                data=json.loads(self.rfile.read(length))
                if not isinstance(data,dict): raise ValueError()
            except (ValueError,UnicodeError): return self.reply(400,b'{}')
            if self.path=='/api/login':
                token=data.get('token','')
                session=(store.login_code(data.get('code'),self.client_address[0],data.get('challenge'),data.get('proof'))
                         if 'code' in data else store.login(token,self.client_address[0]))
                if not session: return self.reply(401,b'{"error":"Chave invalida ou acesso indisponivel. Tente novamente mais tarde."}')
                return self.reply(200,b'{}',cookie=f'portfolio_session={session}; HttpOnly; SameSite=Strict; Path=/; Max-Age=3600')
            if self.path=='/api/logout':
                store.logout(self.session())
                return self.reply(200,b'{}',cookie='portfolio_session=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0')
            return self.reply(404,b'{}')

    class LocalServer(ThreadingHTTPServer):
        def handle_error(self, request, client_address):
            # Suppress stdlib's raw traceback (which may contain local paths).
            import logging
            obs.emit('operation_failed','ui',logging.ERROR,sys.exc_info())

    server=LocalServer(('127.0.0.1',port),Handler)
    server.daemon_threads=True
    return server


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=8787)
    args=parser.parse_args()
    server=create_server(port=args.port)
    print(f'Portfolio Experience local: http://127.0.0.1:{server.server_port}')
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()


if __name__=='__main__': main()
