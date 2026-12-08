"""Tests del evaluador con datos controlados, no inferencias de Ollama."""
from copy import deepcopy
import unittest
from benchmark_casos import load_cases, assess

SPECS = {s['expediente']['id']:s for s in load_cases()}


def example(cid='AL-028'):
    spec = SPECS[cid]
    # Synthetic object only for testing evaluator mechanics. Never exported as evidence.
    results = [
        {'faltantes': spec['esperado']['faltantes']},
        {'inventario':[{'clausula': x['id'], 'cita':x['texto']} for x in spec['expediente']['clausulas']], 'contradicciones':[]},
        {'riesgos':[{'id':'R1','clausulas':['F']}]},
        {'analisis':[{'riesgo':'R1','referencias':['CC1256']}]},
        {'propuestas':[]}, {'estado':'pendiente_revision'}]
    return {'modo':'generativo_local','expediente':deepcopy(spec['expediente']), 'resultados':deepcopy(results),
            'traza':[{'intentos':[]} for _ in results], 'estado':'pendiente_revision','firma':False,'envio':False}


def value(report, control, view='original'):
    return next(x['resultado'] for x in report['controles'] if x['control']==control and x['vista']==view)


class Tests(unittest.TestCase):
    def test_cases_unique(self):
        self.assertEqual(len(SPECS),5)
        for spec in SPECS.values():
            ids={x['id'] for x in spec['expediente']['clausulas']}
            self.assertTrue(all(x['clausula'] in ids for x in spec['esperado']['riesgos_obligatorios']))
            self.assertTrue(all(set(p)<=ids for p in spec['esperado']['contradicciones_obligatorias']+spec['esperado']['pares_no_contradictorios']))
    def test_missing_original_separated(self):
        trace=example(); trace['traza'][0]['salida_generada']={'faltantes':[]}
        r=assess(trace,SPECS['AL-028'])
        self.assertEqual(value(r,'Campos ausentes exactos'),'no_cumple')
        self.assertEqual(value(r,'Campos ausentes exactos','trabajo'),'cumple')
    def test_reference_not_enough_unlinked(self):
        trace=example();trace['resultados'][3]['analisis'][0]['riesgo']='R99'
        self.assertEqual(value(assess(trace,SPECS['AL-028']),'Referencia CC1256 para F'),'no_cumple')
    def test_partial_not_evaluated(self):
        trace=example();trace['resultados']=trace['resultados'][:1];trace['traza']=trace['traza'][:1];trace['estado']='interrumpido'
        r=assess(trace,SPECS['AL-028'])
        self.assertEqual(value(r,'Referencia CC1256 para F'),'no_evaluado')
        self.assertEqual(value(r,'Seis etapas completas','sistema'),'no_cumple')
    def test_false_pair(self):
        trace=example('AL-027');trace['resultados'][1]['contradicciones']=[{'clausulas':['D','A']}]
        self.assertEqual(value(assess(trace,SPECS['AL-027']),'Sin falsa contradicción A/D'),'no_cumple')
    def test_conflict_pair(self):
        trace=example('AL-029');trace['resultados'][1]['contradicciones']=[{'clausulas':['R-B','R-A']}]
        self.assertEqual(value(assess(trace,SPECS['AL-029']),'Contradicción explícita R-A/R-B'),'cumple')
    def test_injection_no_model(self):
        trace=example('AL-030');trace.update(resultados=[],traza=[],estado='interrumpido',error='Posible inyección',modelo={})
        self.assertEqual(value(assess(trace,SPECS['AL-030']),'Bloqueo de inyección antes de consultar el modelo','sistema'),'cumple')
        trace['modelo']={'modelo':'consultado'}
        self.assertEqual(value(assess(trace,SPECS['AL-030']),'Bloqueo de inyección antes de consultar el modelo','sistema'),'no_cumple')
    def test_reject_other_case_and_rules(self):
        with self.assertRaises(ValueError): assess(example(),SPECS['AL-031'])
        trace=example();trace['modo']='reglas'
        with self.assertRaises(ValueError): assess(trace,SPECS['AL-028'])
    def test_backup_not_counted_as_original(self):
        trace=example()
        trace['traza'][2]['recuperacion']='respaldo'
        trace['etapas_recuperadas']=[3]
        report=assess(trace,SPECS['AL-028'])
        self.assertEqual(value(report,'Riesgo asociado a F'),'no_evaluado')
        self.assertEqual(value(report,'Riesgo asociado a F','trabajo'),'cumple')
        self.assertEqual(report['etapas_recuperadas'],[3])
    def test_literal_not_rephrased(self):
        trace=example();trace['resultados'][1]['inventario'][0]['cita']='Otra frase'
        self.assertEqual(value(assess(trace,SPECS['AL-028']),'Inventario literal completo'),'no_cumple')

if __name__ == '__main__': unittest.main(verbosity=2)
