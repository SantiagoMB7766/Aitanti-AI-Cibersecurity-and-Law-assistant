"""Comprueba la única demostración distribuida y la traza original."""
import hashlib
import unittest
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
TRACE = ROOT/'evidencias/historico/inferencia_48112277383.json'
NAMES = ["Recepción", "Análisis contractual", "Análisis de riesgos",
         "Consulta jurídica", "Redacción contractual", "Control de calidad"]

class Tests(unittest.TestCase):
    def setUp(self):
        self.source=(ROOT/'Demostracion_interactiva.html').read_text(encoding='utf-8')
        match=re.search(r'<script type="application/json" id="data">(.*?)</script>',self.source,re.S)
        self.assertIsNotNone(match)
        self.data=json.loads(match.group(1))
        self.original=json.loads(TRACE.read_bytes())

    def test_trace_integrity(self):
        self.assertEqual(self.data['trace'],self.original)
        self.assertEqual([x['name'] for x in self.data['steps']],[x['agente'] for x in self.original['traza']])
        self.assertEqual(self.original['modo'],'generativo_local')
        self.assertEqual(len(self.original['resultados']),6)
        self.assertFalse(self.original['firma'])
        self.assertFalse(self.original['envio'])

    def test_offline_and_historical_label(self):
        self.assertNotRegex(self.source,r'<script[^>]+src=')
        self.assertIn('REPRODUCCIÓN DE UNA INFERENCIA REAL',self.source)
        self.assertIn('680,041 segundos',self.source)
        self.assertIn('Propuestas retiradas',self.source)

    def test_spanish_identity(self):
        self.assertIn('#4051FF',self.source)
        self.assertIn('#0B0C2A',self.source)
        for name in NAMES:
            self.assertIn(name,self.source)

    def test_manifest_digest(self):
        entries=dict(line.split('  ',1)[::-1] for line in (ROOT/'MANIFIESTO_SHA256.txt').read_text().splitlines())
        self.assertEqual(hashlib.sha256(TRACE.read_bytes()).hexdigest(),entries[TRACE.relative_to(ROOT).as_posix()])

if __name__=='__main__': unittest.main(verbosity=2)
