"""Paquete ligero, sin dependencias binarias ni material técnico redundante."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import stat

ROOT = Path(__file__).parent
FILES = ("INICIAR_APOLO_MAC.command", "PREPARAR_APOLO_MAC.command", "LEEME_MAC.txt",
         "servidor.py", "colmena.py", "controles_fondo.py", "datos_proyecto.json",
         "Apolo_Law_Firm.html", "engine.js", "CASO_CLASE_AL032.json",
         "Demostracion_interactiva.html", "Instrucciones_agentes.txt")
def build(target):
    with ZipFile(target, "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
        for name in FILES:
            item = ZipInfo("APOLO_Mac/" + name)
            item.create_system = 3
            mode = 0o755 if name.endswith(".command") else 0o644
            item.external_attr = (stat.S_IFREG | mode) << 16
            item.compress_type = ZIP_DEFLATED
            z.writestr(item, (ROOT / name).read_bytes())
    with ZipFile(target) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == {"APOLO_Mac/" + n for n in FILES}
        assert z.getinfo("APOLO_Mac/INICIAR_APOLO_MAC.command").external_attr >> 16 & 0o111
if __name__ == "__main__":
    build(ROOT / "APOLO_Mac.zip")
