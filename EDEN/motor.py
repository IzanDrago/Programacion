"""Motor de simulación, emparejamiento y exportación del árbol familiar."""

import os
import random
import textwrap
from edeninfinity import formatear_pais
from generador import Personaje


class MotorSimulacion:
    """Coordina generaciones, participantes, descendencia y su informe de texto."""

    ANIOS_POR_PAREJA = 8
    PROBABILIDAD_HIJO_ANUAL = 1 / 8

    def __init__(self):
        """Crea el estado vacío de la partida."""
        self.poblacion = []
        self.generacion = 0
        self.historial_generaciones = []  # Guarda listas de personajes por generación
        self.registro_parejas = []        # Guarda tuplas: (padre, madre, hijo)

    def inicializar_mundo(self):
        """Crea la Generación 0 con 128 personajes de género aleatorio."""
        print("=== INICIALIZANDO SIMULADOR EN EDEN INFINITY ===")
        
        # Se conserva la primera persona como jugador durante toda la simulación.
        pj_principal = Personaje()
        self.poblacion.append(pj_principal)
        
        for _ in range(127):
            self.poblacion.append(Personaje())

        self.historial_generaciones.append(list(self.poblacion))
        print(f"\n¡Población inicial fundada! ({len(self.poblacion)} integrantes)")
        self.mostrar_poblacion(self.poblacion)

    @staticmethod
    def ordenar_por_genero(personajes):
        """Ordena de forma estable por género e identificador."""
        return sorted(personajes, key=lambda personaje: (personaje.genero, personaje.id))

    @staticmethod
    def mostrar_poblacion(personajes):
        """Muestra el listado numerado de una generación."""
        for indice, personaje in enumerate(
            MotorSimulacion.ordenar_por_genero(personajes), 1
        ):
            genero = {
                'M': 'Masculino',
                'F': 'Femenino',
                'N': 'Neutro (intersexual)',
            }[personaje.genero]
            print(
                f"  [{indice:03d}] {genero} | {personaje.nombre_visible} | "
                f"País: {formatear_pais(personaje.pais)}"
            )

    def obtener_candidatos_anteriores(self):
        """Incluye con un 10% de probabilidad mayores sin descendencia."""
        # Los progenitores con hijos no vuelven a participar como candidatos anteriores.
        progenitores_con_descendencia = {
            progenitor.id
            for padre, madre, _ in self.registro_parejas
            for progenitor in (padre, madre)
        }
        # El ID elimina duplicados cuando una persona aparece en varias generaciones.
        personajes_conocidos = {
            personaje.id: personaje
            for generacion in self.historial_generaciones
            for personaje in generacion
        }
        candidatos = []

        for personaje in personajes_conocidos.values():
            if (
                personaje.generacion <= self.generacion - 2
                and personaje.id not in progenitores_con_descendencia
                and personaje.vivo
                and random.random() < 0.1
            ):
                candidatos.append(personaje)

        return candidatos

    def crear_descendiente(self, padre, madre):
        """Calcula el posible bono generacional y registra el nuevo hijo."""
        generacion_antigua = min(padre.generacion, madre.generacion)
        probabilidad_adicional = (
            0.05 if self.generacion - generacion_antigua >= 2 else 0.0
        )
        hijo = padre.reproducir(
            madre, generacion=self.generacion,
            probabilidad_adicional=probabilidad_adicional
        )
        self.registro_parejas.append((padre, madre, hijo))
        return hijo

    def simular_descendencia_pareja(self, padre, madre):
        """Simula ocho años de intentos y devuelve los hijos en orden de nacimiento."""
        hijos = []
        for anio in range(1, self.ANIOS_POR_PAREJA + 1):
            if random.random() < self.PROBABILIDAD_HIJO_ANUAL:
                hijo = self.crear_descendiente(padre, madre)
                hijo.edad = self.ANIOS_POR_PAREJA - anio
                hijo.anio_nacimiento_pareja = anio
                hijos.append(hijo)
        return hijos

    def elegir_pareja_interactiva(self, jugador, opciones_totales):
        """Muestra a todos los integrantes de la generación y gestiona la elección de pareja."""
        print(f"\n==================================================")
        print(
            f" TÚ ERES: {jugador.nombre_visible} | ID: {jugador.id} | "
            f"Género: {jugador.genero_visible} | "
            f"País: {formatear_pais(jugador.pais)}"
        )
        print(f"==================================================")
        print("Integrantes disponibles (ordenados por género):")
        
        # Se excluye al jugador, pero se muestran los demás candidatos para elegir.
        candidatos_lista = [
            p for p in self.ordenar_por_genero(opciones_totales)
            if p.id != jugador.id
        ]
        
        for idx, p in enumerate(candidatos_lista, 1):
            es_mismo_genero = " (Mismo género)" if p.genero == jugador.genero else ""
            estado_reproductivo = (
                '' if p.puede_reproducirse else ' (sin capacidad reproductiva)'
            )
            print(
                f"  [{idx}] Gen. {p.generacion} | {p.nombre_visible} | "
                f"País: {formatear_pais(p.pais)}"
                f"{es_mismo_genero}{estado_reproductivo}"
            )

        while True:
            try:
                eleccion = int(input(f"\nSelecciona el número del personaje con el que deseas estar (1-{len(candidatos_lista)}): "))
                if 1 <= eleccion <= len(candidatos_lista):
                    seleccionado = candidatos_lista[eleccion - 1]
                    
                    # Validar género
                    if not seleccionado.puede_reproducirse:
                        print(
                            f"\n❌ {seleccionado.nombre_visible} no puede "
                            "tener descendencia en esta simulación."
                        )
                    elif seleccionado.genero == jugador.genero:
                        print(
                            f"\n❌ No puedes elegir a "
                            f"{seleccionado.nombre_visible}. Se necesita una "
                            "pareja de distinto género reproductivo."
                        )
                    else:
                        print(f"\n¡Has elegido a {seleccionado.nombre_visible} como pareja!")
                        return seleccionado
                else:
                    print("Número fuera de rango. Inténtalo de nuevo.")
            except ValueError:
                print("Por favor, introduce un número entero válido.")

    def ejecutar_simulacion(self):
        """Avanza las generaciones hasta que no queden parejas posibles de distinto género."""
        # La población inicial se copia para que el historial conserve cada generación.
        jugador_actual = self.poblacion[0]
        poblacion_actual = list(self.poblacion)

        while len(poblacion_actual) > 1:
            self.generacion += 1
            print(f"\n==================================================")
            print(f"       GENERACIÓN {self.generacion - 1} -> Creando Generación {self.generacion}")
            print(f"==================================================")

            # El diccionario fusiona generaciones y evita contar dos veces a cada persona.
            participantes = {
                personaje.id: personaje
                for personaje in (
                    *poblacion_actual, *self.obtener_candidatos_anteriores()
                )
                if personaje.vivo
            }
            hombres = [
                p for p in participantes.values()
                if p.genero == 'M' and p.puede_reproducirse
            ]
            mujeres = [
                p for p in participantes.values()
                if p.genero == 'F' and p.puede_reproducirse
            ]

            if not hombres or not mujeres:
                print("\n⚠️ Ya no hay integrantes de ambos géneros para continuar la reproducción.")
                break

            # Los hijos se acumulan aparte; pasan a ser la población del siguiente ciclo.
            siguiente_generacion = []
            
            # --- TURNO DEL JUGADOR ---
            if (
                jugador_actual is not None
                and jugador_actual.id in participantes
                and jugador_actual.puede_reproducirse
                and any(
                    candidato.id != jugador_actual.id
                    and candidato.genero != jugador_actual.genero
                    and candidato.puede_reproducirse
                    for candidato in participantes.values()
                )
            ):
                pareja_jugador = self.elegir_pareja_interactiva(
                    jugador_actual, list(participantes.values())
                )
                
                # Remover a ambos de las listas de emparejamiento
                if jugador_actual.genero == 'M':
                    hombres.remove(jugador_actual)
                    mujeres.remove(pareja_jugador)
                    padre, madre = jugador_actual, pareja_jugador
                else:
                    mujeres.remove(jugador_actual)
                    hombres.remove(pareja_jugador)
                    padre, madre = pareja_jugador, jugador_actual

                hijos_jugador = self.simular_descendencia_pareja(padre, madre)
                siguiente_generacion.extend(hijos_jugador)
                if hijos_jugador:
                    jugador_actual = hijos_jugador[-1]
                    print(
                        f"✨ Durante {self.ANIOS_POR_PAREJA} años nacieron "
                        f"{len(hijos_jugador)} descendiente(s). "
                        f"Continúas como el menor: "
                        f"{jugador_actual.nombre_visible}."
                    )
                    for hijo in hijos_jugador:
                        if hijo.mutaciones or hijo.condiciones_salud:
                            condiciones = [
                                *hijo.mutaciones, *hijo.condiciones_salud
                            ]
                            print(
                                f"  {hijo.nombre_visible}: "
                                f"{', '.join(condiciones)}"
                            )
                else:
                    print(
                        f"No hubo descendencia durante los "
                        f"{self.ANIOS_POR_PAREJA} años; termina la ruta "
                        "del protagonista."
                    )
                    jugador_actual = None
            elif jugador_actual is not None and jugador_actual.id in participantes:
                print(
                    f"{jugador_actual.nombre_visible} no participa en la "
                    "reproducción y permanece en el registro."
                )
                jugador_actual = None

            # --- EMPAREJAMIENTO AUTOMÁTICO DE OTRAS PAREJAS ---
            random.shuffle(hombres)
            random.shuffle(mujeres)
            parejas_restantes = min(len(hombres), len(mujeres))

            for i in range(parejas_restantes):
                p_m = hombres[i]
                p_f = mujeres[i]
                hijos_bot = self.simular_descendencia_pareja(p_m, p_f)
                siguiente_generacion.extend(hijos_bot)
                print(f"\nPareja automática: {p_m.nombre_visible} + {p_f.nombre_visible}")
                if not hijos_bot:
                    print("  Sin descendencia en los ocho años.")
                for hijo_bot in hijos_bot:
                    print(
                        f"  Descendencia: {hijo_bot.nombre_visible} "
                        f"({hijo_bot.genero}) | "
                        f"País: {formatear_pais(hijo_bot.pais)}"
                    )
                    condiciones = [
                        *hijo_bot.mutaciones, *hijo_bot.condiciones_salud
                    ]
                    if condiciones:
                        print(f"  Mutaciones/condiciones: {', '.join(condiciones)}")

            poblacion_actual = siguiente_generacion
            self.historial_generaciones.append(
                self.ordenar_por_genero(siguiente_generacion)
            )

        self.guardar_informe_completo()

    def generar_arbol_ascii(self):
        """Construye el esquema en árbol genealógico conectando cada pareja con su descendiente."""
        lineas_arbol = []
        lineas_arbol.append("\n=========================================================================")
        lineas_arbol.append("                       ESQUEMA DEL ÁRBOL GENEALÓGICO")
        lineas_arbol.append("=========================================================================\n")

        # Cada entrada del registro representa una relación parental y un nacimiento.
        for padre, madre, hijo in self.registro_parejas:
            lineas_arbol.append(
                f"  {padre.nombre_visible} ({padre.genero_visible})  <--->  "
                f"{madre.nombre_visible} ({madre.genero_visible})"
            )
            lineas_arbol.append(f"                                 |")
            lineas_arbol.append(f"                                 v")
            lineas_arbol.append(
                f"                      [Hijo/a]: {hijo.nombre_visible} "
                f"({hijo.genero_visible})\n"
            )
            lineas_arbol.append("-------------------------------------------------------------------------")

        return lineas_arbol

    @staticmethod
    def referencia_personaje(personaje):
        """Crea una referencia compacta que permite localizar otra ficha."""
        if personaje is None:
            return 'No registrado (fundador/a)'
        documento = getattr(personaje, 'numero_documento', 'Sin documento')
        return f"{personaje.nombre_visible} (ID: {personaje.id}; documento: {documento})"

    def generar_tabla_personaje(self, personaje, hijos_por_progenitor):
        """Formatea una ficha tabular con datos personales, familiares y genéticos."""
        # Se construyen primero las relaciones para mantenerlas juntas en la misma ficha.
        descendientes = hijos_por_progenitor.get(personaje.id, [])
        parejas = list({
            pareja.id: self.referencia_personaje(pareja)
            for _, pareja in descendientes
        }.values())
        hijos = [
            f"{hijo.nombre_visible} (ID: {hijo.id}; con {self.referencia_personaje(pareja)})"
            for hijo, pareja in descendientes
        ]
        hermanos_por_id = {}
        for progenitor in (personaje.padre, personaje.madre):
            if progenitor is not None:
                hermanos_por_id.update({
                    hermano.id: hermano
                    for hermano in progenitor.hijos
                    if hermano.id != personaje.id
                    and hermano.padre is personaje.padre
                    and hermano.madre is personaje.madre
                })
        hermanos = [
            self.referencia_personaje(hermano)
            for hermano in hermanos_por_id.values()
        ]
        variantes = '; '.join(
            f"{nombre}: {valor}" for nombre, valor in personaje.variantes.items()
        ) or 'Ninguna'
        fenotipo = '; '.join(
            f"{nombre}: {', '.join(valor) if isinstance(valor, list) else valor}"
            for nombre, valor in personaje.fenotipo.items()
        )
        personalidades = (
            'Personalidad | Género simulado | Poderes cromosómicos\n'
            + '\n'.join(
                f"{personalidad['nombre']} | "
                f"{personalidad['genero_simulado']} | "
                f"{', '.join(personalidad['poderes']) or 'Ninguno'}"
                for personalidad in personaje.personalidades
            )
        ) if personaje.personalidades else ''
        # Los campos se declaran en un orden fijo para que todas las fichas sean legibles.
        filas = [
            ('ID de personaje', str(personaje.id)),
            ('Documento', f"{personaje.tipo_documento}: {personaje.numero_documento}"),
            ('Generación', str(personaje.generacion)),
            ('Nombre', personaje.nombre_visible),
            ('Apellidos', personaje.apellidos or 'No registrados'),
            ('Género', {
                'M': 'Masculino',
                'F': 'Femenino',
                'N': 'Neutro (intersexual)',
            }[personaje.genero]),
            (
                'Capacidad reproductiva',
                'Sí' if personaje.puede_reproducirse else 'No',
            ),
            (
                'Cambio de género simulado (1/1.000.000)',
                'Sí' if personaje.cambio_genero_simulado else 'No',
            ),
            ('País', formatear_pais(personaje.pais)),
            ('Edad', str(personaje.edad)),
            ('Estado', 'Vivo' if personaje.vivo else 'Fallecido'),
            ('Padre', self.referencia_personaje(personaje.padre)),
            ('Madre', self.referencia_personaje(personaje.madre)),
            ('Parejas con descendencia', '\n'.join(parejas) or 'Ninguna'),
            ('Hijos (con quién)', '\n'.join(hijos) or 'Ninguno'),
            ('Hermanos', '\n'.join(hermanos) or 'Ninguno'),
            ('Sangre', f"{personaje.sangre['grupo']} ({personaje.sangre['rh']})"),
            ('Fenotipo', fenotipo),
            (
                'Condiciones de salud simuladas (no diagnóstico)',
                ', '.join(personaje.condiciones_salud) or 'Ninguna',
            ),
            ('Síndromes', ', '.join(getattr(personaje, 'sindromes', [])) or 'Ninguno'),
            ('Rasgos biológicos', ', '.join(
                getattr(personaje, 'rasgos_biologicos', [])
            ) or 'Ninguno'),
            ('Pedigrí íntegramente español', 'Sí' if personaje.nino_de_oro else 'No'),
            (
                'Golden baby',
                'Sí' if personaje.nino_de_oro else 'No',
            ),
            ('Mutaciones', ', '.join(personaje.mutaciones) or 'Ninguna'),
            ('Variantes', variantes),
            ('Poderes activos', ', '.join(
                str(numero) for numero in sorted(personaje.poderes_activos)
            ) or 'Ninguno'),
            ('Poderes naturales', ', '.join(personaje.poderes_naturales) or 'Ninguno'),
            ('Poderes mutantes', ', '.join(
                getattr(personaje, 'poderes_mutantes', [])
            ) or 'Ninguno'),
        ]
        if personalidades:
            filas.append((
                'Personalidades alternativas (mecánica ficticia)',
                personalidades,
            ))
        if personaje.entidad_especial:
            filas.append(('Entidad especial', personaje.entidad_especial))
        if personaje.rasgos_especiales:
            filas.append((
                'Rasgos especiales', ', '.join(personaje.rasgos_especiales)
            ))
        if personaje.es_inmortal:
            filas.append(('Inmortal', 'Sí'))
        if personaje.adicciones:
            filas.append((
                'Conductas/adicciones simuladas (no diagnóstico)',
                ', '.join(personaje.adicciones),
            ))
        # Los cromosomas se añaden después de los atributos generales.
        filas.extend(
            (
                f"Cromosoma {numero:02d}",
                f"Genes: {datos['genes']} | Poder: {datos['poder']}",
            )
            for numero, datos in sorted(personaje.cromosomas.items())
        )

        ancho_campo = max(len(campo) for campo, _ in filas)
        ancho_dato = 84
        borde = f"+-{'-' * ancho_campo}-+-{'-' * ancho_dato}-+"
        lineas = [
            f"FICHA DE {personaje.nombre_visible} (ID: {personaje.id})",
            borde,
            f"| {'CAMPO':<{ancho_campo}} | {'INFORMACIÓN':<{ancho_dato}} |",
            borde,
        ]
        # El ajuste de línea mantiene la tabla dentro de un ancho fijo.
        for campo, valor in filas:
            renglones = []
            for fragmento in str(valor).splitlines() or ['']:
                renglones.extend(
                    textwrap.wrap(
                        fragmento, width=ancho_dato, break_long_words=True,
                        break_on_hyphens=False
                    ) or ['']
                )
            for indice, renglón in enumerate(renglones):
                etiqueta = campo if indice == 0 else ''
                lineas.append(
                    f"| {etiqueta:<{ancho_campo}} | {renglón:<{ancho_dato}} |"
                )
        lineas.append(borde)
        return lineas

    def guardar_informe_completo(self):
        """Escribe las fichas genéticas desglosadas por generación y el árbol genealógico final."""
        ruta_home = os.path.expanduser('~')
        ruta_escritorio = os.path.join(ruta_home, 'Desktop', 'genoma_familiar_completo.txt')

        contenido = []
        contenido.append("=========================================================================")
        contenido.append("         REGISTRO GENÉTICO DE LA FAMILIA Y DESCENDENCIA (EDEN INFINITY)")
        contenido.append("=========================================================================\n")

        # El índice evita recorrer todas las parejas por cada ficha de progenitor.
        hijos_por_progenitor = {}
        for padre, madre, hijo in self.registro_parejas:
            hijos_por_progenitor.setdefault(padre.id, []).append((hijo, madre))
            hijos_por_progenitor.setdefault(madre.id, []).append((hijo, padre))

        # Se agrupan las fichas por generación y se conserva el orden por género.
        for gen_num, integrantes in enumerate(self.historial_generaciones):
            contenido.append(f"\n=========================================================================")
            contenido.append(f"   GENERACIÓN {gen_num} ({len(integrantes)} Integrantes)")
            contenido.append(f"=========================================================================\n")

            for p in self.ordenar_por_genero(integrantes):
                contenido.extend(
                    self.generar_tabla_personaje(p, hijos_por_progenitor)
                )
                contenido.append('')

        # El esquema ASCII complementa las relaciones incluidas en cada ficha.
        contenido.extend(self.generar_arbol_ascii())

        # Solo los errores de escritura del sistema operativo se traducen en un aviso.
        try:
            os.makedirs(os.path.dirname(ruta_escritorio), exist_ok=True)
            with open(ruta_escritorio, 'w', encoding='utf-8') as f:
                f.write('\n'.join(contenido))
            
            print(f"\n📄 Archivo con todas las generaciones y el árbol genealógico guardado con éxito.")
            print(f"Ruta completa: '{ruta_escritorio}'")
        except OSError as e:
            print(f"\n Error al guardar el archivo en el Escritorio: {e}")

if __name__ == '__main__':
    motor = MotorSimulacion()
    motor.inicializar_mundo()
    motor.ejecutar_simulacion()