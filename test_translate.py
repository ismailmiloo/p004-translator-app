import unittest
from pathlib import Path

class TranslationTests(unittest.TestCase):
    def test_invalid_input_and_wrong_gender_abstention(self):
        from translator import translate
        for text in ('', None, ' '*4, 'a'*4001):
            with self.assertRaises(ValueError): translate(text)
        self.assertEqual('unsupported', translate('¿Dónde está el estación?', 'es', 'en')['status'])
        with self.assertRaises(ValueError): translate('hello', 'en', 'fr')

    def test_compositional_heldout_entities_and_negation(self):
        self.assertTrue(Path(__file__).with_name('translator.py').exists(), 'grammar translator missing')
        from translator import translate
        for text, expected in [('Mira needs water.', 'Mira necesita agua.'), ('Omar does not need a ticket.', 'Omar no necesita un billete.'), ('I need help.', 'Necesito ayuda.'), ('Where is the station?', '¿Dónde está la estación?')]:
            self.assertEqual(expected, translate(text, 'en', 'es')['translation'])
        self.assertEqual('Omar does not need a ticket.', translate('Omar no necesita un billete.', 'es', 'en')['translation'])
        self.assertEqual('unsupported', translate('The quantum engine is broken.', 'en', 'es')['status'])
