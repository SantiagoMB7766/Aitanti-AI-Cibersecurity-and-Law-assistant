"""Regresiones deterministas de fondo; NO son nuevas inferencias."""
import json
from pathlib import Path
import unittest
from controles_fondo import missing_fields, screen_stage, exclude_dolo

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

    def test_non_target_untouched(self):
        case={'clausulas':[{'id':'A','texto':'Precio 100 euros.'},{'id':'B','texto':'Precio 200 euros.'}]}
        sample={'inventario':[],'contradicciones':[{'clausulas':['A','B'],'motivo':'Precios diferentes'}],'alertas':[]}
        self.assertEqual(screen_stage(1,sample,case,[],[]),(sample,[]))

if __name__ == '__main__':
    unittest.main(verbosity=2)
