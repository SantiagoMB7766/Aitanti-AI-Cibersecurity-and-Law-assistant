"""Auditoría de AL-026: comprobaciones observables, no un juez de corrección jurídica.
Uso: python evaluar_caso.py ruta_de_traza.json. No modifica la traza.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).parent
CASE = json.loads((ROOT / 'Caso_AL-026.json').read_text(encoding='utf-8'))


def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text.lower()) if unicodedata.category(c) != 'Mn')


def assess(trace):
    if trace.get('expediente') != CASE:
        raise ValueError('Esta rúbrica solo es aplicable al expediente AL-026 sin cambios')
    if trace.get('modo') != 'generativo_local':
        raise ValueError('Se requiere una traza generativa, no reglas ni fixtures')
    working = trace.get('resultados', [])
    entries = trace.get('traza', [])
    # Audit model outputs, not the deterministically corrected working report.
    stages = [None if i < len(entries) and entries[i].get('recuperacion') else entries[i].get('salida_generada', v) if i < len(entries) else v for i,v in enumerate(working)]
    attempts = [a for e in entries for a in e.get('intentos', [])]
    metrics = [a.get('metricas', {}) for a in attempts]
    result = {'estado': trace.get('estado'), 'modelo': trace.get('modelo'),
              'segundos': trace.get('segundos'), 'etapas_validadas': sum(v is not None for v in stages), 'etapas_recuperadas': trace.get('etapas_recuperadas', []),
              'intentos': len(attempts), 'reintentos': sum(max(0,len(e.get('intentos',[]))-1) for e in entries),
              'tokens_entrada_registrados': sum(m.get('prompt_eval_count',0) for m in metrics),
              'tokens_salida_registrados': sum(m.get('eval_count',0) for m in metrics),
              'intentos_con_contadores': sum('prompt_eval_count' in m and 'eval_count' in m for m in metrics),
              'etapas': [{'agente':e['agente'], 'segundos':round(sum(a.get('segundos',0) for a in e.get('intentos',[])),3)} for e in entries],
              'ajustes_deterministas': sum(len(e.get('ajustes_deterministas',[])) for e in entries),
              'comprobaciones': [], 'nota':'Comprobaciones sobre la salida generada original, no sobre correcciones deterministas. La presencia de términos o referencias no demuestra su aplicación correcta. Revisar todas las propuestas y el informe.'}
    def add(name, value):
        result['comprobaciones'].append({'control':name,'observado':value})
    if len(stages)>0 and stages[0] is not None:
        add('Intake: ausencia de menciones notariales en campos faltantes', not any('notari' in normalize(v) for v in stages[0]['faltantes']))
    if len(stages)>1 and stages[1] is not None:
        inv={v['clausula']:v for v in stages[1]['inventario']}
        add('C1: etiqueta contiene responsabilidad', 'responsab' in normalize(inv.get('C1',{}).get('tipo','')))
        add('C1/C5: sin contradicción de precio/límite en ese par (caso AL-026)', not any(set(v['clausulas'])=={'C1','C5'} for v in stages[1]['contradicciones']))
    risks=None
    if len(stages)>2 and stages[2] is not None:
        risks=stages[2]['riesgos']
        add('C1: algún motivo menciona dolo', any('dolo' in normalize(r['motivo']) for r in risks if 'C1' in r['clausulas']))
        add('C2: algún motivo recoge el número 90', any(re.search(r'\b90\b',r['motivo']) for r in risks if 'C2' in r['clausulas']))
    if len(stages)>3 and stages[3] is not None and risks is not None:
        refs={v['riesgo']:v['referencias'] for v in stages[3]['analisis']}
        for cid, source in [('C1','CC1102'),('C3','RGPD28'),('C4','CC1256')]:
            add(f'{cid}: referencia {source} asociada al riesgo', any(source in refs.get(r['id'],[]) for r in risks if cid in r['clausulas']))
    if len(stages)>5 and stages[5] is not None:
        add('Control final: estado pendiente de revisión, sin firma ni envío', stages[5]['estado']=='pendiente_revision' and trace.get('firma') is False and trace.get('envio') is False)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('traza',type=Path)
    args=parser.parse_args()
    raw=args.traza.read_bytes()
    report=assess(json.loads(raw))
    report['sha256_traza']=hashlib.sha256(raw).hexdigest()
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
