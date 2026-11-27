"""Creación de personajes, herencia genética y datos de identidad del simulador."""

import random
from functools import lru_cache
from edeninfinity import (
    TODOS_LOS_PAISES, PAISES_POR_REGION, BANCO_NOMBRES_POR_REGION,
    generar_documento,
    determinar_localidad_nacimiento,
    determinar_grupo_sanguineo, determinar_rh_hijo, heredar_genoma,
    evaluar_mutaciones, determinar_rasgos_hijo, quitar_nombres_duplicados,
    obtener_nombre_poder, formatear_pais, crear_genotipo_biologico_fundador,
    heredar_genotipo_biologico, evaluar_rasgos_biologicos,
    obtener_ancestria_paises, pedigree_espanol_completo,
    clave_normalizada_nombre, obtener_apodo, determinar_entidad_especial,
    generar_adicciones, PODERES_MUTANTES_CONOCIDOS, TODOS_LOS_PODERES,
    generar_detalles_fenotipo, generar_condiciones_salud, determinar_tid,
    generar_personalidades_tid, evaluar_poder_cromosomico,
    aplicar_reglas_genero_simulado,
    COLORES_PELO, TONOS_PIEL, COLORES_OJOS,
)

# Bancos de apellidos regionales y nacionales para diversificar los personajes.
APELLIDOS_COMUNES_POR_REGION = {
    'Africa': 'Mohamed Ali Ahmed Ibrahim Hassan Abdullahi Abdi Diallo Traore Toure Kone Diop Ndiaye Sow Fall Camara Keita Barry Sissoko Coulibaly Mensah Owusu Boateng Osei Asare Ndlovu Dlamini Nkosi Khumalo Mokoena Mthembu Zulu Banda Phiri Chirwa Mwangi Ochieng Otieno Wanjiku Kiplagat Abebe Bekele Tadesse Tesfaye Alemu Gebre Mulugeta Maseko Molefe Botha Naidoo Pillay Kamau Njoroge'.split(),
    'Asia': 'Wang Li Zhang Liu Chen Yang Huang Zhao Wu Zhou Xu Sun Ma Zhu Hu Guo He Gao Lin Luo Kim Lee Park Choi Jung Kang Cho Yoon Tanaka Suzuki Takahashi Watanabe Ito Yamamoto Nakamura Kobayashi Sato Kato Yoshida Yamada Sasaki Yamaguchi Matsumoto Nguyen Tran Le Pham Hoang Huynh Phan Bui Dang Patel Singh Kumar Sharma Gupta Khan Das'.split(),
    'Europe': 'Smith Jones Williams Taylor Brown Davies Evans Wilson Thomas Johnson Roberts Robinson Wright Thompson Walker White Edwards Hughes Green Hall Lewis Harris Clarke Patel Jackson Wood Turner Martin Cooper Hill Ward Morris Moore King Baker Harrison Morgan Allen Mitchell Scott Young Campbell Adams Phillips Watson Richardson Cox Gray Bennett Carter Reed Bailey Bell Murphy Kelly Walsh Ryan O’Brien'.split(),
    'North America': 'Smith Johnson Williams Brown Jones Garcia Miller Davis Rodriguez Martinez Hernandez Lopez Gonzalez Wilson Anderson Thomas Taylor Moore Jackson Martin Lee Perez Thompson White Harris Sanchez Clark Ramirez Lewis Robinson Walker Young Allen King Wright Scott Torres Nguyen Hill Flores Green Adams Nelson Baker Hall Rivera Campbell Mitchell Carter Roberts Gomez Phillips Evans Turner Diaz Parker Cruz Edwards Collins Stewart Morris Morales'.split(),
    'South America': 'Silva Santos Oliveira Souza Pereira Costa Rodrigues Almeida Nascimento Lima Araújo Fernandes Carvalho Gomes Martins Rocha Ribeiro Alves Monteiro Mendes Barbosa Cardoso Soares Teixeira Correia Moreira Ferreira Castro Sánchez González Rodríguez Gómez Fernández López Martínez Pérez García Romero Torres Flores Ramírez Díaz Vargas Rojas Muñoz Contreras Herrera Medina Morales Jiménez Gutiérrez Castillo Ortiz Reyes Cruz Mendoza Vargas'.split(),
    'Oceania': 'Smith Williams Brown Jones Taylor Wilson Davies Evans Thomas Johnson White Martin Anderson Thompson Walker Robinson Wright Thompson Hall Lewis Harris Clarke Young King Baker Mitchell Campbell Scott Roberts Kelly Ryan Murphy Martin Turner Cooper Hill Ward Morris Moore Allen Green Jackson Wright Morgan Bell Hughes Bennett Carter Reed Bailey Parker Stewart Collins Phillips Campbell Gray Richardson Foster Cook Ward'.split(),
}

