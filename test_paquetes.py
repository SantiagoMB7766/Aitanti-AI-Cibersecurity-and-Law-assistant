"""Comprueba integridad, coincidencia de fuentes y ejecutable distribuido."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import unittest
from launcher.compilar import APP

ROOT=Path(__file__).parent
class Packages(unittest.TestCase):
    def test_windows(self):
        with ZipFile(ROOT/"descargables/APOLO_Windows.zip") as z:
            self.assertIsNone(z.testzip())
            exe=z.read("APOLO_Windows.exe")
            self.assertEqual(exe[:2],b"MZ")
            off=int.from_bytes(exe[60:64],"little")
            self.assertEqual(exe[off:off+4],b"PE\0\0")
            self.assertEqual(int.from_bytes(exe[off+4:off+6],"little"),0x8664)
            self.assertEqual(sha256(exe).hexdigest(),z.read("SHA256_Windows.txt").decode().split()[0])
            self.assertEqual(z.read("fuente/main.go"),(ROOT/"launcher/main.go").read_bytes())
            for name in APP:
                self.assertEqual(z.read("fuente/app/"+name),(ROOT/name).read_bytes(),name)
    def test_mac(self):
        with ZipFile(ROOT/"descargables/APOLO_Mac.zip") as z:
            self.assertIsNone(z.testzip())
            for name in APP+("INICIAR_APOLO_MAC.command","PREPARAR_APOLO_MAC.command","LEEME_MAC.txt"):
                info=z.getinfo("APOLO_Mac/"+name)
                self.assertEqual(z.read(info),(ROOT/name).read_bytes(),name)
                if name.endswith(".command"):
                    self.assertTrue(info.external_attr>>16 & 0o111)
    def test_academic_delivery(self):
        files = ("Presentacion_Apolo_Law_Firm.pptx", "Presentacion_Apolo_Law_Firm.pdf",
                 "Memoria_Apolo_Law_Firm.docx", "Memoria_Apolo_Law_Firm.pdf",
                 "Demo_APOLO.mp4", "Demostracion_interactiva.html", "Instrucciones_agentes.txt",
                 "esquemas_agentes.json", "docs/GUIA_CLASE.md", "docs/Guia_del_equipo.pdf",
                 "docs/COTEJO_NHAD.md", "docs/VALIDACION.md", "docs/ESTADO_ENTREGA.md",
                 "README.md", "evidencias/historico/inferencia_48112277383.json",
                 "EMPEZAR_AQUI.txt", "LEEME_MAC.txt", "docs/COMANDOS_WINDOWS.txt",
                 "CASO_CLASE_AL032.json", "Caso_AL-026.json", "docs/RESOLUCION_REFERENCIA_AL026.md",
                 "descargables/APOLO_Mac.zip", "descargables/APOLO_Windows.zip")
        with ZipFile(ROOT/"descargables/Entrega_Academica_APOLO.zip") as z:
            self.assertIsNone(z.testzip())
            captures = [n for n in z.namelist() if n.startswith("capturas/") and n.endswith(".png")]
            self.assertEqual(len(captures),10)
            self.assertEqual(set(z.namelist()),set(files)|set(captures))
            for name in files:
                self.assertEqual(z.read(name),(ROOT/name).read_bytes(),name)
if __name__=="__main__":
    unittest.main()
