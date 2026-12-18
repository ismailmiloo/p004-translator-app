import json, subprocess, sys, unittest
from pathlib import Path
import translator

class PortableTests(unittest.TestCase):
    def test_finite_abstention(self):
        self.assertEqual(translator.translate('Mira needs coffee.')['translation'],None)
        self.assertEqual(translator.translate('Mira needs coffee.')['status'],'unsupported')
    def test_reverse_location(self):
        self.assertEqual(translator.translate('¿Dónde está el hotel?','es','en')['translation'],'Where is the hotel?')
    def test_cli_forward_reverse_and_invalid_pair(self):
        for args,expected in [(['Omar does not need a ticket.'],'Omar no necesita un billete.'),(['Omar no necesita un billete.','--source','es','--target','en'],'Omar does not need a ticket.')]:
            r=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('translator.py')),*args],capture_output=True,encoding='utf-8',timeout=10)
            self.assertEqual(r.returncode,0,r.stderr); self.assertEqual(json.loads(r.stdout)['translation'],expected)
        r=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('translator.py')),'hello','--target','fr'],capture_output=True,encoding='utf-8',timeout=10)
        self.assertNotEqual(r.returncode,0); self.assertEqual(r.stdout,'')
