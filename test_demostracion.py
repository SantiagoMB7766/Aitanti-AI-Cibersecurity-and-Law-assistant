"""Pruebas reproducibles de la vista histórica, sin inferencia generativa."""
import unittest
import json
import re
from generar_demostracion import render, TRACE, ROOT, e

class Tests(unittest.TestCase):
    def test_exact_regeneration(self):
        self.assertEqual(render(TRACE.read_bytes()), (ROOT/'Demostracion_AL026.html').read_text(encoding='utf-8'))
    def test_integrity(self):
        with self.assertRaises(ValueError):
            render(TRACE.read_bytes()+b' ')
    def test_escaped_text(self):
        self.assertEqual(e('<script>alert("x")</script>'), '&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;')
    def test_context_labels(self):
        html=render(TRACE.read_bytes())
        self.assertIn('Reproducción histórica · no ejecución en directo',html)
        self.assertEqual(html.count('Salida generativa original (sin ajustes)'),6)
        self.assertEqual(html.count('Revisión posterior documentada:'),6)
        self.assertIn('10.403',html)
        self.assertIn('450,6 s',html)

    def test_class_viewer_preserves_tenth_trace(self):
        source=(ROOT/'Demostracion_interactiva.html').read_text(encoding='utf-8')
        match=re.search(r'<script type="application/json" id="data">(.*?)</script>',source,re.S)
        self.assertIsNotNone(match)
        data=json.loads(match.group(1))
        original=json.loads((ROOT/'evidencias/historico/inferencia_48112277383.json').read_text(encoding='utf-8'))
        self.assertEqual(data['trace'],original)
        self.assertEqual([x['name'] for x in data['steps']],[x['agente'] for x in original['traza']])
        self.assertNotRegex(source,r'<script[^>]+src=')
        self.assertIn('REPRODUCCIÓN DE UNA INFERENCIA REAL',source)

if __name__=='__main__': unittest.main(verbosity=2)
