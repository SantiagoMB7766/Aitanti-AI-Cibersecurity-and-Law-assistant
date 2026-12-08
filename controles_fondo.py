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
                  r'no\s+se\s+correspond|no\s+es\s+igual|no\s+son\s+iguales|'
                  r'contradiccion\s+entre\s+(?:el\s+)?precio[^;\n]{0,100}responsab|'
                  r'contradice\s+directamente\s+(?:el\s+)?precio', t))


def distinct_terms(case, ids):
    by_id = {c['id']: norm(c['texto']) for c in case['clausulas']}
    texts = [by_id.get(cid, '') for cid in ids]
    return (any('responsab' in t and 'precio' not in t and 'importe' not in t for t in texts)
            and any(('precio' in t or 'importe' in t) and 'responsab' not in t for t in texts))


def linked_price_cap_assertion(text, case, ids=None):
    """Recognise the explicit two-clause false conflict from the tenth trace.

    The clause IDs must actually identify a liability clause and a price
    clause. A mixed assertion is not discarded merely for mentioning amounts.
    """
    t = norm(text).strip()
    labels = {norm(c['id']): c['id'] for c in case['clausulas']}
    item = re.fullmatch(
        r'(?:clausula\s+)?([\w-]+)\s+establece\s+una\s+responsabilidad\s+mensual\s+de\s+[\d.,]+\s+euros,\s+mientras\s+que\s+(?:la\s+clausula\s+)?([\w-]+)\s+indica\s+un\s+precio\s+anual\s+de\s+[\d.,]+\s+euros\.\s+esto\s+es\s+contradictorio\.?', t)
    summary = None if ids is not None else re.search(
        r'\binconsistencias\s+en\s+las\s+clausulas\s+([\w-]+)\s+y\s+([\w-]+),\s+que\s+establecen\s+responsabilidad\s+mensual\s+y\s+precio\s+anual\s+respectivamente\b', t)
    match = item or summary
    if not match or any(k not in labels for k in match.groups()):
        return False
    linked = [labels[k] for k in match.groups()]
    return (ids is None or set(linked) == set(ids)) and distinct_terms(case, linked)


def monthly_cap_comparison(text, case, ids=()):
    """Known false conflict: price vs a monthly amount in a liability clause."""
    t=norm(text)
    if not re.search(r'\b(?:precio|importe)\s+anual\b[^;\n]{0,120}\bno\s+coincide\b[^;\n]{0,80}\bmensualidad\b',t):
        return False
    clauses={c['id']:norm(c['texto']) for c in case['clausulas']}
    linked=set(ids)
    linked.update(cid for cid in clauses if re.search(r'(?<![\w-])'+re.escape(norm(cid))+r'(?![\w-])',t))
    caps={cid for cid,body in clauses.items() if 'responsab' in body and 'mensualidad' in body and 'precio' not in body and 'importe' not in body}
    prices={cid for cid,body in clauses.items() if 'precio' in body and 'responsab' not in body}
    # Require explicit linkage to a liability clause, never just two unequal amounts.
    return bool(linked & caps and prices and (linked & prices or len(prices)==1))


def no_conflict_statement(text):
    """Recognise an isolated explicit denial, not a conflict with qualifications."""
    t=norm(text).strip().rstrip('.')
    return bool(re.fullmatch(r'(?:el\s+)?precio\s+y\s+(?:(?:el\s+)?tope|(?:el\s+)?limite)\s+de\s+responsabilidad\s+distintos\s+no\s+constituyen\s+por\s+si\s+solos\s+contradiccion',t))


def exclude_dolo(text):
    """Recognise only clear, affirmative exceptions to a liability cap.

    This is a conservative screening rule, not interpretation of a contract.
    Ambiguous or unrecognised drafting is sent to human review.
    """
    t = norm(text)
    if re.search(r'\b(?:incluso|tambien|aun)\s+(?:en\s+caso\s+de\s+)?dolo\b', t):
        return False
    if re.search(r'\b(?:no\s+(?:se\s+)?respond\w*|exim\w*|renunci\w*|exclu\w*\s+la\s+responsabilidad)\b[^.;]{0,90}\bdolo\b', t):
        return False
    if re.search(r'\b(?:salvo|excepto)\b[^.;]{0,65}\b(?:no|sin)\b[^.;]{0,35}\bdolo\b', t):
        return False
    # Require the grammatical subject to be the cap, not liability itself.
    cap = r'\b(?:el\s+(?:limite|tope)|la\s+limitacion)(?:\s+de\s+responsabilidad)?'
    exception = r'\b(?:salvo|excepto)\s+(?:en\s+caso\s+de\s+)?dolo\b'
    return bool(re.search(
        cap + r'\s+(?:no\s+(?:se\s+)?aplica(?:ra)?|no\s+sera\s+aplicable|no\s+opera|no\s+rige)\s+(?:en\s+caso\s+de\s+|al\s+|a\s+)?dolo\b|'
        r'\b(?:la\s+)?responsabilidad\b[^.;]{0,70}\bse\s+limita\s+a\b[^.;]{1,100}' + exception + r'|'
        r'\bdolo\s+(?:queda\s+fuera|queda\s+excluido)\s+del\s+(?:limite|tope)\b', t))


