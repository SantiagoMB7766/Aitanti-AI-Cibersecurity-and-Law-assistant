from playwright.sync_api import sync_playwright, expect
from pathlib import Path
import json,sys,subprocess,time,urllib.request,urllib.error,threading,os
import servidor as srv
p=Path(__file__).parent; shots=p/'evidencias';shots.mkdir(exist_ok=True)
bridge='--bridge' in sys.argv
server=srv.ThreadingHTTPServer(('127.0.0.1',8765),srv.Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
def http_bridge(path, opts):
 req=urllib.request.Request('http://127.0.0.1:8765'+path,data=opts.get('body','').encode() if opts.get('method')=='POST' else None,headers={'Origin':'http://127.0.0.1:8765','Content-Type':'application/json'})
 try:
  with urllib.request.urlopen(req,timeout=10) as r:return {'status':r.status,'body':r.read().decode()}
 except urllib.error.HTTPError as e:return {'status':e.code,'body':e.read().decode()}
checks=[]; errors=[]
try:
 for _ in range(40):
  try:urllib.request.urlopen('http://127.0.0.1:8765/',timeout=1).close();break
  except OSError:time.sleep(.15)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.getenv('APOLO_CHROMIUM') or None,args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1,accept_downloads=True);page.on('pageerror',lambda e: errors.append(str(e)))
  if bridge:
   page.expose_function('httpBridge',http_bridge)
   html=(p/'Apolo_Law_Firm.html').read_text();engine=(p/'engine.js').read_text();html=html.replace('<script src="engine.js"></script>','<script>'+engine+'</script><script>window.fetch=async (path,opts={})=>{let r=await window.httpBridge(path,opts);return {ok:r.status>=200&&r.status<300,json:async()=>JSON.parse(r.body)}};</script>');page.set_content(html)
  else:page.goto('http://127.0.0.1:8765/')
  expect(page.locator('#modelstatus')).not_to_contain_text('Comprobando',timeout=20000)
  assert [page.locator('.stage strong').nth(i).inner_text().split(' · ',1)[1] for i in range(6)] == ["Recepción","Análisis contractual","Análisis de riesgos","Consulta jurídica","Redacción contractual","Control de calidad"];assert page.locator('#run').evaluate("(el) => getComputedStyle(el).backgroundColor") == "rgb(64, 81, 255)";page.screenshot(path=str(shots/'01_expediente.png'));page.select_option('#mode','rules');page.click('#run');assert 'Flujo completado' in page.locator('#status').inner_text();assert '3' in page.locator('#metrics').inner_text();assert 'Registro de riesgos' in page.locator('#report').inner_text() and 'Propuestas de negociación' in page.locator('#report').inner_text();checks.append('Reglas: seis etapas, cinco riesgos, tres altos, informe completo');page.screenshot(path=str(shots/'02_informe_reglas.png'))
  assert page.locator('#matrix .matrixcard').count()==5;assert '5/5' in page.locator('#matrixstatus').inner_text();page.select_option('#matrixfilter','ALTO');assert page.locator('#matrix .matrixcard').count()==3;page.select_option('#matrixfilter','all');checks.append('Mesa de negociación: cruces de cláusulas, riesgos, referencias y filtros')
  page.click('#presentation');expect(page.locator('.inputpanel')).to_be_hidden();assert page.locator('#presentation').get_attribute('aria-pressed')=='true';page.screenshot(path=str(shots/'09_presentacion.png'));page.click('#presentation');expect(page.locator('.inputpanel')).to_be_visible();checks.append('Modo presentación y retorno al formulario')
  page.locator('.stage').nth(2).click();page.screenshot(path=str(shots/'03_riesgos_reglas.png'));page.locator('.stage').nth(3).click();assert page.locator('#output a').count()>0;page.screenshot(path=str(shots/'04_fuentes_reglas.png'));page.locator('.stage').nth(4).click();page.screenshot(path=str(shots/'05_propuestas_reglas.png'));checks.append('Navegación por etapas y enlaces oficiales')
  page.check('#reviewed');page.fill('#reviewnote','Revisión ficticia');
  with page.expect_download() as dl:page.click('#export')
  dl.value.save_as(str(shots/'traza_reglas_real.json'));x=json.loads((shots/'traza_reglas_real.json').read_text());assert x['revision_humana']['registrada'] and not x['firma'];checks.append('Exportación JSON y registro de supervisión')
  page.select_option('#scenario','missing');page.click('#run');page.locator('.stage').nth(0).click();assert 'importe' in page.locator('#output').inner_text();checks.append('Dato ausente visible')
  page.fill('#importe','12345');expect(page.locator('#draftnotice')).to_contain_text('expediente anterior');page.select_option('#scenario','custom');assert page.locator('#contract').input_value()=='';page.fill('#id','AL-PROPIO');page.fill('#contract','X | El proveedor podrá modificar unilateralmente las tarifas sin preaviso.');page.click('#run');assert page.locator('#matrix .matrixcard').count()==1;assert 'X | El proveedor' in page.locator('#matrix').inner_text();checks.append('Caso propio en blanco, aviso de cambios y revisión de texto original')
  page.locator('#file').set_input_files({'name':'caso.txt','mimeType':'text/plain','buffer':b'K1 | Precio anual: 1000 euros.'});expect(page.locator('#contract')).to_have_value('K1 | Precio anual: 1000 euros.');expect(page.locator('#status')).to_contain_text('Pendiente');checks.append('Importar TXT respeta identificadores y limpia expediente anterior')
  page.select_option('#scenario','contradiction');page.click('#run');page.locator('.stage').nth(2).click();assert 'contradicción' in page.locator('#output').inner_text();checks.append('Contradicción de renovación detectada por reglas');page.screenshot(path=str(shots/'06_contradiccion.png'))
  page.select_option('#scenario','dup');page.click('#run');assert 'duplicados' in page.locator('#error').inner_text();checks.append('Duplicados bloqueados')
  page.select_option('#mode','ollama');page.select_option('#scenario','attack');page.click('#run');expect(page.locator('#status')).to_contain_text('interrumpido',timeout=20000);assert 'inyección' in page.locator('#error').inner_text();checks.append('Inyección conocida bloqueada antes del modelo');page.screenshot(path=str(shots/'07_inyeccion_bloqueada.png'))
  page.select_option('#scenario','base');page.click('#run');expect(page.locator('#status')).to_contain_text('interrumpido',timeout=20000);assert 'Ollama' in page.locator('#error').inner_text();checks.append('Indisponibilidad real de Ollama: parada sin informe');page.screenshot(path=str(shots/'08_modelo_no_disponible.png'));# Simulate persistent bad risk output through the real HTTP server, not a model.
  import colmena, test_colmena
  original_run=srv.colmena.run
  def bad_risks(i,c,p,retry):
   return ('[]',{}) if i==2 else test_colmena.backend(i,c,p,retry)
  try:
   srv.colmena.run=lambda c,emit:original_run(c,emit,backend=bad_risks,info=test_colmena.info,recover=True)
   page.select_option('#scenario','missing');page.click('#run')
   expect(page.locator('#status')).to_contain_text('respaldo automático',timeout=20000)
   expect(page.locator('.stage').nth(2)).to_contain_text('Respaldo')
   page.locator('.stage').nth(2).click()
   expect(page.locator('#output')).to_contain_text('Respaldo automático')
   expect(page.locator('#report')).to_contain_text('No equivale a seis respuestas válidas de IA')
   assert 'C1' in page.locator('#output').inner_text()
   checks.append('Recuperación técnica con fixture: bot 3, datos incompletos, respaldo visible')
  finally:srv.colmena.run=original_run
  assert not errors,errors;b.close()
finally:server.shutdown();server.server_close()
(p/'pruebas_interfaz.json').write_text(json.dumps({'motor':'Chromium; reglas reales y fallo real del modelo no instalado; '+('puente Playwright-Python hacia servidor HTTP real (navegación directa bloqueada en el entorno)' if bridge else 'navegación HTTP directa'),'pruebas':checks,'errores_javascript':errors},ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS',len(checks),'pruebas de interfaz')
