"""Regresión de la auditoría sobre evidencia histórica real (no se llama al modelo)."""
import copy
import json
from pathlib import Path
import unittest
from evaluar_caso import assess

ROOT=Path(__file__).parent
TRACE=json.loads((ROOT/'evidencias/historico/inferencia_48067449045.json').read_text(encoding='utf-8'))

class AuditTests(unittest.TestCase):
    def test_baseline(self):
        r=assess(TRACE)
        self.assertEqual(r['etapas_validadas'],6)
        self.assertEqual(r['tokens_entrada_registrados'],10329)
        self.assertEqual(r['tokens_salida_registrados'],3939)
        self.assertEqual(r['segundos'],510.132)
        self.assertEqual(sum(c['observado'] for c in r['comprobaciones']),1)
    def test_partial(self):
        trace=copy.deepcopy(TRACE);trace['resultados']=trace['resultados'][:2];trace['traza']=trace['traza'][:2];trace['estado']='interrumpido'
        self.assertEqual(assess(trace)['etapas_validadas'],2)
        self.assertEqual(len(assess(trace)['comprobaciones']),3)
    def test_raw_not_working_output(self):
        trace=copy.deepcopy(TRACE)
        trace['traza'][1]['salida_generada']=copy.deepcopy(trace['resultados'][1])
        trace['traza'][1]['ajustes_deterministas']=[{'campo':'tipo'}]
        trace['resultados'][1]['inventario'][0]['tipo']='responsabilidad'
        self.assertEqual(assess(trace)['comprobaciones'],assess(TRACE)['comprobaciones'])
        self.assertEqual(assess(trace)['ajustes_deterministas'],1)
    def test_wrong_case(self):
        trace=copy.deepcopy(TRACE);trace['expediente']['id']='OTRO'
        with self.assertRaises(ValueError):assess(trace)
    def test_rules_rejected(self):
        trace=copy.deepcopy(TRACE);trace['modo']='reglas'
        with self.assertRaises(ValueError):assess(trace)

if __name__=='__main__':unittest.main(verbosity=2)