def bilateral_price(text):
    """Client's fictitious written-agreement policy, not a rule of law."""
    t = norm(text)
    # Remove explicitly prohibited unilateral changes before checking positives.
    rest = re.sub(r'\bno\s+(?:se\s+)?(?:podra|podran|puede|pueden)\s+modificar\s+unilateralmente\b', '', t)
    if re.search(r'\b(?:sin|no\s+(?:se\s+)?(?:exige|exigira|requiere|requerira|necesita|necesitara))\b[^.;]{0,40}\b(?:acuerdo|consentimiento)\b', t):
        return False
    return ('unilateralmente' not in rest and bool(re.search(
        r'\bacuerdo\s+(?:previo\s+)?escrito\s+de\s+ambas\s+partes\b|'
        r'\bacuerdo\s+de\s+ambas\s+partes\s+por\s+escrito\b|'
        r'\bconsentimiento\s+escrito\s+de\s+ambas\s+partes\b', t)))


def renewal_policy(text):
    """Require one explicit notice period within the fictional 30-day policy."""
    t = norm(text)
    days = re.findall(r'\b(\d+)\s+dias?\b', t)
    return (len(set(days)) == 1 and 0 < int(days[0]) <= 30
            and bool(re.search(r'\b(?:aviso|preaviso|antelacion)\b', t))
            and not bool(re.search(r'\bsin\s+(?:previo\s+)?(?:aviso|preaviso)\b', t)))


def processing_policy(text):
    """Fictional client policy: written agreement before signing, not a blanket GDPR timing rule."""
    t = norm(text)
    if re.search(r'\b(?:tras|despues de|posterior a)\s+la\s+firma\b', t):
        return False
    return bool(re.search(r'\b(?:anexo|acuerdo|contrato)\b[^.;]{0,120}\b(?:antes de|previo a|previamente a)\s+la\s+firma\b', t))


def literal_observations(case):
    """Positive textual evidence, not a finding of legal validity.

    Keep original wording in the case; the model receives only short signals.
    No absence of a signal is evidence of a breach.
    """
    out=[]
    for clause in case['clausulas']:
        text=clause['texto']
        t=norm(text)
        cid=clause['id']
        if exclude_dolo(text):
            out.append({'clausula':cid,'hecho':'Excepción expresa del dolo respecto del límite; no afirmar que falta.'})
        if 'renovacion automatica' in t:
            match=re.search(r'\b(\d+)\s+dias?\s+de\s+antelacion\b',t)
            if match:
                out.append({'clausula':cid,'hecho':'Preaviso expreso: '+match[1]+' días. No equivale a ausencia de aviso.'})
        if re.search(r'\b(?:tarifa|tarifas|precio|precios)\b',t) and bilateral_price(text):
            out.append({'clausula':cid,'hecho':'Acuerdo escrito bilateral expreso; no afirmar que falta.'})
    return out


def unchanged_draft(text, originals):
    """A verbatim copy is not a new contractual alternative."""
    def clean(s):
        return ' '.join(s.split())
    return bool(originals) and clean(text)==clean(' '.join(originals))


