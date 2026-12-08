"""Ejecuta una revisión real, sin fixtures, y conserva evidencia local."""
import json,sys
from pathlib import Path
import colmena
root=Path(__file__).parent
case=colmena.DATA['CASE']
if len(sys.argv)>1:case=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
result=colmena.run(case,lambda x:print(colmena.AGENTS[x['etapa']]['name'],x['estado'],flush=True))
p=root/'evidencias'/'traza_generativa_real.json';p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('Estado:',result['estado'],'|',result['error'] or 'Revisión humana pendiente','|',p)
raise SystemExit(result['estado']!='pendiente_revision')
