import unittest
from unittest.mock import patch

from edeninfinity import ADICCIONES_PROBABILIDADES, generar_adicciones


class GenerarAdiccionesTests(unittest.TestCase):
    def test_catalogo_cubre_sustancias_y_etiqueta_aficiones(self):
        self.assertIn('ketamina', ADICCIONES_PROBABILIDADES)
        self.assertIn('cocaína (incluye crack)', ADICCIONES_PROBABILIDADES)
        self.assertIn('café (afición, no adicción)', ADICCIONES_PROBABILIDADES)
        self.assertIn(
            'videojuegos (uso problemático simulado)',
            ADICCIONES_PROBABILIDADES,
        )
        self.assertIn(
            'masturbación compulsiva (conducta simulada)',
            ADICCIONES_PROBABILIDADES,
        )

    def test_antecedentes_de_ambos_progenitores_aumentan_odds(self):
        tiradas = [0.1, *([0.99] * (len(ADICCIONES_PROBABILIDADES) - 1))]
        with patch('edeninfinity.random.random', side_effect=tiradas):
            sin_antecedentes = generar_adicciones()

        tiradas = [0.1, *([0.99] * (len(ADICCIONES_PROBABILIDADES) - 1))]
        with patch('edeninfinity.random.random', side_effect=tiradas):
            con_antecedentes = generar_adicciones((('alcohol',), ('alcohol',)))

        self.assertNotIn('alcohol', sin_antecedentes)
        self.assertIn('alcohol', con_antecedentes)


if __name__ == '__main__':
    unittest.main()
