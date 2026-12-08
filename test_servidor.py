"""Pruebas HTTP reales sin modelo: rutas, origen, tamaño y concurrencia."""
import http.client
import json
import threading
import time
import socket
import unittest
from unittest.mock import patch
import servidor as s

class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=s.ThreadingHTTPServer(('127.0.0.1',0),s.Handler)
        cls.port=cls.server.server_address[1]
        cls.old_port=s.PORT
        s.PORT=cls.port
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join(); s.PORT=cls.old_port
    def request(self, method, path, body=None, headers=None):
        c=http.client.HTTPConnection('127.0.0.1',self.port,timeout=5)
        try:
            h={'Origin':f'http://127.0.0.1:{self.port}','Content-Type':'application/json'}
            h.update(headers or {})
            c.request(method,path,body=body,headers=h)
            r=c.getresponse(); return r.status,r.read(),dict(r.getheaders())
        finally: c.close()
    def test_root_security_headers(self):
        status,body,headers=self.request('GET','/')
        self.assertEqual(status,200); self.assertIn(b'APOLO',body.upper()); self.assertEqual(headers['Cache-Control'],'no-store')
        self.assertIn("frame-ancestors 'none'",headers['Content-Security-Policy'])
    def test_no_access_to_files(self):
        for path in ('/colmena.py','/datos_proyecto.json','/../README.md','/evidencias/traza_reglas_real.json'):
            self.assertEqual(self.request('GET',path)[0],404)
    def test_invalid_host(self):
        self.assertEqual(self.request('GET','/',headers={'Host':'evil.example'})[0],403)
    def test_invalid_origin(self):
        self.assertEqual(self.request('POST','/api/run','{}',{'Origin':'https://evil.example'})[0],403)
    def test_invalid_body(self):
        for body in ('not json','{}','x'*40001):
            self.assertEqual(self.request('POST','/api/run',body)[0],400)
    def test_ambiguous_json(self):
        case = json.dumps(s.colmena.DATA['CASE'], ensure_ascii=True)
        for body in ('{"x":NaN}', '{"x":Infinity}', '{"x":1e309}',
                     '{"x":1,"x":2}', '{"x":{"y":1,"y":2}}',
                     '{"x":"\\ud800"}', b'\xff',
                     case[:-1]+',"id":"DUPLICADO"}'):
            with self.subTest(body=body):
                with self.assertRaises((ValueError, UnicodeError)):
                    s.decode_request(body if isinstance(body,bytes) else body.encode('utf-8'))
                self.assertEqual(self.request('POST','/api/run',body)[0],400)
    def test_ambiguous_framing(self):
        self.assertEqual(self.request('POST','/api/run','{}',{'Transfer-Encoding':'chunked'})[0],400)
        self.assertEqual(self.request('POST','/api/run','{}',{'Content-Length':'+2'})[0],400)
        for headers in ('Content-Length: 2\r\nContent-Length: 2\r\n', 'Content-Length: 20\r\n'):
            with socket.create_connection(('127.0.0.1',self.port),timeout=3) as c:
                c.sendall((f'POST /api/run HTTP/1.1\r\nHost: 127.0.0.1:{self.port}\r\nOrigin: http://127.0.0.1:{self.port}\r\nContent-Type: application/json\r\n'+headers+'Connection: close\r\n\r\n{}').encode())
                c.shutdown(socket.SHUT_WR)
                self.assertIn(b' 400 ', c.recv(4096).split(b'\r\n')[0])
    def test_worker_failure_releases_slot(self):
        def fail(case, emit):
            emit({'etapa':0,'estado':'completado','salida':{'ficha':'prueba'},'traza':{'agente':'Intake'}})
            raise RuntimeError('fallo controlado')
        with patch.object(s.colmena,'run',side_effect=fail):
            for _ in range(2):
                status,body,_=self.request('POST','/api/run',json.dumps(s.colmena.DATA['CASE']))
                self.assertEqual(status,202)
                key=json.loads(body)['id']
                try:
                    deadline=time.monotonic()+3
                    while True:
                        status,body,_=self.request('GET','/api/run/'+key)
                        self.assertEqual(status,200); job=json.loads(body)
                        if not job['activo']: break
                        self.assertLess(time.monotonic(),deadline); time.sleep(.01)
                    result=job['resultado']
                    self.assertEqual(result['estado'],'interrumpido')
                    self.assertEqual(len(result['resultados']),1)
                    self.assertFalse(result['firma']); self.assertFalse(result['envio'])
                    self.assertNotIn('fallo controlado',result['error'])
                finally:
                    with s.LOCK: s.JOBS.pop(key,None)
    def test_missing_job(self):
        self.assertEqual(self.request('GET','/api/run/not-a-job')[0],404)
    def test_active_job_conflict(self):
        with s.LOCK: s.JOBS['test-active']={'activo':True}
        try:
            self.assertEqual(self.request('POST','/api/run',json.dumps(s.colmena.DATA['CASE']))[0],409)
        finally:
            with s.LOCK: s.JOBS.pop('test-active',None)
    def test_poll_delta(self):
        with s.LOCK: s.JOBS['test-delta']={'activo':True,'eventos':[{'etapa':0,'estado':'ejecutando'},{'etapa':0,'estado':'completado'}],'resultado':None}
        try:
            status,body,_=self.request('GET','/api/run/test-delta?desde=1')
            self.assertEqual(status,200); job=json.loads(body); self.assertEqual(job['siguiente'],2);self.assertEqual(len(job['eventos']),1);self.assertEqual(job['eventos'][0]['estado'],'completado')
            self.assertEqual(json.loads(self.request('GET','/api/run/test-delta?desde=2')[1])['eventos'],[])
            self.assertEqual(len(json.loads(self.request('GET','/api/run/test-delta')[1])['eventos']),2)
            for query in ('-1','13','x','1&desde=2'):
                self.assertEqual(self.request('GET','/api/run/test-delta?desde='+query)[0],400)
        finally:
            with s.LOCK: s.JOBS.pop('test-delta',None)
    def test_model_unavailable(self):
        with patch.object(s.colmena,'model_info',side_effect=s.colmena.Unavailable('Prueba controlada')):
            status,body,_=self.request('GET','/api/status')
        self.assertEqual(status,200); self.assertFalse(json.loads(body)['disponible'])
if __name__=='__main__': unittest.main(verbosity=2)
