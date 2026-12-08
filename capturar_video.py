"""Captura la interfaz actual reproduciendo la traza histórica; NO inferencia nueva."""
import json, os, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import servidor as srv
ROOT=Path(__file__).parent
out=ROOT/'capturas_video'
out.mkdir(exist_ok=True)
record=json.loads((ROOT/'evidencias/historico/inferencia_48112277383.json').read_text(encoding='utf-8'))
assert record['modo']=='generativo_local' and len(record['resultados'])==6
server=srv.ThreadingHTTPServer(('127.0.0.1',8765),srv.Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('APOLO_CHROMIUM') or None,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        events=[]
        for i in range(6):
            events += [{'etapa':i,'estado':'ejecutando'}, {'etapa':i,'estado':'completado','salida':record['resultados'][i],'traza':record['traza'][i]}]
        cursor=[0]
        def route(r):
            path=r.request.url.split('?')[0]
            if path.endswith('/api/status'):
                r.fulfill(json={'disponible':True,**record['modelo']})
            elif path.endswith('/api/run'):
                assert r.request.post_data_json==record['expediente']
                r.fulfill(status=202,json={'id':'reproduccion'})
            elif path.endswith('/api/run/reproduccion'):
                start=cursor[0]; cursor[0]=min(len(events),start+1)
                r.fulfill(json={'activo':cursor[0]<len(events),'eventos':events[start:cursor[0]],'siguiente':cursor[0],'resultado':record if cursor[0]==len(events) else None})
            else: r.continue_()
        page.route('**/api/**',route)
        page.goto('http://127.0.0.1:8765/')
        # Permanent annotation on all captures, outside the actual application.
        page.locator('header').evaluate("""e=>{let b=document.createElement('div');b.textContent='REPRODUCCIÓN HISTÓRICA · AL-026 · TIEMPO COMPRIMIDO';b.style.cssText='width:100%;font-size:14px;color:#ffe0a2;font-weight:700;letter-spacing:1px';e.append(b)}""")
        expect(page.locator('#modelstatus')).to_contain_text('Disponible')
        page.screenshot(path=str(out/'00_expediente.png'))
        page.click('#run')
        page.click('#presentation')
        expect(page.locator('#status')).to_contain_text('Ejecutando')
        page.screenshot(path=str(out/'01_en_curso.png'))
        expect(page.locator('#status')).to_contain_text('Flujo completado',timeout=45000)
        for i in range(6):
            page.locator('.stage').nth(i).click()
            page.evaluate('window.scrollTo(0,0)')
            page.screenshot(path=str(out/f'{i+2:02d}_agente.png'))
        expect(page.locator('#matrix .matrixcard')).to_have_count(len(record['resultados'][2]['riesgos']))
        page.locator('#matrixsection').scroll_into_view_if_needed()
        page.screenshot(path=str(out/'08_negociacion.png'))
        page.locator('#report').scroll_into_view_if_needed()
        page.screenshot(path=str(out/'09_informe.png'))
        assert not errors,errors
        browser.close()
        (out/'procedencia.json').write_text(json.dumps({'ejecucion':48112277383,'modo':'reproduccion_historica','capturas':10,'segundos_originales':record['segundos'],'errores_js':errors},indent=2),encoding='utf-8')
finally:
    server.shutdown(); server.server_close()
