"""Monta un vídeo de 60 s de la vista histórica, no una captura de inferencia en vivo.
Requiere Playwright y ffmpeg. Registra el navegador y las capturas utilizadas.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).parent


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--html', type=Path, default=ROOT/'Demostracion_AL026.html')
    p.add_argument('--video', type=Path, default=ROOT/'Demo_Generativa_AL026.mp4')
    p.add_argument('--evidencias', type=Path, default=ROOT/'evidencias'/'demo')
    args=p.parse_args(); args.evidencias.mkdir(parents=True,exist_ok=True)
    durations=[10,7,8,9,9,9,8]
    ids=['inicio']+[f'etapa-{i}' for i in range(1,7)]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('APOLO_CHROMIUM') or None,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
        errors=[]; requests=[]; page.on('pageerror',lambda err:errors.append(str(err)));page.on('request',lambda r:requests.append(r.url))
        page.set_content(args.html.read_text(encoding='utf-8'),wait_until='load')
        for i,id in enumerate(ids):
            page.locator(f'nav a[href="#{id}"]').click()
            expect(page.locator('#'+id)).to_be_visible()
            expect(page.locator('header')).to_contain_text('Reproducción histórica')
            assert page.locator('main section:visible').count()==1
            page.screenshot(path=str(args.evidencias/f'{i:02d}_{id}.png'),animations='disabled')
        assert not errors,errors
        assert not requests,requests
        # All six raw outputs and inputs are available without an inference or network call.
        for id in ids[1:]:
            page.locator(f'nav a[href="#{id}"]').click()
            page.locator(f'#{id} details').nth(1).locator('summary').click()
            expect(page.locator(f'#{id} details').nth(1).locator('pre')).to_be_visible()
        report={'tipo':'Reproducción navegable de una inferencia registrada; no ejecución nueva', 'navegador':browser.version,'vistas':ids,'duraciones_segundos':durations,'errores_js':errors,'solicitudes_red':requests,'pruebas':'7 vistas, 6 salidas originales accesibles, 0 errores JS, 0 solicitudes de red'}
        browser.close()
    with tempfile.TemporaryDirectory() as tmp:
        segments=[]
        for i,(id,duration) in enumerate(zip(ids,durations)):
            segment=Path(tmp)/f'{i:02d}.mp4'; segments.append(segment)
            subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-i',str(args.evidencias/f'{i:02d}_{id}.png'),'-t',str(duration),'-r','25','-vf','scale=1440:1000,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','25','-threads','2',str(segment)],check=True)
        concat=Path(tmp)/'concat.txt';concat.write_text(''.join(f"file '{p}'\n" for p in segments))
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(args.video)],check=True)
    metadata=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(args.video)]))
    report['duracion_video']=float(metadata['format']['duration']);report['resolucion']=[metadata['streams'][0]['width'],metadata['streams'][0]['height']]
    assert abs(report['duracion_video']-60)<0.2
    (args.evidencias/'pruebas_demo.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
