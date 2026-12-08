"""Servidor de bucle local. Python 3.10+; Ollama opcional para reglas, obligatorio para generación."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
import json, threading, webbrowser, uuid, copy, argparse, time, socket, logging
import colmena
ROOT=Path(__file__).parent; JOBS={}; LOCK=threading.Lock(); PORT=8765

def _unique_pairs(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError('Clave JSON duplicada')
        obj[key] = value
    return obj

def _reject_constant(_):
    raise ValueError('Número JSON no finito')

def decode_request(data):
    """Reject ambiguous JSON, non-finite numbers and invalid Unicode."""
    value = json.loads(data.decode('utf-8'), object_pairs_hook=_unique_pairs,
                       parse_constant=_reject_constant)
    # Also rejects overflow (1e309) and escaped unpaired surrogates.
    json.dumps(value, ensure_ascii=False, allow_nan=False).encode('utf-8')
    return colmena.validate_case(value)

def worker(key, c):
    started = time.monotonic()
    def emit(event):
        json.dumps(event, ensure_ascii=False, allow_nan=False).encode('utf-8')
        with LOCK:
            JOBS[key]['eventos'].append(copy.deepcopy(event))
    try:
        result = colmena.run(c, emit)
        # Never publish a result that cannot be sent by the HTTP endpoint.
        json.dumps(result, ensure_ascii=False, allow_nan=False).encode('utf-8')
    except Exception:
        logging.exception('Fallo interno de revisión')
        with LOCK:
            completed = [e for e in JOBS[key]['eventos'] if e.get('estado') == 'completado']
        result = {'modo':'generativo_local', 'estado':'interrumpido',
                  'expediente':c, 'modelo':{}, 'resultados':[e['salida'] for e in completed],
                  'traza':[e['traza'] for e in completed], 'fuentes':colmena.SOURCES,
                  'error':'Fallo interno de revisión. Puede iniciar una nueva ejecución.',
                  'firma':False, 'envio':False, 'supervision':'obligatoria',
                  'segundos':round(time.monotonic()-started, 3)}
    with LOCK:
        JOBS[key]['resultado'] = result
        JOBS[key]['activo'] = False

class Handler(BaseHTTPRequestHandler):
    def respond(self,status,payload,kind='application/json'):
        if not isinstance(payload,bytes): payload=json.dumps(payload,ensure_ascii=False,allow_nan=False).encode('utf-8')
        self.send_response(status);self.send_header('Content-Type',kind+'; charset=utf-8');self.send_header('Content-Length',str(len(payload)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; object-src 'none'");self.end_headers();self.wfile.write(payload)
    def valid_host(self): return self.headers.get('Host') in (f'127.0.0.1:{PORT}',f'localhost:{PORT}')
    def do_GET(self):
        if not self.valid_host(): return self.respond(403,{'error':'Host no admitido'})
        files={'/':('Apolo_Law_Firm.html','text/html'),'/engine.js':('engine.js','application/javascript')}
        if self.path in files:
            f,k=files[self.path];return self.respond(200,(ROOT/f).read_bytes(),k)
        if self.path=='/api/status':
            try:return self.respond(200,{'disponible':True,**colmena.model_info()})
            except Exception as e:return self.respond(200,{'disponible':False,'modelo':colmena.MODEL,'error':str(e)})
        parsed=urlsplit(self.path)
        if parsed.path.startswith('/api/run/'):
            try:
                params=parse_qs(parsed.query,strict_parsing=True) if parsed.query else {}
                if set(params)-{'desde'} or len(params.get('desde',['0']))!=1: raise ValueError()
                start=int(params.get('desde',['0'])[0]);
                if not 0<=start<=12: raise ValueError()
            except ValueError: return self.respond(400,{'error':'Cursor inválido'})
            with LOCK:
                current=JOBS.get(parsed.path.split('/')[-1])
                job=None if current is None else {'activo':current['activo'],'eventos':copy.deepcopy(current['eventos'][start:]),'siguiente':len(current['eventos']),'resultado':current['resultado']}
            return self.respond(200 if job else 404,job or {'error':'Expediente no encontrado'})
        self.respond(404,{'error':'Ruta no encontrada'})
    def do_POST(self):
        if not self.valid_host() or self.headers.get('Origin') not in (f'http://127.0.0.1:{PORT}',f'http://localhost:{PORT}'):return self.respond(403,{'error':'Origen no admitido'})
        if self.path!='/api/run':return self.respond(404,{'error':'Ruta no encontrada'})
        try:
            lengths = self.headers.get_all('Content-Length') or []
            if len(lengths) != 1 or self.headers.get('Transfer-Encoding') is not None:
                raise ValueError('Longitud de solicitud inválida')
            length = lengths[0].strip()
            if not length.isascii() or not length.isdecimal() or len(length) > 5:
                raise ValueError('Longitud de solicitud inválida')
            n = int(length)
            if not 0 < n <= 40000 or self.headers.get_content_type() != 'application/json':
                raise ValueError('Solicitud inválida')
            self.connection.settimeout(10)
            data = self.rfile.read(n)
            if len(data) != n:
                raise ValueError('Solicitud incompleta')
            c = decode_request(data)
        except (socket.timeout, TimeoutError):
            return self.respond(408, {'error':'Tiempo de recepción agotado'})
        except Exception as e:
            return self.respond(400, {'error':str(e)})
        with LOCK:
            conflict = any(j['activo'] for j in JOBS.values())
            if not conflict:
                while len(JOBS)>=10: JOBS.pop(next(iter(JOBS)))
                key=uuid.uuid4().hex; JOBS[key]={'activo':True,'eventos':[],'resultado':None}
        if conflict:
            return self.respond(409, {'error':'Ya hay una revisión generativa en curso'})
        try:
            threading.Thread(target=worker,args=(key,c),daemon=True).start()
        except Exception:
            with LOCK:
                JOBS.pop(key, None)
            logging.exception('No se pudo iniciar la revisión')
            return self.respond(503, {'error':'No se pudo iniciar la revisión. Inténtelo de nuevo.'})
        self.respond(202,{'id':key})
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--no-browser',action='store_true');args=p.parse_args();server=ThreadingHTTPServer(('127.0.0.1',PORT),Handler)
    print(f'APOLO LAW FIRM | http://127.0.0.1:{PORT}',flush=True)
    if not args.no_browser:threading.Timer(.5,lambda:webbrowser.open(f'http://127.0.0.1:{PORT}')).start()
    try:server.serve_forever()
    except KeyboardInterrupt:server.server_close()