def wrong_source_1255(text):
    t = norm(text)
    return bool(re.search(r'\b1255\b[^.;]{0,160}\barbitrio\b', t))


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
        return (price_cap and comparison(text) and (ids is None or distinct_terms(case, ids) or bool(by_kind['dolo'].intersection(ids)))) or monthly_cap_comparison(text,case,ids or ()) or linked_price_cap_assertion(text,case,ids)

    def quarantine(item, field, reason, path):
        item[field] = MANUAL + reason + ' La salida original consta en la traza.'
        note(path, reason, 'retirado del informe de trabajo')

    if i == 0:
        missing = missing_fields(case)
        if x['faltantes'] != missing:
            x['faltantes'] = missing
            note('faltantes', 'Las claves ausentes se obtienen directamente del expediente, no por inferencia.', 'sustituido por dato determinista')
            if re.search(r'\b(?:faltantes|datos ausentes|campos ausentes)\s*:',norm(x['ficha'])):
                quarantine(x,'ficha','la ficha incluye una lista de faltantes que no concuerda con los campos confirmados. Consultar el expediente original y los faltantes estructurados.', 'ficha')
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
            if len(item['clausulas']) == 2 and distinct_terms(case, item['clausulas']) and (bad_compare(item['motivo'],item['clausulas']) or no_conflict_statement(item['motivo'])):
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
            elif ids and set(ids)<=by_kind['renovacion'] and re.search(r'\bsin\s+(?:previo\s+)?(?:aviso|preaviso)\b',norm(item[field])):
                quarantine(item, field, 'la cláusula de renovación tiene preaviso expreso; comprobar plazo y alcance.', rid+'.'+field)
            if i == 3 and bad_compare(item['incertidumbre'], ids):
                quarantine(item, 'incertidumbre', 'la diferencia entre precio y límite no acredita nulidad.', rid+'.incertidumbre')
            if i == 3 and wrong_source_1255(item[field]):
                quarantine(item, field, 'la regla sobre el arbitrio de una parte corresponde al art. 1256 CC, no al 1255; revisar pertinencia.', rid+'.'+field)
            if i == 3 and bool(by_kind['encargo'].intersection(ids)) and 'nula' in norm(item['incertidumbre']) and 'antes de la firma' in norm(item[field]):
                quarantine(item, 'incertidumbre', 'no deducir nulidad por el momento de firma: distinguir política interna y comienzo del tratamiento.', rid+'.incertidumbre')
    elif i == 4:
        for item in x['propuestas']:
            ids, draft = item['clausulas'], item['redaccion']
            reasons = []
            if unchanged_draft(draft,[clauses[cid] for cid in ids]):
                reasons.append('la propuesta reproduce literalmente el contrato; justificar si procede mantenerlo o redactar una alternativa')
            if bool(by_kind['dolo'].intersection(ids)) and not exclude_dolo(draft):
                reasons.append('no consta una exclusión explícita del dolo del límite de responsabilidad')
            if bool(by_kind['renovacion'].intersection(ids)) and not renewal_policy(draft):
                reasons.append('no consta un único preaviso de hasta 30 días conforme a la política ficticia; negociar y revisar')
            if bool(by_kind['encargo'].intersection(ids)) and not processing_policy(draft):
                reasons.append('no consta acuerdo de tratamiento antes de la firma conforme a la política ficticia; revisar también antes del inicio del tratamiento')
            if bad_compare(draft, ids) or bad_compare(item['condiciones'], ids):
                reasons.append('se confunden precio y límite de responsabilidad')
            if bool(by_kind['precio_unilateral'].intersection(ids)) and not bilateral_price(draft):
                reasons.append('no consta acuerdo escrito de ambas partes conforme a la política ficticia; revisar la facultad de modificación')
            if reasons:
                quarantine(item, 'redaccion', '; '.join(reasons)+'.', item['riesgo']+'.redaccion')
                item['condiciones'] = 'No utilizar como cláusula contractual; pendiente de revisión humana.'
                note(item['riesgo']+'.condiciones', 'La propuesta ha sido retirada.', 'retirado del informe de trabajo')
    elif i == 5:
        if bad_compare(x['informe']):
            quarantine(x, 'informe', 'el resumen vuelve a confundir precio y responsabilidad. Consultar cláusulas originales y controles literales.', 'informe')
        withdrawn=[p['riesgo'] for p in (previous[4].get('propuestas',[]) if len(previous)>4 else []) if p['redaccion'].startswith(MANUAL) and p['condiciones']=='No utilizar como cláusula contractual; pendiente de revisión humana.']
        if withdrawn and re.search(r'\bpropuestas\b[^.;]{0,180}\b(?:adecuadas|correctas|resueltas)\b',norm(x['informe'])):
            quarantine(x,'informe','el resumen califica de adecuadas propuestas retiradas por controles: '+', '.join(withdrawn)+'. Consultar el registro de propuestas.', 'informe')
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
    # Keep order and remove only exact duplicates; preserve all originals in trace.
    for field in ('alertas','pendientes','inconsistencias'):
        if field in x:
            unique=list(dict.fromkeys(x[field]))
            if len(unique)!=len(x[field]):
                note(field,'Se eliminaron '+str(len(x[field])-len(unique))+' entradas idénticas.','deduplicación literal')
                x[field]=unique
    return x, notes