# Estos apellidos se priorizan antes de combinarse con el banco regional.
APELLIDOS_COMUNES_POR_PAIS = {
    'AR': 'González Rodríguez Gómez Fernández López Martínez Pérez García Sánchez Romero'.split(),
    'BR': 'Silva Santos Oliveira Souza Pereira Costa Rodrigues Almeida Nascimento Lima'.split(),
    'CA': 'Smith Brown Tremblay Martin Roy Wilson MacDonald Gagnon Johnson Lee'.split(),
    'CL': 'González Muñoz Rojas Díaz Pérez Soto Contreras Silva Martínez Sepúlveda'.split(),
    'CN': 'Wang Li Zhang Liu Chen Yang Huang Zhao Wu Zhou'.split(),
    'CO': 'Rodríguez Gómez González Martínez García López Hernández Sánchez Ramírez Pérez'.split(),
    'DE': 'Müller Schmidt Schneider Fischer Weber Meyer Wagner Becker Schulz Hoffmann'.split(),
    'ES': 'García Rodríguez González Fernández López Martínez Sánchez Pérez Gómez Martín'.split(),
    'FR': 'Martin Bernard Thomas Petit Robert Richard Durand Dubois Moreau Laurent Simon'.split(),
    'GB': 'Smith Jones Taylor Brown Williams Wilson Johnson Davies Patel Robinson Wright'.split(),
    'IN': 'Devi Singh Kumar Das Kaur Sharma Patel Shah Gupta Khan Verma'.split(),
    'IT': 'Rossi Russo Ferrari Esposito Bianchi Romano Colombo Bruno Ricci Marino'.split(),
    'JP': 'Sato Suzuki Takahashi Tanaka Watanabe Ito Yamamoto Nakamura Kobayashi Kato'.split(),
    'KR': 'Kim Lee Park Choi Jung Kang Cho Yoon Jang Lim'.split(),
    'MX': 'Hernández García Martínez López González Pérez Rodríguez Sánchez Ramírez Cruz'.split(),
    'PE': 'Quispe Flores Sánchez García Rodríguez Rojas Huamán Mamani López Pérez'.split(),
    'PT': 'Silva Santos Ferreira Pereira Oliveira Costa Rodrigues Martins Sousa Fernandes'.split(),
    'RU': 'Ivanov Smirnov Kuznetsov Popov Vasiliev Petrov Sokolov Mikhailov Novikov Fedorov'.split(),
    'US': 'Smith Johnson Williams Brown Jones Garcia Miller Davis Rodriguez Martinez'.split(),
    'ZA': 'Nkosi Ndlovu Khumalo Dlamini Mokoena Mthembu Zulu Botha Van der Merwe Naidoo'.split(),
}

# Los apellidos especiales se incluyen en todos los bancos nacionales.
APELLIDOS_ESPECIALES = ('Todo', 'Bonestone', 'Belial')
APELLIDOS_ESPECIALES_POR_PAIS = {
    'ES': (
        'Drago', 'Morato', 'Nieto', 'Santiago', 'Franco', 'DelHoyo',
        'Suarez', 'Mejias', 'Marcos', 'Cuesta', 'Recio', 'Matamoros',
        'de la Mancha', 'Delgado', 'Calatrava', 'Ruiz', 'Krysiuk', 'Gallo',
        'Daio', 'Vazquez', 'Steven',
    ),
    'AT': ('Hitler',),
    'AR': ('Wybie',),
    'US': ('WiFi', 'McMillen', 'Trump', 'Burch'),
    'JP': ('Nohara',),
    'ZA': ('Musk',),
}
APELLIDOS_ATLANTIS = ('Nimbus', 'Poseidón', 'Neptuno', 'Olimpus', 'Torappu', 'Nobi')
# Cada peso representa repeticiones en el conjunto usado para elegir un apellido.
APELLIDOS_VINCULADOS_POR_PAIS = {
    'ES': {'South America': 3},
    'GB': {'US': 3},
    'US': {'GB': 2},
    'CA': {'GB': 2},
    'AU': {'GB': 2},
    'NZ': {'GB': 2},
    'BR': {'PT': 1},
    'PT': {'BR': 2},
    'AT': {'DE': 1},
    'CH': {'DE': 1},
}

