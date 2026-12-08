"""Genera una vista offline a partir de una traza generativa histórica real.
No ejecuta modelos ni modifica la evidencia. Todos los datos se escapan como texto.
"""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).parent
RUN_ID = '48088222904'
TRACE = ROOT/'evidencias'/'historico'/('inferencia_'+RUN_ID+'.json')
RUN_URL = 'https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/'+RUN_ID
EXPECTED_SHA = 'a4983ae01792ca5b4dfedd54b13e6707c981d159988b63b66a9e19f2ada68db0'
ROLES = ['Apertura del expediente', 'Inventario contractual', 'Registro de riesgos', 'Fundamentación jurídica', 'Propuestas de negociación', 'Control y revisión humana']
REVIEW = [
    'La lista estructurada de campos faltantes se corrigió. El resumen original menciona como ausentes datos que sí constan; requiere contraste.',
    'El control retiró una falsa contradicción entre precio anual y límite de responsabilidad. No son magnitudes contractuales equivalentes.',
    'C2 establece un aviso de 90 días. El modelo lo interpretó como inexistente; el máximo de 30 días es política ficticia, no exigencia legal.',
    'Las tres referencias requeridas están presentes. El modelo atribuyó al art. 1255 una regla del art. 1256 CC; las citas no garantizan una aplicación correcta.',
    'R1 y R4 se retiraron en esta ejecución. R2 y R3 tampoco cumplen la política ficticia: 30 días y anexo antes de firma. La revisión posterior endureció los cuatro controles. No utilizar estos borradores para firmar.',
    'El informe no detectó adecuadamente todos los problemas de C3. Las seis etapas completadas no certifican el fondo ni autorizan la firma.'
]
CSS = '''
:root{color-scheme:light;--green:#193e37;--gold:#ab8755;--paper:#f6f5f0;--ink:#202a29;--line:#dce1dc;--muted:#60716c}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.5 system-ui,Arial,sans-serif}a{color:var(--green)}header{display:flex;align-items:center;justify-content:space-between;padding:18px 34px;background:var(--green);color:white;gap:20px}header strong{font:24px Georgia,serif;letter-spacing:1.6px}header small{display:block;color:#dfc89f;font-size:12px;letter-spacing:1.8px;text-transform:uppercase}header span{font-size:13px;border:1px solid #79918a;border-radius:4px;padding:7px 12px}.layout{display:grid;grid-template-columns:245px minmax(0,1fr);max-width:1550px;margin:auto;min-height:calc(100vh - 82px)}aside{border-right:1px solid var(--line);padding:24px 18px;position:sticky;top:0;align-self:start}aside p{font-size:12px;letter-spacing:1.2px;text-transform:uppercase;color:var(--muted);margin:0 12px 12px}nav a{display:block;text-decoration:none;padding:10px 12px;border:1px solid transparent;border-radius:5px;margin:5px 0;font-size:14px}nav a strong{display:block;font-weight:650}nav a span{display:block;color:var(--muted);font-size:12px}nav a[aria-current=page]{background:#e2ebe5;border-color:#c5d6cd}a:focus-visible,summary:focus-visible{outline:2px solid var(--gold);outline-offset:3px}main{padding:27px 38px 45px;min-width:0}section[hidden]{display:none}h1{font:36px/1.13 Georgia,serif;margin:8px 0 12px;color:var(--green);font-weight:normal}h2{font:23px Georgia,serif;color:var(--green);margin:20px 0 12px}h3{margin:0 0 6px;font-size:15px}p{margin:6px 0 12px}.eyebrow{font-size:12px;font-weight:650;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted)}.lead{color:var(--muted);max-width:950px}.notice{border-left:3px solid var(--gold);background:#f0e9db;padding:11px 15px;margin:15px 0;font-size:14px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:16px 0}.metric,.panel{background:white;border:1px solid var(--line);border-radius:5px;padding:15px 17px}.metric b{display:block;font:32px Georgia,serif;color:var(--green)}.metric small{font-size:13px;color:var(--muted)}.panel{margin:9px 0}.panel p{font-size:15px;white-space:pre-wrap;overflow-wrap:anywhere;margin:4px 0 8px}.panel strong{color:var(--green)}.panel .label{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.6px}.panel.alert{border-left:3px solid var(--gold)}.meta{display:flex;gap:12px;flex-wrap:wrap;font-size:13px;color:var(--muted);margin-bottom:15px}.table{width:100%;border-collapse:collapse;font-size:14px;background:white}.table td,.table th{padding:9px 12px;border-bottom:1px solid var(--line);text-align:left}.table th{font-size:12px;color:var(--muted);font-weight:600}.table td:last-child,.table th:last-child{text-align:right}details{border:1px solid var(--line);border-radius:5px;margin-top:12px;padding:10px 13px;background:#fff}summary{cursor:pointer;font-size:14px;font-weight:600}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:12px/1.45 ui-monospace,monospace;max-height:440px;overflow:auto;background:#f7f7f3;padding:10px}footer{color:var(--muted);font-size:12px;overflow-wrap:anywhere;margin-top:20px}.tags{display:flex;gap:7px;flex-wrap:wrap}.tags a{font-size:12px;border:1px solid var(--line);padding:3px 8px;text-decoration:none}.tags a:hover{text-decoration:underline}@media(max-width:850px){.layout{grid-template-columns:1fr}aside{position:static;border-right:0}nav{display:flex;flex-wrap:wrap}nav a{padding:6px 9px}main{padding:22px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}header{flex-wrap:wrap}}@media print{aside{display:none}.layout{display:block}section[hidden]{display:block!important}section{break-before:page}#inicio{break-before:auto}details{display:none}}
'''


