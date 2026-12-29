"""Serve only Lyra's packaged WebGL preview on this computer. Stop with Ctrl+C."""
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import webbrowser,functools,sys
root=Path(__file__).resolve().parent/'Viewer'
class Preview(SimpleHTTPRequestHandler):
    extensions_map={**SimpleHTTPRequestHandler.extensions_map,'.wasm':'application/wasm','.js':'text/javascript','.p2lrt':'application/octet-stream'}
    def send_head(self):
        if self.headers.get('Host')!=f'127.0.0.1:{self.server.server_port}' or self.path.split('?')[0] not in ('/','/index.html','/p2l.js','/p2l_runtime.wasm','/Lyra.p2lrt'):
            self.send_error(404)
            return
        return super().send_head()
    def end_headers(self):
        self.send_header('Cache-Control','no-store')
        self.send_header('Cross-Origin-Resource-Policy','same-origin')
        self.send_header('Content-Security-Policy',"default-src 'self'; connect-src 'self'; script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; frame-ancestors 'none'")
        super().end_headers()
def start():
    with ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Preview,directory=str(root))) as httpd:
        url=f'http://127.0.0.1:{httpd.server_port}/'
        print(url,flush=True)
        print('Lyra is running locally. Press Ctrl+C to stop the preview.',flush=True)
        if '--check' not in sys.argv:webbrowser.open(url)
        try:httpd.serve_forever()
        except KeyboardInterrupt:pass
if __name__=='__main__':start()
