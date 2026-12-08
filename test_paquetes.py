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
if __name__=="__main__":
    unittest.main()