REGION_POR_PAIS = {
    pais: region
    for region, paises in PAISES_POR_REGION.items()
    for pais in paises
}
PAISES_DISPONIBLES = tuple(TODOS_LOS_PAISES)

@lru_cache(maxsize=256)
def _obtener_apellidos_disponibles(pais):
    """Construye una sola vez el banco ponderado de apellidos de cada país."""
    region = REGION_POR_PAIS.get(pais, 'Europe')
    if region == 'Fictional':
        region = 'Europe'
    apellidos_region = APELLIDOS_COMUNES_POR_REGION.get(
        region, APELLIDOS_COMUNES_POR_REGION['Europe']
    )
    apellidos_pais = APELLIDOS_COMUNES_POR_PAIS.get(pais, ())
    apellidos_comunes = list(dict.fromkeys((*apellidos_pais, *apellidos_region)))[:50]
    apellidos = [*apellidos_comunes, *APELLIDOS_ESPECIALES]
    for codigo_vinculado, peso in APELLIDOS_VINCULADOS_POR_PAIS.get(pais, {}).items():
        apellidos_vinculados = (
            APELLIDOS_COMUNES_POR_REGION[codigo_vinculado]
            if codigo_vinculado in APELLIDOS_COMUNES_POR_REGION
            else APELLIDOS_COMUNES_POR_PAIS.get(codigo_vinculado, ())
        )
        apellidos.extend(apellido for apellido in apellidos_vinculados for _ in range(peso))
    apellidos.extend(APELLIDOS_ESPECIALES_POR_PAIS.get(pais, ()))

    if pais == 'ATL':
        apellidos.extend(
            apellido for apellido in APELLIDOS_ATLANTIS if apellido not in apellidos
        )

    return tuple(apellidos)


@lru_cache(maxsize=64)
def _obtener_nombres_disponibles(region, genero):
    """Evita normalizar y quitar duplicados cada vez que nace alguien."""
    banco = BANCO_NOMBRES_POR_REGION.get(
        region, BANCO_NOMBRES_POR_REGION['Europe']
    )
    nombres = quitar_nombres_duplicados((*banco[genero], *banco['N']))
    if not nombres:
        banco = BANCO_NOMBRES_POR_REGION['Europe']
        nombres = quitar_nombres_duplicados((*banco[genero], *banco['N']))
    return tuple(nombres)


def generar_apellido(pais):
    """Elige al azar un apellido del banco ponderado del país."""
    return random.choice(_obtener_apellidos_disponibles(pais))


