"""Construye el lanzador desde el código del repositorio, sin descargar dependencias Go."""
from pathlib import Path
import argparse, os, shutil, subprocess, tempfile
ROOT=Path(__file__).resolve().parents[1]
APP=("Apolo_Law_Firm.html","engine.js","servidor.py","colmena.py","controles_fondo.py",
     "datos_proyecto.json","CASO_CLASE_AL032.json","Demostracion_interactiva.html",
     "Instrucciones_agentes.txt")
def build(target, system, arch):
    target=Path(target).resolve()
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="apolo-build-") as tmp:
        work=Path(tmp); (work/"app").mkdir()
        shutil.copyfile(ROOT/"launcher/main.go",work/"main.go")
        for name in APP:
            shutil.copyfile(ROOT/name,work/"app"/name)
        env={**os.environ,"GOOS":system,"GOARCH":arch,"CGO_ENABLED":"0","GO111MODULE":"off","GOTOOLCHAIN":"local"}
        subprocess.run(["go","build","-trimpath","-ldflags=-s -w","-o",str(target),"main.go"],cwd=work,env=env,check=True)
    return target
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--os",choices=["windows","linux","darwin"],default="windows")
    p.add_argument("--arch",choices=["amd64","arm64"],default="amd64")
    p.add_argument("--output",default="dist/APOLO_Windows.exe")
    a=p.parse_args()
    print(build(a.output,a.os,a.arch))
