"""Regresiones deterministas de fondo; NO son nuevas inferencias."""
import json
from pathlib import Path
import unittest
from controles_fondo import missing_fields, screen_stage, exclude_dolo, bilateral_price, renewal_policy, processing_policy, wrong_source_1255

ROOT = Path(__file__).parent
TRACE = ROOT/'evidencias/historico/inferencia_48072740662.json'

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trace = json.loads(TRACE.read_text(encoding='utf-8'))
        cls.case = cls.trace['expediente']
        cls.controls = cls.trace['controles_literales']
        cls.stages = cls.trace['resultados']

    def apply(self, i):
        return screen_stage(i,self.stages[i],self.case,self.stages[:i],self.controls)

    def test_missing_fields_from_original(self):
        out, notes = self.apply(0)
        self.assertEqual(out['faltantes'],[])
        self.assertTrue(notes)
        self.assertTrue(self.stages[0]['faltantes'])
        self.assertEqual(missing_fields(dict(self.case,importe=None)),['importe'])

    def test_false_contradiction_and_label(self):
        out, notes = self.apply(1)
        self.assertEqual(out['inventario'][0]['tipo'],'responsabilidad')
        self.assertEqual(out['contradicciones'],[])
        self.assertEqual(out['inventario'][0]['cita'],self.stages[1]['inventario'][0]['cita'])
        self.assertTrue(self.stages[1]['contradicciones'])

    def test_risk_and_research_quarantine(self):
        for i, key, field in [(2,'riesgos','motivo'),(3,'analisis','aplicacion')]:
            out, notes = self.apply(i)
            self.assertTrue(out[key][0][field].startswith('Revisión manual'))
            self.assertTrue(notes)
        out,_ = self.apply(3)
        self.assertEqual(out['analisis'][0]['referencias'],['CC1102'])

    def test_unsafe_draft_removed(self):
        out,notes = self.apply(4)
        for j in (0,1,3):
            self.assertTrue(out['propuestas'][j]['redaccion'].startswith('Revisión manual'))
        self.assertEqual(out['propuestas'][2],self.stages[4]['propuestas'][2])
        self.assertTrue(notes)
        self.assertIn('incluso en caso de dolo',self.stages[4]['propuestas'][0]['redaccion'])

    def test_final_summary_quarantine(self):
        out,notes = self.apply(5)
        self.assertTrue(out['informe'].startswith('Revisión manual'))
        self.assertEqual(out['estado'],'pendiente_revision')
        self.assertTrue(notes)

    def test_explicit_dolo_exception(self):
        self.assertTrue(exclude_dolo('El límite no será aplicable en caso de dolo.'))
        self.assertTrue(exclude_dolo('La responsabilidad se limita a doce mensualidades, salvo en caso de dolo.'))
        self.assertFalse(exclude_dolo('El límite se aplica incluso en caso de dolo.'))
        self.assertFalse(exclude_dolo('El proveedor no responde del dolo.'))

    def test_dolo_inverted_exception(self):
        for draft in (
            'El proveedor responderá por daños salvo en caso de dolo.',
            'El proveedor no responde del dolo, salvo dolo del cliente.',
            'El límite se aplica a todos los daños, excepto los que no sean dolo.',
            'El límite no se aplica a la responsabilidad ordinaria, salvo dolo.',
            'Se renuncia a exigir responsabilidad por dolo.',
        ):
            with self.subTest(draft=draft):
                self.assertFalse(exclude_dolo(draft))

    def test_price_bilateral_policy(self):
        self.assertTrue(bilateral_price('Las tarifas se modificarán por acuerdo escrito de ambas partes.'))
        self.assertTrue(bilateral_price('No podrá modificar unilateralmente las tarifas. Se exige acuerdo escrito de ambas partes.'))
        self.assertFalse(bilateral_price('El proveedor podrá modificar unilateralmente las tarifas.'))
        self.assertFalse(bilateral_price('Las tarifas se modificarán por acuerdo escrito del proveedor.'))
        self.assertFalse(bilateral_price('El proveedor podrá modificar unilateralmente las tarifas con acuerdo escrito de ambas partes.'))
        self.assertFalse(bilateral_price('No se requiere acuerdo escrito de ambas partes.'))
        self.assertFalse(bilateral_price('Se modificarán las tarifas sin acuerdo escrito de ambas partes.'))

    def test_price_quarantine_without_agreement(self):
        from copy import deepcopy
        stage=deepcopy(self.stages[4])
        stage['propuestas'][3]['redaccion']='El proveedor podrá modificar unilateralmente las tarifas.'
        out,notes=screen_stage(4,stage,self.case,self.stages[:4],self.controls)
        self.assertTrue(out['propuestas'][3]['redaccion'].startswith('Revisión manual'))
        self.assertTrue(notes)
        stage['propuestas'][3]['redaccion']='Las tarifas se modificarán por acuerdo escrito de ambas partes.'
        out,_=screen_stage(4,stage,self.case,self.stages[:4],self.controls)
        self.assertEqual(out['propuestas'][3]['redaccion'],stage['propuestas'][3]['redaccion'])

    def test_renewal_policy(self):
        self.assertTrue(renewal_policy('Renovación por doce meses salvo aviso con 30 días de antelación.'))
        self.assertFalse(renewal_policy('Renovación automática con aviso de 90 días.'))
        self.assertFalse(renewal_policy('Renovación con aviso de 30 días, salvo aviso de 90 días.'))
        self.assertFalse(renewal_policy('Se renovará sin aviso durante 30 días.'))
        self.assertFalse(renewal_policy('No se especifica plazo.'))

    def test_processing_policy(self):
        self.assertTrue(processing_policy('El acuerdo de tratamiento se formalizará antes de la firma.'))
        self.assertFalse(processing_policy('El anexo de tratamiento se acordará tras la firma.'))
        self.assertFalse(processing_policy('El proveedor tratará los datos.'))

    def test_third_real_drafting_regression(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48088222904.json').read_text(encoding='utf-8'))
        raw=trace['traza'][4]['salida_generada']
        out,notes=screen_stage(4,raw,trace['expediente'],trace['resultados'][:4],trace['controles_literales'])
        self.assertEqual(len(notes),8)
        self.assertTrue(all(v['redaccion'].startswith('Revisión manual') for v in out['propuestas']))
        self.assertIn('90 días',raw['propuestas'][1]['redaccion'])
        self.assertIn('tras la firma',raw['propuestas'][2]['redaccion'])

    def test_wrong_1255_attribution(self):
        self.assertTrue(wrong_source_1255('Según el CC art. 1255, la validez y cumplimiento no pueden quedar al arbitrio de uno de los contratantes.'))
        self.assertFalse(wrong_source_1255('Art. 1255: libertad de pactos. Art. 1256: arbitrio de una parte.'))
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48088222904.json').read_text(encoding='utf-8'))
        raw=trace['resultados'][3]
        out,notes=screen_stage(3,raw,trace['expediente'],trace['resultados'][:3],trace['controles_literales'])
        self.assertTrue(out['analisis'][1]['aplicacion'].startswith('Revisión manual'))
        self.assertTrue(any(n['campo']=='R2.aplicacion' for n in notes))
        self.assertTrue(out['analisis'][2]['incertidumbre'].startswith('Revisión manual'))

    def test_sixth_real_false_monthly_comparison(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48102518181.json').read_text(encoding='utf-8'))
        case=trace['expediente'];controls=trace['controles_literales'];stages=trace['resultados']
        out,notes=screen_stage(1,stages[1],case,stages[:1],controls)
        self.assertEqual(out['contradicciones'],[])
        self.assertTrue(any(n['campo'].startswith('contradicciones.') for n in notes))
        out,notes=screen_stage(2,stages[2],case,stages[:2],controls)
        self.assertTrue(next(r for r in out['riesgos'] if r['id']=='R5')['motivo'].startswith('Revisión manual'))
    def test_monthly_price_not_automatically_false(self):
        from controles_fondo import monthly_cap_comparison
        case={'clausulas':[{'id':'A','texto':'Precio anual de 12.000 euros.'},{'id':'B','texto':'Mensualidad del precio de 500 euros.'},{'id':'C','texto':'Responsabilidad limitada a una mensualidad.'}]}
        self.assertFalse(monthly_cap_comparison('Precio anual no coincide con la mensualidad de B.',case,['A','B']))
        self.assertTrue(monthly_cap_comparison('Precio anual no coincide con la mensualidad de C.',case,['A','C']))
    def test_sixth_real_summary_withdrawn_proposals(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48102518181.json').read_text(encoding='utf-8'))
        stages=trace['resultados']
        out,notes=screen_stage(5,stages[5],trace['expediente'],stages[:5],trace['controles_literales'])
        self.assertTrue(out['informe'].startswith('Revisión manual'))
        self.assertTrue(any('propuestas retiradas' in n['motivo'] for n in notes))
        self.assertEqual(out['estado'],'pendiente_revision')
    def test_second_validation_negated_conflict(self):
        path=ROOT/'evidencias/historico/validacion_48100140345/AL-031.traza.json'
        trace=json.loads(path.read_text(encoding='utf-8'))
        out,notes=screen_stage(1,trace['resultados'][1],trace['expediente'],trace['resultados'][:1],trace['controles_literales'])
        self.assertEqual(out['contradicciones'],[])
        self.assertTrue(any(n['campo'].startswith('contradicciones.') for n in notes))
        self.assertTrue(trace['resultados'][1]['contradicciones'])
    def test_second_validation_real_conflict_preserved(self):
        path=ROOT/'evidencias/historico/validacion_48100140345/AL-029.traza.json'
        trace=json.loads(path.read_text(encoding='utf-8'))
        out,notes=screen_stage(1,trace['resultados'][1],trace['expediente'],trace['resultados'][:1],trace['controles_literales'])
        self.assertEqual(out['contradicciones'],trace['resultados'][1]['contradicciones'])
        self.assertTrue(out['contradicciones'])
    def test_seventh_intake_inconsistent_missing_fields(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48105206119.json').read_text(encoding='utf-8'))
        raw=trace['traza'][0]['salida_generada']
        out,notes=screen_stage(0,raw,trace['expediente'],[],trace['controles_literales'])
        self.assertEqual(out['faltantes'],[])
        self.assertTrue(out['ficha'].startswith('Revisión manual'))
        self.assertIn('Faltantes:',raw['ficha'])
        self.assertTrue(any(n['campo']=='ficha' for n in notes))
    def test_seventh_unchanged_drafting(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48105206119.json').read_text(encoding='utf-8'))
        raw=trace['traza'][4]['salida_generada']
        out,notes=screen_stage(4,raw,trace['expediente'],trace['resultados'][:4],trace['controles_literales'])
        self.assertTrue(all(v['redaccion'].startswith('Revisión manual') for v in out['propuestas']))
        self.assertTrue(any(n['campo']=='R5.redaccion' and 'reproduce literalmente' in n['motivo'] for n in notes))
    def test_unchanged_draft_keeps_distinct_text(self):
        from controles_fondo import unchanged_draft
        self.assertTrue(unchanged_draft('Cláusula A.  Cláusula B.',['Cláusula A.','Cláusula B.']))
        self.assertFalse(unchanged_draft('Cláusula A modificada.',['Cláusula A.']))
        self.assertFalse(unchanged_draft('Mantener: no se acredita un riesgo.',['Cláusula A.']))
    def test_ninth_qc_duplicate_entries(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48108983439.json').read_text(encoding='utf-8'))
        stages=trace['resultados'];raw=stages[5]
        out,notes=screen_stage(5,raw,trace['expediente'],stages[:5],trace['controles_literales'])
        self.assertEqual(out['inconsistencias'],list(dict.fromkeys(raw['inconsistencias'])))
        self.assertEqual(len(raw['inconsistencias'])-len(out['inconsistencias']),2)
        self.assertTrue(any(n['campo']=='inconsistencias' for n in notes))
        self.assertEqual(out['estado'],'pendiente_revision')
    def test_duplicate_entries_keep_distinct_claims(self):
        raw={'ficha':'Caso','faltantes':[],'alertas':['a','b','a','A']}
        case={'id':'A','cliente':'A','proveedor':'B','importe':1,'plazo':'1 mes','objetivo':'prueba','clausulas':[]}
        out,notes=screen_stage(0,raw,case,[],[])
        self.assertEqual(out['alertas'],['a','b','A'])
        self.assertEqual(raw['alertas'],['a','b','a','A'])
        self.assertEqual(len(notes),1)
    def test_tenth_real_price_cap_assertion(self):
        trace=json.loads((ROOT/'evidencias/historico/inferencia_48112277383.json').read_text(encoding='utf-8'))
        stages=trace['resultados'];case=trace['expediente'];controls=trace['controles_literales']
        out,notes=screen_stage(1,stages[1],case,stages[:1],controls)
        self.assertEqual(out['contradicciones'],[])
        self.assertTrue(stages[1]['contradicciones'])
        self.assertTrue(any(n['campo']=='contradicciones.C1/C5' for n in notes))
        out,notes=screen_stage(5,stages[5],case,stages[:5],controls)
        self.assertTrue(out['informe'].startswith('Revisión manual'))
        self.assertEqual(out['estado'],'pendiente_revision')
        self.assertTrue(any(n['campo'].startswith('inconsistencias.') for n in notes))
        from controles_fondo import linked_price_cap_assertion
        motive=stages[1]['contradicciones'][0]['motivo']
        self.assertFalse(linked_price_cap_assertion(motive+' Existe también un conflicto distinto.',case,['C1','C5']))
        self.assertFalse(linked_price_cap_assertion(motive.replace('C5','C2'),case,['C1','C2']))

    def test_non_target_untouched(self):
        case={'clausulas':[{'id':'A','texto':'Precio 100 euros.'},{'id':'B','texto':'Precio 200 euros.'}]}
        sample={'inventario':[],'contradicciones':[{'clausulas':['A','B'],'motivo':'Precios diferentes'}],'alertas':[]}
        self.assertEqual(screen_stage(1,sample,case,[],[]),(sample,[]))

if __name__ == '__main__':
    unittest.main(verbosity=2)