def e(value):
    return escape(str(value), quote=True)


def json_view(value):
    return '<pre>'+e(json.dumps(value,ensure_ascii=False,indent=2))+'</pre>'


def box(title, body, extra='', alert=False):
    return '<article class="panel'+(' alert' if alert else '')+'"><h3>'+e(title)+'</h3><p>'+e(body)+'</p>'+extra+'</article>'


def render(raw):
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA:
        raise ValueError('La evidencia histórica no coincide con su SHA-256')
    x=json.loads(raw)
    if x['modo']!='generativo_local' or x['estado']!='pendiente_revision' or len(x['traza'])!=6 or len(x['resultados'])!=6 or x['firma'] or x['envio']:
        raise ValueError('No es una ejecución generativa histórica completa y pendiente de revisión')
    trace=x['traza']; outputs=x['resultados']; case=x['expediente']
    sec=[sum(a['segundos'] for a in t['intentos']) for t in trace]
    times=[format(v, '.1f').replace('.', ',') for v in sec]
    tokens=sum(a.get('metricas',{}).get(k,0) for t in trace for a in t['intentos'] for k in ('prompt_eval_count','eval_count'))
    changes=sum(len(t.get('ajustes_deterministas',[])) for t in trace)
    sources={s['id']:s for s in x['fuentes']}
    def links(ids):
        return '<div class="tags">'+''.join('<a href="'+e(sources[c]['url'])+'" target="_blank" rel="noopener noreferrer">'+e(c)+'</a>' for c in ids if c in sources)+'</div>'
    nav='<a href="#inicio" aria-current="page"><strong>Resumen del expediente</strong><span>Prueba registrada</span></a>'
    nav+=''.join(f'<a href="#etapa-{i+1}"><strong>{i+1:02d} · {e(t["agente"])}</strong><span>{e(ROLES[i])}</span></a>' for i,t in enumerate(trace))
    overview='<section id="inicio"><div class="eyebrow">Expediente '+e(case['id'])+' · datos ficticios</div><h1>Revisión contractual · evidencia registrada</h1><p class="lead">'+e(case['objetivo'])+'</p><div class="notice">Reproducción de una inferencia real de GitHub Actions, no ejecución en directo. Se muestran resultados de trabajo, errores y controles de la versión registrada. No constituye un dictamen.</div><div class="grid">'
    for value,label in [('6/6','Etapas completadas'),(f'{x["segundos"]:.1f}'.replace('.',',')+' s','Tiempo real en el runner'),(f'{tokens:,}'.replace(',','.'),'Tokens registrados'),(str(changes),'Ajustes deterministas'),(x['modelo']['modelo'],'Modelo local'),('No','Firma o envío autorizado')]:
        overview+='<div class="metric"><b>'+e(value)+'</b><small>'+e(label)+'</small></div>'
    overview+='</div><h2>Secuencia registrada</h2><table class="table"><thead><tr><th>Agente</th><th>Estado técnico</th><th>Tiempo</th></tr></thead><tbody>'
    for i,t in enumerate(trace):
        overview+=f'<tr><td>{e(t["agente"])}</td><td>Validado · revisión humana pendiente</td><td>{times[i]} s</td></tr>'
    overview+='</tbody></table><footer>Fuente: <a href="'+RUN_URL+'" target="_blank" rel="noopener noreferrer">GitHub Actions '+RUN_ID+'</a> · SHA-256 '+digest+'</footer></section>'
    sections=[overview]
    for i,t in enumerate(trace):
        r=outputs[i]; body=''
        if i==0:
            body=box('Ficha generada · requiere contraste',r['ficha'])+box('Campos estructurados ausentes tras el control', ', '.join(r['faltantes']) or 'Ninguno de los campos principales. Revisar el fondo del expediente.')
        elif i==1:
            body=''.join(box(v['clausula']+' · '+v['tipo'],v['cita']) for v in r['inventario'])
            body+=box('Contradicciones de trabajo',json.dumps(r['contradicciones'],ensure_ascii=False) if r['contradicciones'] else 'Ninguna en esta salida; no acredita ausencia de contradicciones.')
        elif i==2:
            body=''.join(box(v['id']+' · '+', '.join(v['clausulas'])+' · '+v['nivel'],v['motivo'],alert=v['nivel']=='ALTO') for v in r['riesgos'])
        elif i==3:
            body=''.join(box(v['riesgo'],v['aplicacion']+'\nIncertidumbre: '+v['incertidumbre'],links(v['referencias'])) for v in r['analisis'])
        elif i==4:
            body=''.join(box(v['riesgo']+' · '+', '.join(v['clausulas']),v['redaccion']+'\n'+v['condiciones'],alert=v['redaccion'].startswith('Revisión manual')) for v in r['propuestas'])
        else:
            body=box('Informe generado · no verificado jurídicamente',r['informe'])+box('Cuestiones pendientes','\n'.join(r['pendientes']) or 'No registradas por el modelo.')+box('Inconsistencias registradas','\n'.join(r['inconsistencias']) or 'No registradas por el modelo.')
        adjustments=t.get('ajustes_deterministas',[])
        panel=f'<section id="etapa-{i+1}" hidden><div class="eyebrow">Etapa {i+1:02d} / 06 · {e(ROLES[i])}</div><h1>{e(t["agente"])}</h1><div class="meta"><span>Tiempo real: {times[i]} s</span><span>Intentos: {len(t["intentos"])}</span><span>Ajustes: {len(adjustments)}</span></div><div class="notice">Salida registrada, pendiente de supervisión humana. La validación técnica no demuestra corrección jurídica.</div>'+body
        panel=panel.replace('</div>'+body, '</div><div class="notice"><strong>Revisión posterior documentada:</strong> '+e(REVIEW[i])+'</div>'+body, 1)
        if adjustments:
            panel+='<h2>Ajustes deterministas registrados</h2>'+''.join(box(v['campo'],v['motivo']+' · '+v['accion'],alert=True) for v in adjustments)
        panel+='<details><summary>Entrada original del agente</summary>'+json_view(t['entrada'])+'</details><details><summary>Salida generativa original (sin ajustes)</summary>'+json_view(t.get('salida_generada',r))+'</details><details><summary>Traza técnica e intentos</summary>'+json_view(t['intentos'])+'</details></section>'
        sections.append(panel)
    script='''(()=>{const pages=[...document.querySelectorAll('main section')];function show(){let id=location.hash.slice(1)||'inicio';if(!pages.some(p=>p.id===id))id='inicio';for(const p of pages)p.hidden=p.id!==id;for(const a of document.querySelectorAll('nav a')){if(a.hash==='#'+id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}window.scrollTo(0,0)}window.addEventListener('hashchange',show);show()})();'''
    return '<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; script-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'"><title>APOLO LAW FIRM · evidencia registrada</title><style>'+CSS+'</style></head><body><header><div><strong>APOLO LAW FIRM</strong><small>Revisión contractual · proyecto académico</small></div><span>Reproducción histórica · no ejecución en directo</span></header><div class="layout"><aside><p>Secuencia de seis agentes</p><nav aria-label="Etapas de la revisión">'+nav+'</nav></aside><main>'+''.join(sections)+'</main></div><script>'+script+'</script></body></html>\n'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--traza',type=Path,default=TRACE)
    p.add_argument('--salida',type=Path,default=ROOT/'Demostracion_AL026.html')
    args=p.parse_args()
    args.salida.write_text(render(args.traza.read_bytes()),encoding='utf-8')

if __name__=='__main__': main()
