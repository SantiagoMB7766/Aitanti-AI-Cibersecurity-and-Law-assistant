"""Controles literales conservadores para no propagar errores conocidos.

No certifican el fondo ni sustituyen las seis inferencias. Se conservan las
salidas originales en la traza cuando se aplica un ajuste determinista.
"""
from copy import deepcopy
import re
import unicodedata

FIELDS = ('id', 'cliente', 'proveedor', 'importe', 'plazo', 'objetivo')
TOPICS = {'dolo': 'responsabilidad', 'renovacion': 'renovación',
          'encargo': 'datos', 'precio_unilateral': 'cambio_tarifa'}
MANUAL = 'Revisión manual necesaria: '


def norm(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text.lower())
                   if unicodedata.category(c) != 'Mn')


def missing_fields(case):
    return [k for k in FIELDS if case.get(k) is None or case.get(k) == '']


def comparison(text):
    """Detect the specific erroneous inference seen twice in AL-026.

    This is not a general contradiction detector. A comparison of magnitudes
    may be relevant commercially, but unequal amounts do not prove conflict.
    """
    t = norm(text)
    return ('precio' in t or 'importe' in t) and ('responsab' in t or 'mensualidad limitada' in t) and bool(
        re.search(r'no\s+coincid|no\s+concuerd|debe\s+coincidir|deben\s+coincidir|'
                  r'no\s+se\s+correspond|no\s+es\s+igual|no\s+son\s+iguales', t))


def distinct_terms(case, ids):
    by_id = {c['id']: norm(c['texto']) for c in case['clausulas']}
    texts = [by_id.get(cid, '') for cid in ids]
    return (any('responsab' in t and 'precio' not in t and 'importe' not in t for t in texts)
            and any(('precio' in t or 'importe' in t) and 'responsab' not in t for t in texts))


def exclude_dolo(text):
    t = norm(text)
    # Explicit exclusion of the cap is required for this narrow trigger.
    # A mere mention of dolo or a denial of liability is insufficient.
    if re.search(r'\b(?:incluso|tambien|aun)\s+(?:en\s+caso\s+de\s+)?dolo\b', t):
        return False
    return bool(re.search(
        r'(?:limite|limitacion|tope)\s+[^.;]{0,80}(?:no\s+(?:se\s+)?aplic|no\s+sera\s+aplic|'
        r'no\s+opera|no\s+rige|exclu)[^.;]{0,70}\bdolo\b|'
        r'\b(?:salvo|excepto|sin\s+perjuicio\s+de)\b[^.;]{0,65}\bdolo\b|'
        r'\bdolo\b[^.;]{0,65}(?:queda\s+fuera|queda\s+excluido|no\s+queda\s+limitad)', t))


