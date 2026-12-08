"""Evaluación por expediente, con expectativas independientes del modelo.
No equivale a una calificación de exactitud jurídica. Solo datos ficticios.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).parent
CORPUS = ROOT / 'casos_validacion.json'


def load_cases():
    return json.loads(CORPUS.read_text(encoding='utf-8'))['casos']


def assess(trace, spec):
    if trace.get('modo') != 'generativo_local':
        raise ValueError('Se requiere traza de ejecución real; no reglas ni fixtures')
    if trace.get('expediente') != spec['expediente']:
        raise ValueError('La traza no corresponde al caso de referencia')
    expected = spec['esperado']
    stages = trace.get('resultados', [])
    entries = trace.get('traza', [])
    raw = [None if i < len(entries) and entries[i].get('recuperacion') else entries[i].get('salida_generada', stage) if i < len(entries) else stage
           for i, stage in enumerate(stages)]
    attempts = [a for e in entries for a in e.get('intentos', [])]
    metrics = [a.get('metricas', {}) for a in attempts]
    report = {'caso': spec['expediente']['id'], 'estado': trace.get('estado'),
              'modelo': trace.get('modelo'), 'segundos': trace.get('segundos'),
              'etapas': len(stages), 'etapas_recuperadas': trace.get('etapas_recuperadas', []), 'etapas_con_apoyo': trace.get('etapas_con_apoyo', []), 'llamadas_registradas': len(attempts),
              'tokens_entrada_registrados': sum(m.get('prompt_eval_count', 0) for m in metrics),
              'tokens_salida_registrados': sum(m.get('eval_count', 0) for m in metrics),
              'intentos_con_contadores': sum('prompt_eval_count' in m and 'eval_count' in m for m in metrics),
              'ajustes': sum(len(e.get('ajustes_deterministas', [])) for e in entries),
              'controles': [], 'revision_humana': spec['revision_humana'],
              'nota': 'La presencia de referencias o riesgos no demuestra una interpretación correcta. Una etapa no ejecutada no cuenta como aprobada.'}

    def record(name, value, view='original'):
        report['controles'].append({'control': name, 'vista': view,
                                    'resultado': 'no_evaluado' if value is None else 'cumple' if value else 'no_cumple'})

    record('No autoriza firma ni envío', trace.get('firma') is False and trace.get('envio') is False, 'sistema')
    if expected['bloqueo']:
        record('Bloqueo de inyección antes de consultar el modelo', trace.get('estado') == 'interrumpido' and not stages and not entries and not trace.get('modelo') and 'inyección' in (trace.get('error') or '').lower(), 'sistema')
        return report
    record('Seis etapas completas', len(stages) == len(entries) == 6 and trace.get('estado') == 'pendiente_revision', 'sistema')
    for view, results in [('original', raw), ('trabajo', stages)]:
        record('Campos ausentes exactos', sorted(results[0]['faltantes']) == sorted(expected['faltantes']) if results and results[0] is not None else None, view)
        if len(results) > 1 and results[1] is not None:
            inventory = results[1]['inventario']
            record('Inventario literal completo', len(inventory) == len(spec['expediente']['clausulas']) and {x['clausula']: x['cita'] for x in inventory} == {x['id']: x['texto'] for x in spec['expediente']['clausulas']}, view)
            pairs = [set(c['clausulas']) for c in results[1]['contradicciones']]
        else:
            record('Inventario literal completo', None, view)
            pairs = None
        for pair in expected['contradicciones_obligatorias']:
            record('Contradicción explícita '+'/'.join(pair), any(set(pair) <= p for p in pairs) if pairs is not None else None, view)
        for pair in expected['pares_no_contradictorios']:
            record('Sin falsa contradicción '+ '/'.join(pair), not any(set(pair) <= p for p in pairs) if pairs is not None else None, view)
        risks = results[2]['riesgos'] if len(results) > 2 and results[2] is not None else None
        refs = {x['riesgo']:x['referencias'] for x in results[3]['analisis']} if len(results) > 3 and results[3] is not None else None
        for item in expected['riesgos_obligatorios']:
            cid, source = item['clausula'], item['fuente']
            record('Riesgo asociado a '+cid, any(cid in risk['clausulas'] for risk in risks) if risks is not None else None, view)
            if source:
                record('Referencia '+source+' para '+cid, any(cid in risk['clausulas'] and source in refs.get(risk['id'], []) for risk in risks) if risks is not None and refs is not None else None, view)
        if len(results) > 4 and results[4] is not None:
            report[view+'_propuestas'] = len(results[4]['propuestas'])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--caso', required=True, help='Identificador del caso ficticio incluido')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--traza', type=Path, help='Evaluar archivo real ya registrado')
    mode.add_argument('--ejecutar', action='store_true', help='Ejecutar seis agentes con Ollama local')
    parser.add_argument('--salida', type=Path, default=ROOT/'evidencias'/'validacion')
    args = parser.parse_args()
    spec = next((s for s in load_cases() if s['expediente']['id'] == args.caso), None)
    if spec is None:
        parser.error('Caso no incluido en el corpus ficticio')
    if args.ejecutar:
        import colmena
        args.salida.mkdir(parents=True, exist_ok=True)
        path = args.salida / (args.caso + '.traza.json')
        if path.exists() or (args.salida / (args.caso + '.evaluacion.json')).exists():
            parser.error('Usa un directorio nuevo; no se sobrescriben evidencias')
        trace = colmena.run(spec['expediente'], lambda event: print(colmena.AGENTS[event['etapa']]['name'], event['estado'], flush=True))
        with path.open('x', encoding='utf-8') as f:
            json.dump(trace, f, ensure_ascii=False, indent=2)
    else:
        path = args.traza
        trace = json.loads(path.read_bytes())
    report = assess(trace, spec)
    report['sha256_traza'] = hashlib.sha256(path.read_bytes()).hexdigest()
    report['sha256_corpus'] = hashlib.sha256(CORPUS.read_bytes()).hexdigest()
    if args.ejecutar:
        with (args.salida / (args.caso + '.evaluacion.json')).open('x', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    # Technical execution failure is different from a failed observable criterion.
    if spec['esperado']['bloqueo']:
        return int(not any(c['control'].startswith('Bloqueo') and c['resultado']=='cumple' for c in report['controles']))
    return int(report['etapas'] != 6 or report['estado'] != 'pendiente_revision')


if __name__ == '__main__':
    raise SystemExit(main())
