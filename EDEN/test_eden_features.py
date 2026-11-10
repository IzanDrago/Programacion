import unittest
from types import SimpleNamespace
from unittest.mock import patch

from edeninfinity import (
    FORMAS_MARCAS_NACIMIENTO,
    aplicar_reglas_genero_simulado,
    evaluar_mutaciones,
    generar_detalles_fenotipo,
    generar_personalidades_tid,
)
from generador import Personaje
from motor import MotorSimulacion


class FenotipoTests(unittest.TestCase):
    def test_hay_35_formas_de_marcas_de_nacimiento(self):
        self.assertEqual(len(FORMAS_MARCAS_NACIMIENTO), 35)
        self.assertEqual(len(set(FORMAS_MARCAS_NACIMIENTO)), 35)

    def test_marcas_pecas_y_lunares_pueden_aparecer_de_nuevo(self):
        with patch('edeninfinity.random.random', return_value=0.0):
            fenotipo = generar_detalles_fenotipo()
        self.assertTrue(fenotipo['marcas_nacimiento'])
        self.assertTrue(fenotipo['pecas'])
        self.assertTrue(fenotipo['lunares'])

    def test_hereda_marcas_cutaneas_de_los_progenitores(self):
        padre = {
            'marcas_nacimiento': ['ovalada en frente'],
            'pecas': ['nariz'],
            'lunares': ['mejilla izquierda'],
        }
        with patch('edeninfinity.random.random', return_value=0.0):
            fenotipo = generar_detalles_fenotipo(padre, {})
        self.assertIn('ovalada en frente', fenotipo['marcas_nacimiento'])
        self.assertIn('nariz', fenotipo['pecas'])
        self.assertIn('mejilla izquierda', fenotipo['lunares'])


class MutacionYGeneroTests(unittest.TestCase):
    def test_klinefelter_limita_a_cien_cromosomas_x_extra(self):
        def tirada(inferior, superior):
            if superior == 600:
                return 1
            if superior == 100:
                return 18
            return superior

        with patch('edeninfinity.random.randint', side_effect=tirada):
            mutaciones, _ = evaluar_mutaciones('M', False)
        klinefelter = next(
            mutacion for mutacion in mutaciones
            if mutacion.startswith('Síndrome de Klinefelter')
        )
        self.assertIn('100 X extra', klinefelter)

    def test_intersexualidad_es_neutra_y_el_cambio_raro_no_reproduce(self):
        genero, intersexual, cambio = aplicar_reglas_genero_simulado(
            'M', ['Intersexual (simulada)']
        )
        self.assertEqual((genero, intersexual, cambio), ('N', True, False))
        with patch('edeninfinity.random.random', return_value=0.0):
            genero, intersexual, cambio = aplicar_reglas_genero_simulado(
                'M', []
            )
        self.assertEqual((genero, intersexual, cambio), ('F', False, True))
        personaje = Personaje(genero='N')
        self.assertFalse(personaje.puede_reproducirse)
        with self.assertRaises(ValueError):
            personaje.reproducir(Personaje(genero='F'))

    def test_personalidad_alterna_invierte_poder_en_tiradas_indicadas(self):
        with patch(
            'edeninfinity.random.randint', side_effect=[1, 2, 6]
        ):
            personalidades = generar_personalidades_tid({1, 3}, 'M', 1)
        poderes = personalidades[0]['poderes']
        self.assertIn('Contrapoder de Oxígeno', poderes)
        self.assertIn('Nitrógeno', poderes)
        self.assertEqual(personalidades[0]['genero_simulado'], 'F')

    def test_descendiente_conserva_el_poder_cromosomico_heredado(self):
        padre = Personaje(genero='M')
        madre = Personaje(genero='F')
        for progenitor in (padre, madre):
            progenitor.cromosomas[1] = {'genes': 'AB', 'poder': 1}

        with (
            patch('generador.evaluar_mutaciones', return_value=([], [])),
            patch('generador.determinar_tid', return_value=(None, None)),
            patch(
                'generador.aplicar_reglas_genero_simulado',
                side_effect=lambda genero, _: (genero, False, False),
            ),
        ):
            hijo = padre.reproducir(madre)

        self.assertIn(1, hijo.poderes_activos)
        self.assertEqual(hijo.cromosomas[1]['poder'], 1)


class MotorSimulacionTests(unittest.TestCase):
    def test_pareja_hace_ocho_tiradas_y_conserva_el_menor_al_final(self):
        motor = MotorSimulacion()
        nacimiento = iter([0.0, 0.9, 0.0, 0.9, 0.0, 0.9, 0.9, 0.0])
        creados = []

        def crear_hijo(*_):
            hijo = SimpleNamespace(edad=None)
            creados.append(hijo)
            return hijo

        motor.crear_descendiente = crear_hijo
        with patch('motor.random.random', side_effect=lambda: next(nacimiento)):
            hijos = motor.simular_descendencia_pareja(None, None)

        self.assertEqual(len(hijos), 4)
        self.assertIs(hijos[-1], creados[-1])
        self.assertEqual(hijos[-1].edad, 0)
        self.assertEqual(hijos[-1].anio_nacimiento_pareja, 8)

    def test_la_ficha_incluye_hermanos_y_condiciones(self):
        padre = Personaje(genero='M')
        madre = Personaje(genero='F')
        primero = padre.reproducir(madre)
        segundo = padre.reproducir(madre)
        primero.personalidades = [{
            'nombre': 'Personalidad alternativa 1',
            'genero_simulado': 'F',
            'poderes': ['Contrapoder de Oxígeno'],
        }]
        lineas = MotorSimulacion().generar_tabla_personaje(
            primero, {}
        )
        ficha = '\n'.join(lineas)
        self.assertIn('Hermanos', ficha)
        self.assertIn(segundo.nombre_visible, ficha)
        self.assertIn('Condiciones de salud simuladas', ficha)
        self.assertIn('Personalidad alternativa 1', ficha)
        self.assertIn('Contrapoder de Oxígeno', ficha)

    def test_intersexual_aparece_en_la_ficha_como_genero_neutro(self):
        personaje = Personaje(genero='N')
        ficha = '\n'.join(
            MotorSimulacion().generar_tabla_personaje(personaje, {})
        )
        self.assertIn('Neutro (intersexual)', ficha)
        self.assertIn('Capacidad reproductiva', ficha)
        self.assertIn('No', ficha)

    def test_golden_baby_solo_desde_la_cuarta_generacion_completa(self):
        def construir_arbol(nivel, genero):
            if nivel == 0:
                return Personaje(genero=genero, pais='ES')
            padre = construir_arbol(nivel - 1, 'M')
            madre = construir_arbol(nivel - 1, 'F')
            hijo = padre.reproducir(madre)
            hijo.genero = genero
            return hijo

        with (
            patch('generador.evaluar_mutaciones', return_value=([], [])),
            patch('generador.determinar_tid', return_value=(None, None)),
            patch(
                'generador.aplicar_reglas_genero_simulado',
                side_effect=lambda genero, _: (genero, False, False),
            ),
        ):
            tercera_generacion = construir_arbol(2, 'M')
            cuarta_generacion = construir_arbol(3, 'M')

        self.assertFalse(tercera_generacion.nino_de_oro)
        self.assertTrue(cuarta_generacion.nino_de_oro)
        self.assertIn('Golden baby', cuarta_generacion.poderes_mutantes)


if __name__ == '__main__':
    unittest.main()
