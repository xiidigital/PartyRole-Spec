import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import verificar


class VerificadorPreservacionTest(unittest.TestCase):
    def test_copias_publicas_validas(self):
        verificar.verificar()

    def test_detecta_pdf_alterado_sin_tocar_el_original(self):
        manifest = json.loads(verificar.MANIFEST.read_text(encoding="utf-8"))
        record = manifest["fuentes"][0]
        original = verificar.ROOT / record["archivo"]
        with tempfile.TemporaryDirectory(prefix="e05-ceu-test-") as temp:
            candidate = Path(temp) / original.name
            shutil.copyfile(original, candidate)
            content = bytearray(candidate.read_bytes())
            content[-1] ^= 1
            candidate.write_bytes(content)
            changed = dict(record)
            changed["archivo"] = candidate.name
            with self.assertRaises(ValueError):
                verificar.comprobar_pdf(Path(temp), changed)


if __name__ == "__main__":
    unittest.main()
