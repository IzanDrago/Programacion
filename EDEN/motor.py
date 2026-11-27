"""Motor de simulación, emparejamiento y exportación del árbol familiar."""

# El libro generado se guarda en ~/Desktop con un nombre XLSX único.

import json
import random
from collections import deque
from datetime import date, timedelta
from openpyxl import Workbook
from exportador_excel import (
    MAX_FILAS_EXCEL,
    agregar_hoja_tabla,
    guardar_libro_unico,
)
from edeninfinity import (
    PAISES_POR_REGION,
    NOMBRES_PAREJAS_DAI_DAI,
    PODER_DAI_DAI_DAISUKI,
    formatear_pais,
    obtener_region,
)
from generador import Personaje


class MotorSimulacion:
    """Coordina generaciones, participantes, descendencia y su libro de datos."""

    POBLACION_INICIAL = 1024
    PROBABILIDAD_MISMO_PAIS_PROTAGONISTA = 0.33
    PROBABILIDAD_MISMA_REGION_PROTAGONISTA = 0.33
    PROBABILIDAD_MARRUECOS_EXTRA = 0.03
    ANIOS_POR_PAREJA = 8
    PROBABILIDAD_HIJO_ANUAL = 0.50
    DESCENSO_FERTILIDAD_POR_GENERACION = 0.011
    PROBABILIDAD_HIJO_ANUAL_MINIMA = 0.03
    DIAS_GESTACION = 280
    EDAD_INICIO_GENERACIONAL = 18
    EDAD_MINIMA_HIJOS = 16
    EDAD_MAXIMA_PAREJA = 80
    NOMBRES_PAREJAS_DAI_DAI_NORMALIZADOS = frozenset(
        nombre.casefold() for nombre in NOMBRES_PAREJAS_DAI_DAI
    )

    def __init__(self):
        """Crea el estado vacío de la partida."""
        self.poblacion = []
        self.generacion = 0
        self.historial_generaciones = []  # Guarda listas de personajes por generación
        self.registro_parejas = []        # Guarda tuplas: (padre, madre, hijo)
        self.registro_infidelidades = []
        self.anio_inicio = None
        self.fecha_actual = None
        self.fecha_inicio_generacion = None

    @staticmethod
    def _pedir_anio(anio=None):
        """Pide el año inicial y deja margen para simular una vida completa."""
        if anio is not None:
            try:
                anio = int(anio)
            except (TypeError, ValueError) as error:
                raise ValueError("El año inicial debe ser un número entero.") from error
            if not 1 <= anio <= date.max.year - 121:
                raise ValueError("El año debe estar entre 1 y 9878.")
            return anio

        while True:
            respuesta = input("¿En qué año empieza la simulación? ")
            try:
                anio = int(respuesta)
            except ValueError:
                print("Introduce un año válido.")
                continue
            if 1 <= anio <= date.max.year - 121:
                return anio
            print("El año debe estar entre 1 y 9878.")

    @staticmethod
    def _sumar_anios(fecha, anios):
        """Suma años conservando la fecha y ajustando el 29 de febrero."""
        try:
            return fecha.replace(year=fecha.year + anios)
        except ValueError:
            return fecha.replace(year=fecha.year + anios, day=28)

    @staticmethod
    def _edad_en(fecha_nacimiento, fecha):
        """Calcula la edad cumplida en una fecha concreta."""
        if fecha < fecha_nacimiento:
            return -1
        edad = fecha.year - fecha_nacimiento.year
        if fecha < MotorSimulacion._sumar_anios(fecha_nacimiento, edad):
            edad -= 1
        return edad

    @staticmethod
    def _probabilidad_muerte(edad):
        """Devuelve el riesgo anual según la edad cumplida."""
        if edad < 60:
            return 0.01
        if edad < 80:
            return 0.15
        if edad < 120:
            return 0.15 + (edad - 80) * (0.99 - 0.15) / 40
        return 0.99

    def _actualizar_supervivencia(self, personaje, fecha):
        """Actualiza edad y muerte, aplicando una tirada por cada año de vida."""
        nacimiento = personaje.fecha_nacimiento
        if nacimiento is None or fecha < nacimiento or not personaje.vivo:
            return personaje.vivo

        if personaje._muerte_programada is not None:
            if personaje._muerte_programada <= fecha:
                personaje.fecha_muerte = personaje._muerte_programada
                personaje.vivo = False
                personaje.edad = self._edad_en(nacimiento, personaje.fecha_muerte)
                return False

        personaje.edad = self._edad_en(nacimiento, fecha)
        if personaje.es_inmortal:
            return True

        while personaje._ultimo_anio_mortalidad < personaje.edad:
            edad_intervalo = personaje._ultimo_anio_mortalidad + 1
            inicio_intervalo = self._sumar_anios(nacimiento, edad_intervalo)
            if inicio_intervalo > fecha:
                break

            if random.random() < self._probabilidad_muerte(edad_intervalo):
                fin_intervalo = self._sumar_anios(
                    nacimiento, edad_intervalo + 1
                )
                dias_intervalo = (fin_intervalo - inicio_intervalo).days
                personaje._ultimo_anio_mortalidad = edad_intervalo
                personaje._muerte_programada = inicio_intervalo + timedelta(
                    days=random.randrange(dias_intervalo)
                )
                if personaje._muerte_programada <= fecha:
                    personaje.fecha_muerte = personaje._muerte_programada
                    personaje.vivo = False
                    personaje.edad = self._edad_en(
                        nacimiento, personaje.fecha_muerte
                    )
                break

            personaje._ultimo_anio_mortalidad = edad_intervalo

        return personaje.vivo

    def _actualizar_todos_hasta(self, fecha):
        """Actualiza a todas las personas conocidas hasta la fecha indicada."""
        conocidos = {
            personaje.id: personaje
            for generacion in self.historial_generaciones
            for personaje in generacion
        }
        conocidos.update((personaje.id, personaje) for personaje in self.poblacion)
        for padre, madre, hijo in self.registro_parejas:
            conocidos.update(
                (personaje.id, personaje) for personaje in (padre, madre, hijo)
            )
        for personaje in conocidos.values():
            self._actualizar_supervivencia(personaje, fecha)
        self.fecha_actual = fecha

    @staticmethod
    def _fecha_aleatoria_en_anio(anio):
        inicio = date(anio, 1, 1)
        dias = (date(anio + 1, 1, 1) - inicio).days
        return inicio + timedelta(days=random.randrange(dias))

    def _puede_formar_pareja(self, personaje):
        """Limita las parejas a adultos vivos y menores de 80 años."""
        if self.fecha_actual is None or not personaje.puede_reproducirse:
            return False
        if not self._actualizar_supervivencia(personaje, self.fecha_actual):
            return False
        return (
            personaje.edad >= self.EDAD_INICIO_GENERACIONAL
            and personaje.edad < self.EDAD_MAXIMA_PAREJA
        )

    def _puede_tener_hijos(self, personaje, fecha):
        """Comprueba la supervivencia y la edad mínima en la concepción."""
        if not self._actualizar_supervivencia(personaje, fecha):
            return False
        return (
            personaje.puede_reproducirse
            and personaje.edad >= self.EDAD_MINIMA_HIJOS
            and personaje.edad < self.EDAD_MAXIMA_PAREJA
        )

    def inicializar_mundo(self, anio=None):
        """Crea la Generación 0 con 2048 personajes de género aleatorio."""
        self.anio_inicio = self._pedir_anio(anio)
        print("=== INICIALIZANDO SIMULADOR EN EDEN INFINITY ===")
        
        # La primera persona empieza como protagonista; si no es apta se reemplaza.
        pj_principal = Personaje()
        self.poblacion.append(pj_principal)
        
        for _ in range(self.POBLACION_INICIAL - 1):
            pais = self._pais_para_fundador(
                pj_principal.pais, random.random()
            )
            self.poblacion.append(Personaje(pais=pais))

        for personaje in self.poblacion:
            personaje.fecha_nacimiento = self._fecha_aleatoria_en_anio(
                self.anio_inicio
            )

        self.historial_generaciones.append(list(self.poblacion))
        self._actualizar_todos_hasta(date(self.anio_inicio, 12, 31))
        print(f"\n¡Población inicial fundada! ({len(self.poblacion)} integrantes)")
        self.mostrar_poblacion(self.poblacion)

    @classmethod
    def _pais_para_fundador(cls, pais_protagonista, tirada):
        """Asigna cuotas de país, región y Marruecos al resto de fundadores."""
        limite_mismo_pais = cls.PROBABILIDAD_MISMO_PAIS_PROTAGONISTA
        limite_misma_region = (
            limite_mismo_pais + cls.PROBABILIDAD_MISMA_REGION_PROTAGONISTA
        )
        if tirada < limite_mismo_pais:
            return pais_protagonista
        if tirada < limite_misma_region:
            paises_region = PAISES_POR_REGION[obtener_region(pais_protagonista)]
            opciones_region = sorted(paises_region - {pais_protagonista})
            return random.choice(opciones_region) if opciones_region else None
        if (
            pais_protagonista in {'FR', 'ES'}
            and tirada < limite_misma_region + cls.PROBABILIDAD_MARRUECOS_EXTRA
        ):
            return 'MA'
        return None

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
                and self._puede_formar_pareja(personaje)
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
        if padre.pareja_numero_17_id == madre.id:
            hijo.poder_dai_dai_daisuki = True
            hijo.poderes_mutantes.append(PODER_DAI_DAI_DAISUKI)

        progenitores_con_cupo = [
            progenitor
            for progenitor in (padre, madre)
            if len(progenitor.parejas) >= 100
            and not progenitor.rentaro_aijou_nombrado
        ]
        if progenitores_con_cupo:
            hijo.nombre = 'Rentaro Aijou'
            hijo.apellido_paterno = 'Aijou'
            hijo.apellido_materno = None
            hijo.apodo = None
            for progenitor in progenitores_con_cupo:
                progenitor.rentaro_aijou_nombrado = True
        self.registro_parejas.append((padre, madre, hijo))
        return hijo

    @staticmethod
    def _primer_nombre(personaje):
        return personaje.nombre.split(maxsplit=1)[0].casefold()

    def _registrar_pareja(self, padre, madre):
        if not self._puede_formar_pareja(padre) or not self._puede_formar_pareja(madre):
            raise ValueError("No se puede registrar una pareja fallecida o no elegible.")
        if all(pareja.id != madre.id for pareja in padre.parejas):
            padre.parejas.append(madre)
        if all(pareja.id != padre.id for pareja in madre.parejas):
            madre.parejas.append(padre)

        if padre.genero == 'M' and padre.pareja_numero_17_id is None:
            parejas_objetivo = [
                pareja for pareja in padre.parejas
                if self._primer_nombre(pareja)
                in self.NOMBRES_PAREJAS_DAI_DAI_NORMALIZADOS
            ]
            nombres_objetivo = {
                self._primer_nombre(pareja) for pareja in parejas_objetivo
            }
            if (
                len(parejas_objetivo) == len(NOMBRES_PAREJAS_DAI_DAI)
                and len(nombres_objetivo) == len(NOMBRES_PAREJAS_DAI_DAI)
                and parejas_objetivo[-1].id == madre.id
            ):
                padre.pareja_numero_17_id = madre.id

    def simular_descendencia_pareja(
        self,
        padre,
        madre,
        *,
        anios=None,
        reduccion_fertilidad=0.0,
        registrar_pareja=True,
    ):
        """Simula descendencia durante el plazo indicado y ajusta la fertilidad."""
        anios = self.ANIOS_POR_PAREJA if anios is None else anios
        if anios < 1:
            raise ValueError('La duración de una relación debe ser de al menos un año.')
        if not 0 <= reduccion_fertilidad < 1:
            raise ValueError('La reducción de fertilidad debe estar entre 0 y 1.')
        if registrar_pareja:
            self._registrar_pareja(padre, madre)

        hijos = []
        generaciones_transcurridas = max(0, self.generacion - 1)
        probabilidad_hijo_anual = max(
            self.PROBABILIDAD_HIJO_ANUAL_MINIMA,
            self.PROBABILIDAD_HIJO_ANUAL
            - generaciones_transcurridas
            * self.DESCENSO_FERTILIDAD_POR_GENERACION,
        )
        probabilidad_hijo_anual *= 1 - reduccion_fertilidad
        fecha_inicio = self.fecha_inicio_generacion or self.fecha_actual
        if fecha_inicio is None:
            raise RuntimeError("La simulación debe tener un año inicial.")

        for anio in range(1, anios + 1):
            inicio_anio = self._sumar_anios(fecha_inicio, anio - 1)
            fin_anio = self._sumar_anios(fecha_inicio, anio)
            fecha_concepcion = inicio_anio + timedelta(
                days=random.randrange((fin_anio - inicio_anio).days)
            )
            if not (
                self._puede_tener_hijos(padre, fecha_concepcion)
                and self._puede_tener_hijos(madre, fecha_concepcion)
            ):
                continue
            if random.random() < probabilidad_hijo_anual:
                hijo = self.crear_descendiente(padre, madre)
                hijo.fecha_concepcion = fecha_concepcion
                hijo.fecha_nacimiento = fecha_concepcion + timedelta(
                    days=self.DIAS_GESTACION
                )
                hijo.edad = 0
                hijo.anio_nacimiento_pareja = anio
                hijos.append(hijo)
        return hijos

    def _candidatos_para_pareja(self, personaje, hombres, mujeres):
        posibles = mujeres if personaje.genero == 'M' else hombres
        parejas_registradas = {pareja.id for pareja in personaje.parejas}
        return [
            candidato for candidato in posibles
            if candidato.id != personaje.id
            and candidato.id not in parejas_registradas
            and self._puede_formar_pareja(candidato)
        ]

    def _simular_infidelidad(
        self,
        padre,
        madre,
        mujeres,
        siguiente_generacion,
        *,
        pareja_controlada=False,
        anios=None,
        reduccion_fertilidad=0.02,
    ):
        if (
            not self._puede_formar_pareja(padre)
            or not self._puede_formar_pareja(madre)
        ):
            return []

        anios = self.ANIOS_POR_PAREJA if anios is None else anios
        ocurre = (
            random.randint(1, 666) == 1
            if pareja_controlada
            else random.random() < 0.03
        )
        if not ocurre:
            return []

        parejas_registradas = {pareja.id for pareja in padre.parejas}
        candidatas = [
            candidata for candidata in mujeres
            if candidata.id != madre.id
            and candidata.id not in parejas_registradas
            and self._puede_formar_pareja(candidata)
        ]
        if not candidatas:
            return []

        pareja_infiel = random.choice(candidatas)
        mujeres.remove(pareja_infiel)
        self.registro_infidelidades.append((padre, pareja_infiel))
        hijos = self.simular_descendencia_pareja(
            padre,
            pareja_infiel,
            anios=anios,
            reduccion_fertilidad=reduccion_fertilidad,
            registrar_pareja=False,
        )
        siguiente_generacion.extend(hijos)
        print(
            f"  Infidelidad: {padre.nombre_visible} + "
            f"{pareja_infiel.nombre_visible} ({len(hijos)} hijo(s))."
        )
        return hijos

    def _procesar_parejas_adicionales(
        self,
        parejas_iniciales,
        hombres,
        mujeres,
        siguiente_generacion,
        jugador_controlado,
    ):
        pendientes = deque(parejas_iniciales)
        procesados = set()
        while pendientes:
            personaje = pendientes.popleft()
            if (
                personaje.id in procesados
                or not self._puede_formar_pareja(personaje)
            ):
                continue
            procesados.add(personaje.id)
            tiene_poder = personaje.poder_dai_dai_daisuki

            while (
                len(personaje.parejas) < 100
                and self._puede_formar_pareja(personaje)
            ):
                candidatas = self._candidatos_para_pareja(
                    personaje, hombres, mujeres
                )
                if not candidatas:
                    break

                if not tiene_poder:
                    probabilidad = 0.0002 ** len(personaje.parejas)
                    if random.random() >= probabilidad:
                        break

                pareja = random.choice(candidatas)
                lista_parejas = mujeres if personaje.genero == 'M' else hombres
                lista_parejas.remove(pareja)
                padre, madre = (
                    (personaje, pareja)
                    if personaje.genero == 'M'
                    else (pareja, personaje)
                )
                hijos = self.simular_descendencia_pareja(
                    padre,
                    madre,
                    anios=self.ANIOS_POR_PAREJA,
                    reduccion_fertilidad=0.02,
                )
                siguiente_generacion.extend(hijos)
                pendientes.append(pareja)
                print(
                    f"  Pareja adicional: {padre.nombre_visible} + "
                    f"{madre.nombre_visible} ({len(hijos)} hijo(s))."
                )
                self._simular_infidelidad(
                    padre,
                    madre,
                    mujeres,
                    siguiente_generacion,
                    pareja_controlada=(
                        padre is jugador_controlado or madre is jugador_controlado
                    ),
                    anios=self.ANIOS_POR_PAREJA,
                    reduccion_fertilidad=0.02,
                )

    def _elegir_protagonista_generacion(self, generacion):
        """Busca en la generación un personaje apto con una pareja de esa generación."""
        candidatos = [
            personaje
            for personaje in generacion
            if self._puede_formar_pareja(personaje)
            and any(
                candidato.id != personaje.id
                and candidato.genero != personaje.genero
                and self._puede_formar_pareja(candidato)
                for candidato in generacion
            )
        ]
        return random.choice(candidatos) if candidatos else None

    def elegir_pareja_interactiva(self, jugador, opciones_totales):
        """Muestra a todos los integrantes de la generación y gestiona la elección de pareja."""
        print(f"\n==================================================")
        pais_jugador = formatear_pais(jugador.pais)
        print(
            f" TÚ ERES: {jugador.nombre_visible} | ID: {jugador.id} | "
            f"Género: {jugador.genero_visible} | "
            f"País: {pais_jugador}"
        )
        print(f"==================================================")
        print(
            "Integrantes disponibles (primero por género y después por país):"
        )

        def es_opcion_valida(personaje):
            return (
                self._puede_formar_pareja(personaje)
                and personaje.genero != jugador.genero
            )

        def clave_orden(personaje):
            pais = formatear_pais(personaje.pais).casefold()
            return (
                personaje.genero == jugador.genero,
                pais,
                personaje.id,
            )

        candidatos_lista = sorted(
            (
                personaje for personaje in opciones_totales
                if personaje.id != jugador.id
                and self._puede_formar_pareja(personaje)
            ),
            key=clave_orden,
        )

        indices_genero_contrario = []
        indices_pais_jugador = []
        indices_validos = set()
        for idx, p in enumerate(candidatos_lista, 1):
            if p.genero != jugador.genero:
                indices_genero_contrario.append(idx)
                if formatear_pais(p.pais).casefold() == pais_jugador.casefold():
                    indices_pais_jugador.append(idx)
            if es_opcion_valida(p):
                indices_validos.add(idx)
            etiquetas = []
            if p.genero == jugador.genero:
                etiquetas.append('MISMO GÉNERO; no elegible')
            if not p.puede_reproducirse:
                etiquetas.append('sin capacidad reproductiva')
            if Personaje._son_parientes_cercanos(jugador, p):
                etiquetas.append('parentesco cercano; riesgo de mutación aumentado')
            sufijo = f" ({'; '.join(etiquetas)})" if etiquetas else ''
            print(
                f"  [{idx}] Gen. {p.generacion} | {p.nombre_visible} | "
                f"País: {formatear_pais(p.pais)}{sufijo}"
            )

        if not indices_validos:
            raise ValueError('No hay parejas válidas para el personaje seleccionado.')

        def formatear_rango(indices):
            return (
                str(indices[0])
                if len(indices) == 1
                else f'{indices[0]}-{indices[-1]}'
            )

        rangos = [
            f'({formatear_rango(indices_genero_contrario)}) género contrario'
        ]
        if indices_pais_jugador:
            rangos.append(
                f'({formatear_rango(indices_pais_jugador)} {pais_jugador})'
            )
        print('Rangos mostrados: ' + '; '.join(rangos))
        fecha_nacimiento = getattr(jugador, 'fecha_nacimiento', None)
        texto_nacimiento = (
            fecha_nacimiento.strftime('%d/%m/%Y')
            if fecha_nacimiento is not None else 'No disponible'
        )
        texto_fecha_actual = (
            self.fecha_actual.strftime('%d/%m/%Y')
            if self.fecha_actual is not None else 'No disponible'
        )
        print(
            f"\nTú eres {jugador.nombre_visible} | País: {pais_jugador} | "
            f"Fecha de nacimiento: {texto_nacimiento} | "
            f"Fecha actual: {texto_fecha_actual}"
        )

        while True:
            try:
                print("\nIntroduce el número de la pareja que deseas elegir.")
                eleccion = int(input("> "))
                if eleccion in indices_validos:
                    seleccionado = candidatos_lista[eleccion - 1]
                    print(f"\n¡Has elegido a {seleccionado.nombre_visible} como pareja!")
                    return seleccionado
                if 1 <= eleccion <= len(candidatos_lista):
                    seleccionado = candidatos_lista[eleccion - 1]
                    if seleccionado.genero == jugador.genero:
                        print("Esa persona es de tu mismo género; elige un rango válido.")
                    elif not seleccionado.puede_reproducirse:
                        print("Esa persona no puede reproducirse; elige un rango válido.")
                    else:
                        print("Ese número no pertenece a los rangos válidos mostrados.")
                else:
                    print("Número fuera de los candidatos listados. Inténtalo de nuevo.")
            except ValueError:
                print("Por favor, introduce un número entero válido.")

    def ejecutar_simulacion(self):
        """Avanza las generaciones hasta que no queden parejas posibles de distinto género."""
        # La población inicial se copia para que el historial conserve cada generación.
        jugador_actual = self.poblacion[0]
        poblacion_actual = list(self.poblacion)

        while poblacion_actual:
            nacimientos = [
                personaje.fecha_nacimiento
                for personaje in poblacion_actual
                if personaje.fecha_nacimiento is not None
            ]
            if not nacimientos:
                break
            self.fecha_inicio_generacion = max(
                self._sumar_anios(
                    nacimiento, self.EDAD_INICIO_GENERACIONAL
                )
                for nacimiento in nacimientos
            )
            self._actualizar_todos_hasta(self.fecha_inicio_generacion)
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
                if self._puede_formar_pareja(personaje)
            }
            hombres = [
                p for p in participantes.values()
                if p.genero == 'M'
            ]
            mujeres = [
                p for p in participantes.values()
                if p.genero == 'F'
            ]

            if not hombres or not mujeres:
                print("(NO SE HA PODIDO REPRODUCIR)")
                print("\n⚠️ Ya no hay integrantes de ambos géneros para continuar la reproducción.")
                break

            # Los hijos se acumulan aparte; pasan a ser la población del siguiente ciclo.
            siguiente_generacion = []
            
            # --- TURNO DEL JUGADOR ---
            jugador_puede_elegir = (
                jugador_actual is not None
                and jugador_actual.id in participantes
                and self._puede_formar_pareja(jugador_actual)
                and any(
                    candidato.id != jugador_actual.id
                    and candidato.genero != jugador_actual.genero
                    and self._puede_formar_pareja(candidato)
                    for candidato in participantes.values()
                )
            )
            if not jugador_puede_elegir:
                if jugador_actual is not None:
                    print("(NO SE HA PODIDO REPRODUCIR)")
                jugador_actual = self._elegir_protagonista_generacion(
                    poblacion_actual
                )
                if jugador_actual is not None:
                    print(
                        f"Se elige a {jugador_actual.nombre_visible} "
                        "de esta generación para continuar."
                    )
                    opciones_jugador = [
                        personaje
                        for personaje in poblacion_actual
                        if personaje.vivo
                    ]
                else:
                    opciones_jugador = []
            else:
                opciones_jugador = list(participantes.values())

            if jugador_actual is not None:
                pareja_jugador = self.elegir_pareja_interactiva(
                    jugador_actual, opciones_jugador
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
                self._simular_infidelidad(
                    padre,
                    madre,
                    mujeres,
                    siguiente_generacion,
                    pareja_controlada=True,
                )
                self._procesar_parejas_adicionales(
                    (padre, madre),
                    hombres,
                    mujeres,
                    siguiente_generacion,
                    jugador_actual,
                )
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
                        "(NO SE HA PODIDO REPRODUCIR) "
                        f"No hubo descendencia durante los "
                        f"{self.ANIOS_POR_PAREJA} intentos."
                    )
                    jugador_actual = None

            # --- EMPAREJAMIENTO AUTOMÁTICO DE OTRAS PAREJAS ---
            random.shuffle(hombres)
            random.shuffle(mujeres)
            hombres = deque(hombres)
            mujeres = deque(mujeres)
            while hombres and mujeres:
                p_m = hombres.popleft()
                if not self._puede_formar_pareja(p_m):
                    continue
                p_f = None
                while mujeres:
                    candidata = mujeres.popleft()
                    if self._puede_formar_pareja(candidata):
                        p_f = candidata
                        break
                if p_f is None:
                    break
                hijos_bot = self.simular_descendencia_pareja(p_m, p_f)
                siguiente_generacion.extend(hijos_bot)
                self._simular_infidelidad(
                    p_m,
                    p_f,
                    mujeres,
                    siguiente_generacion,
                )
                self._procesar_parejas_adicionales(
                    (p_m, p_f),
                    hombres,
                    mujeres,
                    siguiente_generacion,
                    jugador_actual,
                )
                print(f"\nPareja automática: {p_m.nombre_visible} + {p_f.nombre_visible}")
                if not hijos_bot:
                    print(
                        f"  Sin descendencia en los "
                        f"{self.ANIOS_POR_PAREJA} años."
                    )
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

            self._actualizar_todos_hasta(
                self._sumar_anios(
                    self.fecha_inicio_generacion, self.ANIOS_POR_PAREJA
                )
            )
            poblacion_actual = siguiente_generacion
            self.historial_generaciones.append(
                self.ordenar_por_genero(siguiente_generacion)
            )
            if not siguiente_generacion:
                print(
                    "No nació nadie en la generación siguiente; "
                    "la simulación ha terminado."
                )
                break

        self.guardar_informe_completo()

    def guardar_informe_completo(self):
        """Exporta una fila por personaje en un libro Excel nuevo."""
        personajes_por_id = {personaje.id: personaje for personaje in self.poblacion}
        for generacion in self.historial_generaciones:
            personajes_por_id.update(
                (personaje.id, personaje) for personaje in generacion
            )
        coprogenitores = {}
        infidelidades_por_personaje = {}
        for padre, madre, hijo in self.registro_parejas:
            personajes_por_id.update(
                (personaje.id, personaje) for personaje in (padre, madre, hijo)
            )
            coprogenitores.setdefault(padre.id, set()).add(madre.id)
            coprogenitores.setdefault(madre.id, set()).add(padre.id)
        for personaje, pareja_infiel in self.registro_infidelidades:
            infidelidades_por_personaje.setdefault(personaje.id, set()).add(
                pareja_infiel.id
            )
            infidelidades_por_personaje.setdefault(pareja_infiel.id, set()).add(
                personaje.id
            )

        def serializar(valor):
            if valor is None:
                return ''
            if isinstance(valor, set):
                valor = sorted(valor, key=str)
            if isinstance(valor, (dict, list, tuple, set)):
                return json.dumps(
                    valor,
                    ensure_ascii=False,
                    default=lambda elemento: (
                        sorted(elemento, key=str)
                        if isinstance(elemento, set)
                        else str(elemento)
                    ),
                )
            return valor

        grupos = []
        encabezados = []

        def agregar_columna(grupo, encabezado):
            grupos.append(grupo)
            encabezados.append(encabezado)

        for campo in (
            'ID', 'Generación', 'Nombre', 'Apodo', 'Género',
            'Sexo cromosómico', 'Fecha de nacimiento',
            'Fecha de concepción', 'Fecha de muerte',
            'Año de nacimiento (pareja)', 'Tipo de documento',
            'Número de documento', 'País', 'Región', 'Localidad de nacimiento',
        ):
            agregar_columna('Identificación', campo)
        for campo in (
            'Edad', 'Vivo', 'Intersexual', 'Grupo sanguíneo', 'Factor Rh',
            'Piel', 'Ojos', 'Pelo', 'Fenotipo adicional',
        ):
            agregar_columna('Cuerpo', campo)
        for campo in (
            'Poderes activos', 'Poderes naturales', 'Poderes mutantes',
            'Rasgos especiales',
        ):
            agregar_columna('Poderes', campo)
        for numero in range(1, 24):
            agregar_columna('Cromosomas', f'Cromosoma {numero:02d}')
        agregar_columna('Cromosomas', 'Genotipo biológico')
        for campo in (
            'Mutaciones', 'Síndromes', 'Condiciones de salud', 'Deficiencias',
        ):
            agregar_columna('Deficiencias', campo)
        for campo in (
            'Padre ID', 'Madre ID', 'Hijos ID', 'Parejas ID',
            'Otros coprogenitores ID', 'Infidelidades ID',
            'Hermanos ID', 'Otros familiares ID',
        ):
            agregar_columna('Familia', campo)
        for campo in (
            'Adicciones', 'Variantes', 'Personalidades', 'Singularidad',
            'Inmortalidad', 'Entidad especial', 'Rasgos biológicos',
        ):
            agregar_columna('Otros', campo)

        filas = []
        for personaje in sorted(
            personajes_por_id.values(),
            key=lambda integrante: (integrante.generacion, integrante.id),
        ):
            fenotipo = getattr(personaje, 'fenotipo', {})
            sangre = getattr(personaje, 'sangre', {})
            padres = (personaje.padre, personaje.madre)
            hermanos = {
                hermano.id
                for progenitor in padres
                if progenitor is not None
                for hermano in getattr(progenitor, 'hijos', ())
                if hermano.id != personaje.id
            }
            abuelos = {
                familiar
                for progenitor in padres
                if progenitor is not None
                for familiar in (
                    getattr(progenitor, 'padre', None),
                    getattr(progenitor, 'madre', None),
                )
                if familiar is not None
            }
            otros_familiares = {abuelo.id for abuelo in abuelos}
            for abuelo in abuelos:
                for tio in getattr(abuelo, 'hijos', ()):
                    if tio.id != personaje.id and tio not in padres:
                        otros_familiares.add(tio.id)
                        otros_familiares.update(
                            primo.id
                            for primo in getattr(tio, 'hijos', ())
                            if primo.id != personaje.id
                        )
            otros_familiares.discard(personaje.id)
            fila = [
                personaje.id,
                personaje.generacion,
                personaje.nombre_visible,
                getattr(personaje, 'apodo', ''),
                personaje.genero_visible,
                getattr(personaje, 'sexo_cromosomico', ''),
                getattr(personaje, 'fecha_nacimiento', ''),
                getattr(personaje, 'fecha_concepcion', ''),
                getattr(personaje, 'fecha_muerte', ''),
                getattr(personaje, 'anio_nacimiento_pareja', ''),
                getattr(personaje, 'tipo_documento', ''),
                getattr(personaje, 'numero_documento', ''),
                formatear_pais(personaje.pais),
                obtener_region(personaje.pais),
                getattr(personaje, 'localidad_nacimiento', ''),
                getattr(personaje, 'edad', ''),
                'Sí' if getattr(personaje, 'vivo', False) else 'No',
                'Sí' if getattr(personaje, 'es_intersexual', False) else 'No',
                sangre.get('grupo', ''),
                sangre.get('rh', ''),
                fenotipo.get('piel', ''),
                fenotipo.get('ojos', ''),
                fenotipo.get('pelo', ''),
                serializar({
                    clave: valor for clave, valor in fenotipo.items()
                    if clave not in {'piel', 'ojos', 'pelo'}
                }),
                serializar(getattr(personaje, 'poderes_activos', ())),
                serializar(getattr(personaje, 'poderes_naturales', ())),
                serializar(getattr(personaje, 'poderes_mutantes', ())),
                serializar(getattr(personaje, 'rasgos_especiales', ())),
                *(
                    serializar(getattr(personaje, 'cromosomas', {}).get(numero, {}))
                    for numero in range(1, 24)
                ),
                serializar(getattr(personaje, 'genotipo_biologico', {})),
                serializar(getattr(personaje, 'mutaciones', ())),
                serializar(getattr(personaje, 'sindromes', ())),
                serializar(getattr(personaje, 'condiciones_salud', ())),
                serializar(getattr(personaje, 'deficiencias', ())),
                getattr(personaje.padre, 'id', ''),
                getattr(personaje.madre, 'id', ''),
                serializar([hijo.id for hijo in getattr(personaje, 'hijos', ())]),
                serializar([pareja.id for pareja in getattr(personaje, 'parejas', ())]),
                serializar(sorted(coprogenitores.get(personaje.id, set()))),
                serializar(
                    sorted(infidelidades_por_personaje.get(personaje.id, set()))
                ),
                serializar(sorted(hermanos)),
                serializar(sorted(otros_familiares)),
                serializar(getattr(personaje, 'adicciones', ())),
                serializar(getattr(personaje, 'variantes', {})),
                serializar(getattr(personaje, 'personalidades', ())),
                'Sí' if getattr(personaje, 'es_singularidad', False) else 'No',
                'Sí' if getattr(personaje, 'es_inmortal', False) else 'No',
                getattr(personaje, 'entidad_especial', '') or '',
                serializar(getattr(personaje, 'rasgos_biologicos', ())),
            ]
            filas.append(fila)

        libro = Workbook()
        maximo_datos_por_hoja = MAX_FILAS_EXCEL - 2
        total_hojas = max(
            1, (len(filas) + maximo_datos_por_hoja - 1) // maximo_datos_por_hoja
        )
        for indice in range(total_hojas):
            inicio = indice * maximo_datos_por_hoja
            fin = inicio + maximo_datos_por_hoja
            agregar_hoja_tabla(
                libro,
                f'Personajes_{indice + 1:03d}',
                encabezados,
                filas[inicio:fin],
                f'TablaPersonajes_{indice + 1}',
                grupos,
            )

        ruta_excel = guardar_libro_unico(libro, 'Motor')
        print(f'\nLibro XLSX guardado: {ruta_excel}')
        return ruta_excel

if __name__ == '__main__':
    motor = MotorSimulacion()
    motor.inicializar_mundo()
    motor.ejecutar_simulacion()