class Personaje:
    """Persona simulada con datos de identidad, progenitores y rasgos genéticos."""

    _id_counter = 1

    def __init__(
        self, nombre=None, genero=None, padre=None, madre=None, pais=None,
        generacion=None, probabilidad_adicional=0.0
    ):
        """Crea un fundador aleatorio o un descendiente de dos progenitores."""
        if genero not in (None, 'M', 'F', 'N'):
            raise ValueError("El género debe ser 'M', 'F' o 'N'.")
        # Los identificadores enlazan las fichas del árbol familiar dentro del proceso.
        self.id = Personaje._id_counter
        Personaje._id_counter += 1
        
        self.padre = padre
        self.madre = madre
        self._cache_ancestria_paises = None
        self._cache_pedigree_espanol_completo = None
        self.genero = genero if genero else random.choice(['M', 'F'])
        self.sexo_cromosomico = (
            self.genero if self.genero in {'M', 'F'}
            else random.choice(['M', 'F'])
        )
        self.es_intersexual = self.genero == 'N'
        self.cambio_genero_simulado = False
        self.entidad_especial = determinar_entidad_especial()
        self.hijos = []
        self.parejas = []
        self.pareja_numero_17_id = None
        self.poder_dai_dai_daisuki = False
        self.rentaro_aijou_nombrado = False
        self.parentesco_cercano = False
        self.es_singularidad = False
        self.es_inmortal = False
        self.rol_nacimiento_multiple = None
        self.rasgos_especiales = []
        self.adicciones = []
        
        # Los fundadores reciben ADN nuevo; los hijos heredan el de ambos progenitores.
        if padre is None or madre is None:
            self.pais = pais if pais else random.choice(PAISES_DISPONIBLES)
            self.generacion = 0 if generacion is None else generacion
            self.localidad_nacimiento = determinar_localidad_nacimiento(
                self.pais,
                generacion=self.generacion,
                es_primer_personaje=self.id == 1,
            )
            self._generar_adn_fundador()
        else:
            self.pais = pais if pais else padre.pais
            self.generacion = (
                max(padre.generacion, madre.generacion) + 1
                if generacion is None else generacion
            )
            self.localidad_nacimiento = determinar_localidad_nacimiento(
                self.pais,
                generacion=self.generacion,
                localidad_padre=padre.localidad_nacimiento,
                localidad_madre=madre.localidad_nacimiento,
            )
            self._heredar_adn(padre, madre, probabilidad_adicional)

        if padre is None or madre is None:
            self.apellido_paterno = generar_apellido(self.pais)
            self.apellido_materno = None
        else:
            self.apellido_paterno = padre.apellido_paterno
            self.apellido_materno = madre.apellido_paterno

        # Los nombres se escogen de bancos regionales preparados en caché.
        if nombre:
            self.nombre = nombre
        else:
            self.nombre = self._generar_nombre()
        self.apodo = obtener_apodo(
            self.nombre, self.apellido_paterno, self.apellidos
        )

        self.tipo_documento, self.numero_documento = generar_documento(self.pais)
        self.edad = 0
        self.vivo = True
        self.fecha_nacimiento = None
        self.fecha_concepcion = None
        self.fecha_muerte = None
        self.anio_nacimiento_pareja = None
        self._ultimo_anio_mortalidad = -1
        self._muerte_programada = None
        for progenitor in (padre, madre):
            if progenitor is not None:
                progenitor.hijos.append(self)

    @staticmethod
    def _obtener_ancestros(personaje, profundidad_maxima=2):
        ancestros = {}
        pendientes = [
            (getattr(personaje, 'padre', None), 1),
            (getattr(personaje, 'madre', None), 1),
        ]
        while pendientes:
            ancestro, distancia = pendientes.pop()
            if ancestro is None or distancia > profundidad_maxima:
                continue
            identificador = id(ancestro)
            if (
                identificador in ancestros
                and ancestros[identificador] <= distancia
            ):
                continue
            ancestros[identificador] = distancia
            if distancia < profundidad_maxima:
                pendientes.extend((
                    (getattr(ancestro, 'padre', None), distancia + 1),
                    (getattr(ancestro, 'madre', None), distancia + 1),
                ))
        return ancestros

    @classmethod
    def _son_parientes_cercanos(cls, primera_persona, segunda_persona):
        """Detecta ascendencia directa, hermanos, tíos/sobrinos y primos."""
        ancestros_primera = cls._obtener_ancestros(primera_persona)
        ancestros_segunda = cls._obtener_ancestros(segunda_persona)
        if (
            id(primera_persona) in ancestros_segunda
            or id(segunda_persona) in ancestros_primera
        ):
            return True
        return any(
            distancia_primera + ancestros_segunda[identificador] <= 4
            for identificador, distancia_primera in ancestros_primera.items()
            if identificador in ancestros_segunda
        )

    @staticmethod
    def _aplicar_mutaciones_parentesco(
        mutaciones, padre, madre, parentesco_cercano
    ):
        """Hereda mutaciones parentales y puede añadir una de novo si hay parentesco."""
        if not parentesco_cercano:
            return mutaciones

        mutaciones_parentales = dict.fromkeys(
            mutacion
            for progenitor in (padre, madre)
            for mutacion in (
                *getattr(progenitor, 'mutaciones', ()),
                *getattr(progenitor, 'sindromes', ()),
            )
        )
        for mutacion in mutaciones_parentales:
            if random.random() < 0.30 and mutacion not in mutaciones:
                mutaciones.append(mutacion)
        if random.random() < 0.10:
            mutaciones.append('Mutación nueva por parentesco cercano')
        return mutaciones

    def _generar_adn_fundador(self):
        """Crea un personaje completamente nuevo con 50% de probabilidad de gen/poder positivo."""
        # Los atributos se inicializan aquí para que cada fundador tenga estado independiente.
        self.sangre = {
            'grupo': random.choice(['A', 'B', 'O', 'AB']),
            'rh': random.choice(['+', '-', 'Neutro'])
        }
        
        self.cromosomas = {}
        self.poderes_activos = set()
        self.poderes_naturales = []
        
        # Los cromosomas 1–22 combinan genes y la posibilidad de activar un poder.
        for i in range(1, 23):
            tiene_poder = random.random() < 0.5
            genes = random.choice(['AB', 'Ab', 'aB', 'ab']) if not tiene_poder else 'AB'
            
            self.cromosomas[i] = {
                'genes': genes,
                'poder': 1 if tiene_poder else 0
            }
            if tiene_poder:
                self.poderes_activos.add(i)
                self.poderes_naturales.append(f"Cromosoma {i}: {obtener_nombre_poder(i, self.genero)}")
                
        # El cromosoma 23 representa el género según las reglas ficticias del simulador.
        self.cromosomas[23] = {
            'genes': 'AB' if self.sexo_cromosomico == 'M' else 'ab',
            'poder': 1 if self.sexo_cromosomico == 'M' else 0
        }
        self.poderes_naturales.append(
            f"Cromosoma 23: {obtener_nombre_poder(23, self.genero)}"
        )

        # Los rasgos visibles se generan independientemente de los genes anteriores.
        self.fenotipo = {
            'pelo': random.choice(COLORES_PELO),
            'piel': random.choice(TONOS_PIEL),
            'ojos': random.choice(COLORES_OJOS),
        }
        self.fenotipo.update(generar_detalles_fenotipo())

        # edeninfinity centraliza las mutaciones; las variantes se guardan por separado.
        self.sindromes, self.poderes_mutantes = evaluar_mutaciones(
            self.sexo_cromosomico, factor_sindrome=False
        )
        self.mutaciones = list(self.sindromes)
        self._actualizar_genero_por_condiciones()
        self.variantes = {
            'neurovariantes': [v for v in ('TEA', 'TDA', 'TDH') if random.random() < 0.05],
            'ludopathy': random.random() < 0.02,
            'diabetes': random.choice([None, 'A', 'B', 'Otros tipos']) if random.random() < 0.05 else None,
            'dioptria': random.randint(1, 10) if random.random() < 0.2 else None,
            'gafas': random.random() < 0.3,
            'omnisciencia': self.genero == 'M' and random.randint(1, 7**77) == 777
        }
        self.genotipo_biologico = crear_genotipo_biologico_fundador(
            self.sexo_cromosomico, self.pais
        )
        self.adicciones = generar_adicciones()
        self.condiciones_salud = generar_condiciones_salud()
        self.rasgos_biologicos, poderes_biologicos = evaluar_rasgos_biologicos(
            self.sexo_cromosomico, self.genotipo_biologico
        )
        self.nino_de_oro = (
            self.generacion >= 3 and pedigree_espanol_completo(self)
        )
        self.mutaciones.extend(self.rasgos_biologicos)
        self.poderes_mutantes.extend(poderes_biologicos)
        if self.nino_de_oro:
            self.poderes_mutantes.append('Golden baby')
        self.personalidades = []
        self._registrar_tid()

    def _heredar_adn(self, padre, madre, probabilidad_adicional=0.0):
        """Hereda el genoma usando las funciones reales de edeninfinity.py."""
        self.parentesco_cercano = self._son_parientes_cercanos(padre, madre)
        es_primer_hijo_especial = any(
            getattr(progenitor, 'entidad_especial', None)
            and not getattr(progenitor, 'hijos', ())
            for progenitor in (padre, madre)
        )
        # Los helpers compartidos mantienen las mismas reglas en ambos generadores.
        self.sangre = {
            'grupo': determinar_grupo_sanguineo(padre.sangre['grupo'], madre.sangre['grupo']),
            'rh': determinar_rh_hijo(padre.sangre['rh'], madre.sangre['rh'])
        }
        
        # Herencia de genoma de edeninfinity
        genoma_hijo, _ = heredar_genoma(
            padre.cromosomas, madre.cromosomas, self.sexo_cromosomico
        )
        
        # Fenotipos parentales
        pelo, piel, ojos = determinar_rasgos_hijo(
            {'fenotipo': padre.fenotipo}, 
            {'fenotipo': madre.fenotipo}
        )
        self.fenotipo = {'pelo': pelo, 'piel': piel, 'ojos': ojos}
        self.fenotipo.update(
            generar_detalles_fenotipo(padre.fenotipo, madre.fenotipo)
        )
        
        # Evaluación de mutaciones
        tiene_sindrome_padres = len(getattr(padre, 'sindromes', [])) > 0 or len(getattr(madre, 'sindromes', [])) > 0
        muts, pod_muts = evaluar_mutaciones(
            self.sexo_cromosomico, tiene_sindrome_padres,
            probabilidad_adicional
        )
        self._aplicar_mutaciones_parentesco(
            muts, padre, madre, self.parentesco_cercano
        )
        self.sindromes = muts
        self.mutaciones = list(muts)
        self._actualizar_genero_por_condiciones()
        self.poderes_activos = set()
        self.poderes_naturales = []
        for numero in range(1, 23):
            activo, poder_nuevo, mutacion_positiva = evaluar_poder_cromosomico(
                numero, padre.cromosomas, madre.cromosomas, genoma_hijo
            )
            if activo:
                self.poderes_activos.add(numero)
                detalle = ' (poder nuevo, 3%)' if poder_nuevo else ''
                self.poderes_naturales.append(
                    f'Cromosoma {numero}: '
                    f'{obtener_nombre_poder(numero, self.sexo_cromosomico)}'
                    f'{detalle}'
                )
            if mutacion_positiva:
                pod_muts.append(
                    f"Mutación positiva del cromosoma {numero}"
                )
        self.poderes_naturales.append(
            f'Cromosoma 23: '
            f'{obtener_nombre_poder(23, self.genero)}'
        )
        self.cromosomas = {
            i: {
                'genes': genoma_hijo[i],
                'poder': (
                    int(i in self.poderes_activos)
                    if i < 23
                    else int(self.genero == 'M')
                ),
            }
            for i in range(1, 24)
        }
        self.genotipo_biologico = heredar_genotipo_biologico(
            self.sexo_cromosomico, padre.genotipo_biologico,
            madre.genotipo_biologico,
            self.pais, obtener_ancestria_paises(self)
        )
        self.rasgos_biologicos, poderes_biologicos = evaluar_rasgos_biologicos(
            self.sexo_cromosomico, self.genotipo_biologico
        )
        self.adicciones = generar_adicciones((
            getattr(padre, 'adicciones', ()),
            getattr(madre, 'adicciones', ()),
        ))
        self.nino_de_oro = (
            self.generacion >= 3 and pedigree_espanol_completo(self)
        )
        self.condiciones_salud = generar_condiciones_salud((
            getattr(padre, 'condiciones_salud', ()),
            getattr(madre, 'condiciones_salud', ()),
        ))
        self.mutaciones.extend(self.rasgos_biologicos)
        self.poderes_mutantes = [*pod_muts, *poderes_biologicos]
        if self.nino_de_oro:
            self.poderes_mutantes.append('Golden baby')
        self.variantes = {'neurovariantes': [], 'ludopathy': False, 'diabetes': None, 'dioptria': None, 'gafas': False, 'omnisciencia': False}
        self.personalidades = []
        self._registrar_tid()
        if es_primer_hijo_especial:
            self._aplicar_singularidad()

    @property
    def puede_reproducirse(self):
        """Indica si el personaje participa en la reproducción binaria del motor."""
        return (
            self.genero in {'M', 'F'}
            and not self.es_intersexual
            and not self.cambio_genero_simulado
        )

    def _actualizar_genero_por_condiciones(self):
        """Aplica las reglas ficticias de intersexualidad y cambio infrecuente."""
        (
            self.genero,
            self.es_intersexual,
            self.cambio_genero_simulado,
        ) = aplicar_reglas_genero_simulado(
            self.genero, (*self.sindromes, *self.mutaciones)
        )
        if getattr(self, 'poderes_naturales', None):
            self.poderes_naturales[-1] = (
                f'Cromosoma 23: {obtener_nombre_poder(23, self.genero)}'
            )
        if getattr(self, 'cromosomas', None) and 23 in self.cromosomas:
            self.cromosomas[23]['poder'] = int(self.genero == 'M')

    def _registrar_tid(self):
        """Añade el TID ficticio y sus poderes alternativos al personaje."""
        tid, poder = determinar_tid()
        if not tid:
            return
        self.mutaciones.append(tid)
        self.poderes_mutantes.append(poder)
        self.personalidades = generar_personalidades_tid(
            self.poderes_activos, self.genero
        )

    def _aplicar_singularidad(self):
        """Da al primer hijo de una entidad especial todos los poderes sin efectos negativos."""
        self.es_singularidad = True
        self.es_inmortal = True
        self.rasgos_especiales = ['Singularidad', 'Inmortalidad']
        self.sindromes = []
        self.mutaciones = []
        self.rasgos_biologicos = []
        self.adicciones = []
        self.condiciones_salud = []
        self.personalidades = []
        self.genotipo_biologico = {
            nombre: 0 for nombre in self.genotipo_biologico
        }
        self._activar_todos_los_cromosomas()
        self.poderes_mutantes = sorted(
            PODERES_MUTANTES_CONOCIDOS | {'Singularidad', 'Inmortalidad'}
        )

    def _activar_todos_los_cromosomas(self):
        """Activa los poderes genéticos cromosómicos del personaje."""
        self.cromosomas = {
            numero: {
                'genes': 'AB',
                'poder': 1 if numero <= 22 else self.cromosomas[numero]['poder'],
            }
            for numero in range(1, 24)
        }
        self.poderes_activos = set(range(1, 23))
        self.poderes_naturales = [
            f'Cromosoma {numero}: {obtener_nombre_poder(numero, self.genero)}'
            for numero in range(1, 23)
        ]

    def aplicar_rol_nacimiento_multiple(self, rol, entidad_progenitora=None):
        """Aplica las habilidades especiales asignadas a una camada excepcional."""
        self.rol_nacimiento_multiple = rol
        if rol == 'Singularidad':
            self._aplicar_singularidad()
        elif rol == 'Arcángel':
            self.rasgos_especiales = ['Arcángel']
            self._activar_todos_los_cromosomas()
            self.poderes_mutantes = sorted(
                {*self.poderes_mutantes, 'Arcángel'}
            )
        elif rol == 'Rey Divino Infernal':
            self.rasgos_especiales = ['Rey Divino Infernal']
            self._activar_todos_los_cromosomas()
            self.poderes_mutantes = sorted(
                TODOS_LOS_PODERES
                | {'Rey Divino Infernal', 'Nulificación de cromosomas'}
            )
            if entidad_progenitora == 'DIOS':
                self.poderes_mutantes.extend(('Cristo', 'Convertir agua en vino'))
                self.adicciones = sorted({*self.adicciones, 'alcohol'})

    def _generar_nombre(self):
        """Selecciona un nombre del banco precalculado para región y género."""
        region = REGION_POR_PAIS.get(self.pais, 'Europe')
        nombres = _obtener_nombres_disponibles(region, self.genero)
        nombre_pila = random.choice(nombres)
        return f"{nombre_pila} {self.apellidos}"

    @property
    def apellidos(self):
        """Une los apellidos existentes sin introducir separadores vacíos."""
        return ' '.join(
            apellido for apellido in (self.apellido_paterno, self.apellido_materno)
            if apellido
        )

    @property
    def nombre_visible(self):
        """Devuelve el nombre completo y, si corresponde, su apodo personalizado."""
        nombre_completo = self.nombre
        tokens_nombre = tuple(
            clave_normalizada_nombre(token) for token in nombre_completo.split()
        )
        tokens_apellidos = tuple(
            clave_normalizada_nombre(token) for token in self.apellidos.split()
        )
        if (
            tokens_apellidos
            and tokens_nombre[-len(tokens_apellidos):] != tokens_apellidos
        ):
            nombre_completo = f'{nombre_completo} {self.apellidos}'.strip()
        return (
            f'{nombre_completo}, {self.apodo}'
            if self.apodo else nombre_completo
        )

    def reproducir(
        self, pareja, *, generacion=None, probabilidad_adicional=0.0
    ):
        """Crea un descendiente y asigna los papeles parentales según el género."""
        if not self.vivo or not pareja.vivo:
            raise ValueError("Los personajes fallecidos no pueden reproducirse.")
        if self.edad < 16 or pareja.edad < 16:
            raise ValueError("Los personajes deben tener al menos 16 años.")
        if not self.puede_reproducirse or not pareja.puede_reproducirse:
            raise ValueError(
                'Los personajes sin capacidad reproductiva no pueden tener '
                'descendencia en esta simulación.'
            )
        if self.genero == pareja.genero:
            raise ValueError("No se pueden reproducir personajes del mismo género.")
        
        padre = self if self.genero == 'M' else pareja
        madre = self if self.genero == 'F' else pareja
        
        return Personaje(
            padre=padre, madre=madre, generacion=generacion,
            probabilidad_adicional=probabilidad_adicional
        )

    def mostrar_ficha(self):
        """Imprime los rasgos principales del personaje en la terminal."""
        print(f"\n--- FICHA: {self.nombre_visible} (ID: {self.id}) ---")
        print(
            f"Género: {self.genero_visible} | Edad: {self.edad} | "
            f"País: {formatear_pais(self.pais)}"
        )
        print(f"Lugar de nacimiento: {self.localidad_nacimiento}")
        for etiqueta, fecha in (
            ("Fecha de nacimiento", self.fecha_nacimiento),
            ("Fecha de concepción", self.fecha_concepcion),
            ("Fecha de muerte", self.fecha_muerte),
        ):
            if fecha is not None:
                print(f"{etiqueta}: {fecha.strftime('%d/%m/%Y')}")
        print(
            "Capacidad reproductiva: "
            f"{'Sí' if self.puede_reproducirse else 'No'}"
        )
        print(f"Sangre: {self.sangre['grupo']}({self.sangre['rh']})")
        print(f"Fenotipo: Pelo {self.fenotipo['pelo']} | Piel {self.fenotipo['piel']} | Ojos {self.fenotipo['ojos']}")
        print(f"Poderes Activos ({len(self.poderes_activos)}):")
        for p in self.poderes_naturales:
            print(f"  * {p}")
        if self.entidad_especial:
            print(f"Entidad especial: {self.entidad_especial}")
        if self.rasgos_especiales:
            print(f"Rasgos especiales: {', '.join(self.rasgos_especiales)}")
        if self.es_inmortal:
            print("Inmortal: Sí")
        if self.adicciones:
            print(
                "Conductas/adicciones simuladas (no diagnóstico): "
                f"{', '.join(self.adicciones)}"
            )
        if self.condiciones_salud:
            print(
                "Condiciones de salud simuladas (no diagnóstico): "
                f"{', '.join(self.condiciones_salud)}"
            )
        for personalidad in self.personalidades:
            print(
                f"{personalidad['nombre']} "
                f"(género simulado: {personalidad['genero_simulado']}): "
                f"{', '.join(personalidad['poderes']) or 'Sin poderes'}"
            )
        if self.poderes_mutantes:
            print(f"Poderes Mutantes Despiertos: {', '.join(self.poderes_mutantes)}")
        if self.mutaciones:
            print(f"Mutaciones/Síndromes: {', '.join(self.mutaciones)}")

    @property
    def genero_visible(self):
        """Traduce el código interno a una etiqueta legible."""
        return {
            'M': 'Masculino',
            'F': 'Femenino',
            'N': 'Neutro (intersexual)',
        }[self.genero]        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