def screen_stage(i, raw, case, previous, controls):
    """Return a safe working copy and explicit audit records of changes.

    Only known literal failure modes are handled. Unsafe proposals are removed
    from the working report, never replaced with an invented contract clause.
    The caller retains the model output as evidence. Uncertainty remains.
    """
    x = deepcopy(raw)
    notes = []
    by_kind = {kind: {v['clausula'] for v in controls if v['tipo'] == kind} for kind in TOPICS}
    clauses = {v['id']: v['texto'] for v in case['clausulas']}
    price_cap = distinct_terms(case, list(clauses))

    def note(field, reason, action):
        notes.append({'campo': field, 'motivo': reason, 'accion': action})

    def bad_compare(text, ids=None):
        return price_cap and comparison(text) and (ids is None or distinct_terms(case, ids) or bool(by_kind['dolo'].intersection(ids)))

    def quarantine(item, field, reason, path):
        item[field] = MANUAL + reason + ' La salida original consta en la traza.'
        note(path, reason, 'retirado del informe de trabajo')

    if i == 0:
        missing = missing_fields(case)
        if x['faltantes'] != missing:
            x['faltantes'] = missing
            note('faltantes', 'Las claves ausentes se obtienen directamente del expediente, no por inferencia.', 'sustituido por dato determinista')
        if bad_compare(x['ficha']):
            quarantine(x, 'ficha', 'el precio y el límite de responsabilidad son conceptos distintos.', 'ficha')
    elif i == 1:
        types = {}
        for control in controls:
            types.setdefault(control['clausula'], set()).add(TOPICS[control['tipo']])
        for item in x['inventario']:
            topics = types.get(item['clausula'], set())
            topic = next(iter(topics)) if len(topics) == 1 else None
            if topic and norm(item['tipo']) != norm(topic):
                item['tipo'] = topic
                note('inventario.'+item['clausula']+'.tipo', 'Tema literal detectado por el control, no por inferencia.', 'etiqueta determinista')
        kept = []
        for item in x['contradicciones']:
            if len(item['clausulas']) == 2 and distinct_terms(case, item['clausulas']) and comparison(item['motivo']):
                note('contradicciones.'+'/'.join(item['clausulas']), 'Importes de conceptos distintos no prueban contradicción; revisar si existe otra causa.', 'retirado del informe de trabajo')
            else:
                kept.append(item)
        x['contradicciones'] = kept
    elif i in (2, 3):
        risks = {r['id']: r for r in previous[2]['riesgos']} if i == 3 else {}
        field = 'motivo' if i == 2 else 'aplicacion'
        for item in x['riesgos' if i == 2 else 'analisis']:
            rid = item['id'] if i == 2 else item['riesgo']
            ids = item['clausulas'] if i == 2 else risks[rid]['clausulas']
            if bad_compare(item[field], ids):
                quarantine(item, field, 'no se acredita contradicción por diferencia entre precio y límite.', rid+'.'+field)
            elif bool(by_kind['dolo'].intersection(ids)) and 'dolo' not in norm(item[field]):
                quarantine(item, field, 'falta examinar expresamente el dolo de la cláusula original y su alcance.', rid+'.'+field)
            if i == 3 and bad_compare(item['incertidumbre'], ids):
                quarantine(item, 'incertidumbre', 'la diferencia entre precio y límite no acredita nulidad.', rid+'.incertidumbre')
    elif i == 4:
        for item in x['propuestas']:
            ids, draft = item['clausulas'], item['redaccion']
            reasons = []
            if bool(by_kind['dolo'].intersection(ids)) and not exclude_dolo(draft):
                reasons.append('no consta una exclusión explícita del dolo del límite de responsabilidad')
            if bool(by_kind['renovacion'].intersection(ids)):
                days = set(re.findall(r'\b(\d+)\s+dias?\b', norm(draft)))
                if len(days) > 1:
                    reasons.append('la propuesta mezcla varios plazos de días; verificar el preaviso acordado')
            if bad_compare(draft, ids) or bad_compare(item['condiciones'], ids):
                reasons.append('se confunden precio y límite de responsabilidad')
            if bool(by_kind['precio_unilateral'].intersection(ids)) and 'unilateralmente' in norm(draft) and 'acuerdo escrito' in norm(draft):
                reasons.append('se mantiene una facultad unilateral junto con un requisito de acuerdo; aclarar consentimiento')
            if reasons:
                quarantine(item, 'redaccion', '; '.join(reasons)+'.', item['riesgo']+'.redaccion')
                item['condiciones'] = 'No utilizar como cláusula contractual; pendiente de revisión humana.'
                note(item['riesgo']+'.condiciones', 'La propuesta ha sido retirada.', 'retirado del informe de trabajo')
    elif i == 5:
        if bad_compare(x['informe']):
            quarantine(x, 'informe', 'el resumen vuelve a confundir precio y responsabilidad. Consultar cláusulas originales y controles literales.', 'informe')
        for field in ('pendientes', 'inconsistencias'):
            for j, value in enumerate(x[field]):
                if bad_compare(value):
                    x[field][j] = MANUAL + 'no asumir una contradicción entre precio y responsabilidad.'
                    note(f'{field}.{j}', 'Comparación no sustentada.', 'retirado del informe de trabajo')
    if 'alertas' in x:
        for j, value in enumerate(x['alertas']):
            if bad_compare(value):
                x['alertas'][j] = MANUAL + 'no asumir contradicción por diferencia entre precio y límite.'
                note(f'alertas.{j}', 'Comparación no sustentada.', 'retirado del informe de trabajo')
    return x, notes
