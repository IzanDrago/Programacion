"""Creación de personajes, herencia genética y datos de identidad del simulador."""

# Importa `random` para usar ese módulo en este archivo.
import random
# Importa los nombres de `lru_cache` desde `functools`.
from functools import lru_cache
# Inicia la importación de nombres desde `edeninfinity`.
from edeninfinity import (
    # Incluye `TODOS_LOS_PAISES, PAISES_POR_REGION, BANCO_NOMBRES_POR_REGION` en la importación desde `edeninfinity`.
    TODOS_LOS_PAISES, PAISES_POR_REGION, BANCO_NOMBRES_POR_REGION,
    # Incluye `generar_documento` en la importación desde `edeninfinity`.
    generar_documento,
    # Incluye `determinar_localidad_nacimiento` en la importación desde `edeninfinity`.
    determinar_localidad_nacimiento,
    # Incluye `determinar_grupo_sanguineo, determinar_rh_hijo, heredar_genoma` en la importación desde `edeninfinity`.
    determinar_grupo_sanguineo, determinar_rh_hijo, heredar_genoma,
    # Incluye `evaluar_mutaciones, determinar_rasgos_hijo, quitar_nombres_duplicados` en la importación desde `edeninfinity`.
    evaluar_mutaciones, determinar_rasgos_hijo, quitar_nombres_duplicados,
    # Incluye `obtener_nombre_poder, formatear_pais, crear_genotipo_biologico_fundador` en la importación desde `edeninfinity`.
    obtener_nombre_poder, formatear_pais, crear_genotipo_biologico_fundador,
    # Incluye `heredar_genotipo_biologico, evaluar_rasgos_biologicos` en la importación desde `edeninfinity`.
    heredar_genotipo_biologico, evaluar_rasgos_biologicos,
    # Incluye `obtener_ancestria_paises, pedigree_espanol_completo` en la importación desde `edeninfinity`.
    obtener_ancestria_paises, pedigree_espanol_completo,
    # Incluye `clave_normalizada_nombre, obtener_apodo, determinar_entidad_especial` en la importación desde `edeninfinity`.
    clave_normalizada_nombre, obtener_apodo, determinar_entidad_especial,
    # Incluye `generar_adicciones, PODERES_MUTANTES_CONOCIDOS, TODOS_LOS_PODERES` en la importación desde `edeninfinity`.
    generar_adicciones, PODERES_MUTANTES_CONOCIDOS, TODOS_LOS_PODERES,
    # Incluye `generar_detalles_fenotipo, generar_condiciones_salud, determinar_tid` en la importación desde `edeninfinity`.
    generar_detalles_fenotipo, generar_condiciones_salud, determinar_tid,
    # Incluye `generar_personalidades_tid, evaluar_poder_cromosomico` en la importación desde `edeninfinity`.
    generar_personalidades_tid, evaluar_poder_cromosomico,
    # Incluye `aplicar_reglas_genero_simulado` en la importación desde `edeninfinity`.
    aplicar_reglas_genero_simulado,
    # Incluye `COLORES_PELO, TONOS_PIEL, COLORES_OJOS` en la importación desde `edeninfinity`.
    COLORES_PELO, TONOS_PIEL, COLORES_OJOS,
# Cierra la lista de nombres importados desde `edeninfinity`.
)

# Bancos de apellidos regionales y nacionales para diversificar los personajes.
# Define la constante `APELLIDOS_COMUNES_POR_REGION` con un diccionario con las entradas indicadas.
APELLIDOS_COMUNES_POR_REGION = {
    # Registra `'Africa'` junto con los apellidos asociados a esa región en `APELLIDOS_COMUNES_POR_REGION`.
    'Africa': 'Mohamed Ali Ahmed Ibrahim Hassan Abdullahi Abdi Diallo Traore Toure Kone Diop Ndiaye Sow Fall Camara Keita Barry Sissoko Coulibaly Mensah Owusu Boateng Osei Asare Ndlovu Dlamini Nkosi Khumalo Mokoena Mthembu Zulu Banda Phiri Chirwa Mwangi Ochieng Otieno Wanjiku Kiplagat Abebe Bekele Tadesse Tesfaye Alemu Gebre Mulugeta Maseko Molefe Botha Naidoo Pillay Kamau Njoroge'.split(),
    # Registra `'Asia'` junto con los apellidos asociados a esa región en `APELLIDOS_COMUNES_POR_REGION`.
    'Asia': 'Wang Li Zhang Liu Chen Yang Huang Zhao Wu Zhou Xu Sun Ma Zhu Hu Guo He Gao Lin Luo Kim Lee Park Choi Jung Kang Cho Yoon Tanaka Suzuki Takahashi Watanabe Ito Yamamoto Nakamura Kobayashi Sato Kato Yoshida Yamada Sasaki Yamaguchi Matsumoto Nguyen Tran Le Pham Hoang Huynh Phan Bui Dang Patel Singh Kumar Sharma Gupta Khan Das'.split(),
    # Registra `'Europe'` junto con los apellidos asociados a esa región en `APELLIDOS_COMUNES_POR_REGION`.
    'Europe': 'Smith Jones Williams Taylor Brown Davies Evans Wilson Thomas Johnson Roberts Robinson Wright Thompson Walker White Edwards Hughes Green Hall Lewis Harris Clarke Patel Jackson Wood Turner Martin Cooper Hill Ward Morris Moore King Baker Harrison Morgan Allen Mitchell Scott Young Campbell Adams Phillips Watson Richardson Cox Gray Bennett Carter Reed Bailey Bell Murphy Kelly Walsh Ryan O’Brien'.split(),
    # Registra `'North America'` junto con los apellidos asociados a esa región en `APELLIDOS_COMUNES_POR_REGION`.
    'North America': 'Smith Johnson Williams Brown Jones Garcia Miller Davis Rodriguez Martinez Hernandez Lopez Gonzalez Wilson Anderson Thomas Taylor Moore Jackson Martin Lee Perez Thompson White Harris Sanchez Clark Ramirez Lewis Robinson Walker Young Allen King Wright Scott Torres Nguyen Hill Flores Green Adams Nelson Baker Hall Rivera Campbell Mitchell Carter Roberts Gomez Phillips Evans Turner Diaz Parker Cruz Edwards Collins Stewart Morris Morales'.split(),
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'South America'` junto con los apellidos asociados a esa región en `APELLIDOS_COMUNES_POR_REGION`.
    'South America': 'Silva Santos Oliveira Souza Pereira Costa Rodrigues Almeida Nascimento Lima Araújo Fernandes Carvalho Gomes Martins Rocha Ribeiro Alves Monteiro Mendes Barbosa Cardoso Soares Teixeira Correia Moreira Ferreira Castro Sánchez González Rodríguez Gómez Fernández López Martínez Pérez García Romero Torres Flores Ramírez Díaz Vargas Rojas Muñoz Contreras Herrera Medina Morales Jiménez Gutiérrez Castillo Ortiz Reyes Cruz Mendoza Vargas'.split(),
    # Registra `'Oceania'` junto con los apellidos asociados a esa región en `APELLIDOS_COMUNES_POR_REGION`.
    'Oceania': 'Smith Williams Brown Jones Taylor Wilson Davies Evans Thomas Johnson White Martin Anderson Thompson Walker Robinson Wright Thompson Hall Lewis Harris Clarke Young King Baker Mitchell Campbell Scott Roberts Kelly Ryan Murphy Martin Turner Cooper Hill Ward Morris Moore Allen Green Jackson Wright Morgan Bell Hughes Bennett Carter Reed Bailey Parker Stewart Collins Phillips Campbell Gray Richardson Foster Cook Ward'.split(),
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}

# Estos apellidos se priorizan antes de combinarse con el banco regional.
# Define la constante `APELLIDOS_COMUNES_POR_PAIS` con un diccionario con las entradas indicadas.
APELLIDOS_COMUNES_POR_PAIS = {
    # Registra `'AR'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'AR': 'González Rodríguez Gómez Fernández López Martínez Pérez García Sánchez Romero'.split(),
    # Registra `'BR'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'BR': 'Silva Santos Oliveira Souza Pereira Costa Rodrigues Almeida Nascimento Lima'.split(),
    # Registra `'CA'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'CA': 'Smith Brown Tremblay Martin Roy Wilson MacDonald Gagnon Johnson Lee'.split(),
    # Registra `'CL'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'CL': 'González Muñoz Rojas Díaz Pérez Soto Contreras Silva Martínez Sepúlveda'.split(),
    # Registra `'CN'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'CN': 'Wang Li Zhang Liu Chen Yang Huang Zhao Wu Zhou'.split(),
    # Registra `'CO'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'CO': 'Rodríguez Gómez González Martínez García López Hernández Sánchez Ramírez Pérez'.split(),
    # Registra `'DE'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'DE': 'Müller Schmidt Schneider Fischer Weber Meyer Wagner Becker Schulz Hoffmann'.split(),
    # Registra `'ES'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'ES': 'García Rodríguez González Fernández López Martínez Sánchez Pérez Gómez Martín'.split(),
    # Registra `'FR'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'FR': 'Martin Bernard Thomas Petit Robert Richard Durand Dubois Moreau Laurent Simon'.split(),
    # Registra `'GB'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'GB': 'Smith Jones Taylor Brown Williams Wilson Johnson Davies Patel Robinson Wright'.split(),
    # Registra `'IN'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'IN': 'Devi Singh Kumar Das Kaur Sharma Patel Shah Gupta Khan Verma'.split(),
    # Registra `'IT'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'IT': 'Rossi Russo Ferrari Esposito Bianchi Romano Colombo Bruno Ricci Marino'.split(),
    # Registra `'JP'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'JP': 'Sato Suzuki Takahashi Tanaka Watanabe Ito Yamamoto Nakamura Kobayashi Kato'.split(),
    # Registra `'KR'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'KR': 'Kim Lee Park Choi Jung Kang Cho Yoon Jang Lim'.split(),
    # Registra `'MX'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'MX': 'Hernández García Martínez López González Pérez Rodríguez Sánchez Ramírez Cruz'.split(),
    # Registra `'PE'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'PE': 'Quispe Flores Sánchez García Rodríguez Rojas Huamán Mamani López Pérez'.split(),
    # Registra `'PT'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'PT': 'Silva Santos Ferreira Pereira Oliveira Costa Rodrigues Martins Sousa Fernandes'.split(),
    # Registra `'RU'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'RU': 'Ivanov Smirnov Kuznetsov Popov Vasiliev Petrov Sokolov Mikhailov Novikov Fedorov'.split(),
    # Registra `'US'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'US': 'Smith Johnson Williams Brown Jones Garcia Miller Davis Rodriguez Martinez'.split(),
    # Registra `'ZA'` junto con los apellidos asociados a ese país en `APELLIDOS_COMUNES_POR_PAIS`.
    'ZA': 'Nkosi Ndlovu Khumalo Dlamini Mokoena Mthembu Zulu Botha Van der Merwe Naidoo'.split(),
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}

# Los apellidos especiales se incluyen en todos los bancos nacionales.
# Define la constante `APELLIDOS_ESPECIALES` con una tupla con los elementos indicados.
APELLIDOS_ESPECIALES = ('Todo', 'Bonestone', 'Belial')
# Define la constante `APELLIDOS_ESPECIALES_POR_PAIS` con un diccionario con las entradas indicadas.
APELLIDOS_ESPECIALES_POR_PAIS = {
    # Registra `'ES'` junto con los apellidos asociados a ese país en `APELLIDOS_ESPECIALES_POR_PAIS`.
    'ES': (
        # Añade este elemento a la estructura de datos `APELLIDOS_ESPECIALES_POR_PAIS`.
        'Drago', 'Morato', 'Nieto', 'Santiago', 'Franco', 'DelHoyo',
        # Añade este elemento a la estructura de datos `APELLIDOS_ESPECIALES_POR_PAIS`.
        'Suarez', 'Mejias', 'Marcos', 'Cuesta', 'Recio', 'Matamoros',
        # Añade este elemento a la estructura de datos `APELLIDOS_ESPECIALES_POR_PAIS`.
        'de la Mancha', 'Delgado', 'Calatrava', 'Ruiz', 'Krysiuk', 'Gallo',
        # Añade este elemento a la estructura de datos `APELLIDOS_ESPECIALES_POR_PAIS`.
        'Daio', 'Vazquez', 'Steven',
    # Añade este elemento a la estructura de datos `APELLIDOS_ESPECIALES_POR_PAIS`.
    ),
    # Registra `'AT'` junto con los apellidos asociados a ese país en `APELLIDOS_ESPECIALES_POR_PAIS`.
    'AT': ('Hitler',),
    # Registra `'AR'` junto con los apellidos asociados a ese país en `APELLIDOS_ESPECIALES_POR_PAIS`.
    'AR': ('Wybie',),
    # Registra `'US'` junto con los apellidos asociados a ese país en `APELLIDOS_ESPECIALES_POR_PAIS`.
    'US': ('WiFi', 'McMillen', 'Trump', 'Burch'),
    # Registra `'JP'` junto con los apellidos asociados a ese país en `APELLIDOS_ESPECIALES_POR_PAIS`.
    'JP': ('Nohara',),
    # Registra `'ZA'` junto con los apellidos asociados a ese país en `APELLIDOS_ESPECIALES_POR_PAIS`.
    'ZA': ('Musk',),
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}
# Define la constante `APELLIDOS_ATLANTIS` con una tupla con los elementos indicados.
APELLIDOS_ATLANTIS = ('Nimbus', 'Poseidón', 'Neptuno', 'Olimpus', 'Torappu', 'Nobi')
# Cada peso representa repeticiones en el conjunto usado para elegir un apellido.
# Define la constante `APELLIDOS_VINCULADOS_POR_PAIS` con un diccionario con las entradas indicadas.
APELLIDOS_VINCULADOS_POR_PAIS = {
    # Registra `'ES'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'ES': {'South America': 3},
    # Registra `'GB'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'GB': {'US': 3},
    # Registra `'US'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'US': {'GB': 2},
    # Registra `'CA'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'CA': {'GB': 2},
    # Registra `'AU'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'AU': {'GB': 2},
    # Registra `'NZ'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'NZ': {'GB': 2},
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'BR'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'BR': {'PT': 1},
    # Registra `'PT'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'PT': {'BR': 2},
    # Registra `'AT'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'AT': {'DE': 1},
    # Registra `'CH'` junto con los apellidos asociados a ese país en `APELLIDOS_VINCULADOS_POR_PAIS`.
    'CH': {'DE': 1},
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}

# Define la constante `REGION_POR_PAIS` con una colección construida a partir de los elementos que cumplen su condición.
REGION_POR_PAIS = {
    # Define el dato `pais` y su valor o anotación `: region`.
    # Completa la expresión con `pais: region` para calcular el valor que necesita la instrucción.
    pais: region
    # Recorre `PAISES_POR_REGION.items()` y asigna cada elemento a `region, paises`.
    for region, paises in PAISES_POR_REGION.items()
    # Recorre `paises` y asigna cada elemento a `pais`.
    for pais in paises
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}
# Define la constante `PAISES_DISPONIBLES` con el resultado de llamar a `tuple`.
PAISES_DISPONIBLES = tuple(TODOS_LOS_PAISES)

# Aplica `@lru_cache` a la definición que aparece a continuación.
@lru_cache(maxsize=256)
# Declara la función `_obtener_apellidos_disponibles` y comienza su definición.
def _obtener_apellidos_disponibles(pais):
    """Construye una sola vez el banco ponderado de apellidos de cada país."""
    # Guarda en `region` el resultado de llamar a `REGION_POR_PAIS.get`.
    region = REGION_POR_PAIS.get(pais, 'Europe')
    # Evalúa `region == 'Fictional'` y ejecuta el bloque si resulta verdadero.
    if region == 'Fictional':
        # Guarda en `region` el valor fijo `'Europe'`.
        region = 'Europe'
    # Guarda en `apellidos_region` el resultado de llamar a `APELLIDOS_COMUNES_POR_REGION.get`.
    apellidos_region = APELLIDOS_COMUNES_POR_REGION.get(
        # Completa los argumentos de la llamada a `APELLIDOS_COMUNES_POR_REGION.get`.
        region, APELLIDOS_COMUNES_POR_REGION['Europe']
    # Cierra la llamada a `APELLIDOS_COMUNES_POR_REGION.get`.
    # Cierra la llamada a `APELLIDOS_COMUNES_POR_REGION.get`.
    )
    # Guarda en `apellidos_pais` el resultado de llamar a `APELLIDOS_COMUNES_POR_PAIS.get`.
    apellidos_pais = APELLIDOS_COMUNES_POR_PAIS.get(pais, ())
    # Guarda en `apellidos_comunes` el resultado de `list(dict.fromkeys((*apellidos_pais, *apellidos_region)))[:50]`.
    apellidos_comunes = list(dict.fromkeys((*apellidos_pais, *apellidos_region)))[:50]
    # Guarda en `apellidos` una lista con los elementos indicados.
    apellidos = [*apellidos_comunes, *APELLIDOS_ESPECIALES]
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Recorre `APELLIDOS_VINCULADOS_POR_PAIS.get(pais, {}).items()` y asigna cada elemento a `codigo_vinculado, peso`.
    for codigo_vinculado, peso in APELLIDOS_VINCULADOS_POR_PAIS.get(pais, {}).items():
        # Guarda en `apellidos_vinculados` el resultado de `APELLIDOS_COMUNES_POR_REGION[codigo_vinculado] if codigo_vinculado in APELLIDOS_COMUNES_POR_REGION else APELLIDOS_COMUNES_POR_PAIS.get(codigo_vinculado, ())`.
        apellidos_vinculados = (
            # Completa la expresión con `APELLIDOS_COMUNES_POR_REGION[codigo_vinculado]` para calcular el valor que necesita la instrucción.
            APELLIDOS_COMUNES_POR_REGION[codigo_vinculado]
            # Evalúa `codigo_vinculado in APELLIDOS_COMUNES_POR_REGION` y ejecuta el bloque si resulta verdadero.
            if codigo_vinculado in APELLIDOS_COMUNES_POR_REGION
            # Llama a `APELLIDOS_COMUNES_POR_PAIS.get` para consultar un valor asociado a una clave.
            else APELLIDOS_COMUNES_POR_PAIS.get(codigo_vinculado, ())
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Llama a `apellidos.extend` para añadir varios elementos a una lista.
        apellidos.extend(apellido for apellido in apellidos_vinculados for _ in range(peso))
    # Llama a `apellidos.extend` para añadir varios elementos a una lista.
    apellidos.extend(APELLIDOS_ESPECIALES_POR_PAIS.get(pais, ()))

    # Evalúa `pais == 'ATL'` y ejecuta el bloque si resulta verdadero.
    if pais == 'ATL':
        # Llama a `apellidos.extend` para añadir varios elementos a una lista.
        apellidos.extend(
            # Completa los argumentos de la llamada a `apellidos.extend`.
            apellido for apellido in APELLIDOS_ATLANTIS if apellido not in apellidos
        # Cierra la llamada a `apellidos.extend`.
        # Cierra la llamada a `apellidos.extend`.
        )

    # Devuelve `tuple(apellidos)` como resultado de la función.
    return tuple(apellidos)


# Aplica `@lru_cache` a la definición que aparece a continuación.
@lru_cache(maxsize=64)
# Declara la función `_obtener_nombres_disponibles` y comienza su definición.
def _obtener_nombres_disponibles(region, genero):
    """Evita normalizar y quitar duplicados cada vez que nace alguien."""
    # Guarda en `banco` el resultado de llamar a `BANCO_NOMBRES_POR_REGION.get`.
    banco = BANCO_NOMBRES_POR_REGION.get(
        # Completa los argumentos de la llamada a `BANCO_NOMBRES_POR_REGION.get`.
        region, BANCO_NOMBRES_POR_REGION['Europe']
    # Cierra la llamada a `BANCO_NOMBRES_POR_REGION.get`.
    # Cierra la llamada a `BANCO_NOMBRES_POR_REGION.get`.
    )
    # Guarda en `nombres` el resultado de llamar a `quitar_nombres_duplicados`.
    nombres = quitar_nombres_duplicados((*banco[genero], *banco['N']))
    # Evalúa `not nombres` y ejecuta el bloque si resulta verdadero.
    if not nombres:
        # Guarda en `banco` el resultado de `BANCO_NOMBRES_POR_REGION['Europe']`.
        banco = BANCO_NOMBRES_POR_REGION['Europe']
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `nombres` el resultado de llamar a `quitar_nombres_duplicados`.
        nombres = quitar_nombres_duplicados((*banco[genero], *banco['N']))
    # Devuelve `tuple(nombres)` como resultado de la función.
    return tuple(nombres)


# Declara la función `generar_apellido` y comienza su definición.
def generar_apellido(pais):
    """Elige al azar un apellido del banco ponderado del país."""
    # Devuelve `random.choice(_obtener_apellidos_disponibles(pais))` como resultado de la función.
    return random.choice(_obtener_apellidos_disponibles(pais))


# Declara la clase `Personaje` para agrupar sus datos y operaciones.
class Personaje:
    """Persona simulada con datos de identidad, progenitores y rasgos genéticos."""

    # Guarda en `_id_counter` el valor fijo `1`.
    _id_counter = 1

    # Declara la función `__init__` y comienza su definición.
    def __init__(
        # Declara el parámetro `self` que recibirá la función.
        self, nombre=None, genero=None, padre=None, madre=None, pais=None,
        # Declara el parámetro `generacion` que recibirá la función.
        generacion=None, probabilidad_adicional=0.0
    # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
    ):
        """Crea un fundador aleatorio o un descendiente de dos progenitores."""
        # Evalúa `genero not in (None, 'M', 'F', 'N')` y ejecuta el bloque si resulta verdadero.
        if genero not in (None, 'M', 'F', 'N'):
            # Lanza `ValueError("El género debe ser 'M', 'F' o 'N'.")` para comunicar el error.
            raise ValueError("El género debe ser 'M', 'F' o 'N'.")
        # Los identificadores enlazan las fichas del árbol familiar dentro del proceso.
        # Inicializa el atributo `id` con el resultado de `Personaje._id_counter`.
        self.id = Personaje._id_counter
        # Actualiza `Personaje._id_counter` aplicándole `` y el valor indicado.
        Personaje._id_counter += 1
        
        # Inicializa el atributo `padre` con el resultado de `padre`.
        self.padre = padre
        # Inicializa el atributo `madre` con el resultado de `madre`.
        self.madre = madre
        # Inicializa el atributo `genero` con el resultado de `genero if genero else random.choice(['M', 'F'])`.
        self.genero = genero if genero else random.choice(['M', 'F'])
        # Inicializa el atributo `sexo_cromosomico` con el resultado de `self.genero if self.genero in {'M', 'F'} else random.choice(['M', 'F'])`.
        self.sexo_cromosomico = (
            # Añade este elemento a la estructura de datos `self.sexo_cromosomico`.
            self.genero if self.genero in {'M', 'F'}
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Llama a `random.choice` para elegir un elemento al azar.
            else random.choice(['M', 'F'])
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Inicializa el atributo `es_intersexual` con el resultado de `self.genero == 'N'`.
        self.es_intersexual = self.genero == 'N'
        # Inicializa el atributo `cambio_genero_simulado` con el valor fijo `False`.
        self.cambio_genero_simulado = False
        # Inicializa el atributo `entidad_especial` con el resultado de llamar a `determinar_entidad_especial`.
        self.entidad_especial = determinar_entidad_especial()
        # Inicializa el atributo `hijos` con una lista vacía.
        self.hijos = []
        # Inicializa el atributo `parentesco_cercano` con el valor fijo `False`.
        self.parentesco_cercano = False
        # Inicializa el atributo `es_singularidad` con el valor fijo `False`.
        self.es_singularidad = False
        # Inicializa el atributo `es_inmortal` con el valor fijo `False`.
        self.es_inmortal = False
        # Inicializa el atributo `rol_nacimiento_multiple` con el valor fijo `None`.
        self.rol_nacimiento_multiple = None
        # Inicializa el atributo `rasgos_especiales` con una lista vacía.
        self.rasgos_especiales = []
        # Inicializa el atributo `adicciones` con una lista vacía.
        self.adicciones = []
        
        # Los fundadores reciben ADN nuevo; los hijos heredan el de ambos progenitores.
        # Evalúa `padre is None or madre is None` y ejecuta el bloque si resulta verdadero.
        if padre is None or madre is None:
            # Inicializa el atributo `pais` con el resultado de `pais if pais else random.choice(PAISES_DISPONIBLES)`.
            self.pais = pais if pais else random.choice(PAISES_DISPONIBLES)
            # Inicializa el atributo `generacion` con el resultado de `0 if generacion is None else generacion`.
            self.generacion = 0 if generacion is None else generacion
            # Inicializa el atributo `localidad_nacimiento` con el resultado de llamar a `determinar_localidad_nacimiento`.
            self.localidad_nacimiento = determinar_localidad_nacimiento(
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                self.pais,
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                generacion=self.generacion,
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                es_primer_personaje=self.id == 1,
            # Cierra la llamada a `determinar_localidad_nacimiento`.
            # Cierra la llamada a `determinar_localidad_nacimiento`.
            )
            # Ejecuta `self._generar_adn_fundador` con los valores indicados y obtiene su resultado.
            self._generar_adn_fundador()
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Inicializa el atributo `pais` con el resultado de `pais if pais else padre.pais`.
            self.pais = pais if pais else padre.pais
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Inicializa el atributo `generacion` con el resultado de `max(padre.generacion, madre.generacion) + 1 if generacion is None else generacion`.
            self.generacion = (
                # Ejecuta `max` con los valores indicados y obtiene su resultado.
                max(padre.generacion, madre.generacion) + 1
                # Evalúa `generacion is None else generacion` y ejecuta el bloque si resulta verdadero.
                if generacion is None else generacion
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )
            # Inicializa el atributo `localidad_nacimiento` con el resultado de llamar a `determinar_localidad_nacimiento`.
            self.localidad_nacimiento = determinar_localidad_nacimiento(
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                self.pais,
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                generacion=self.generacion,
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                localidad_padre=padre.localidad_nacimiento,
                # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
                localidad_madre=madre.localidad_nacimiento,
            # Cierra la llamada a `determinar_localidad_nacimiento`.
            # Cierra la llamada a `determinar_localidad_nacimiento`.
            )
            # Ejecuta `self._heredar_adn` con los valores indicados y obtiene su resultado.
            self._heredar_adn(padre, madre, probabilidad_adicional)

        # Evalúa `padre is None or madre is None` y ejecuta el bloque si resulta verdadero.
        if padre is None or madre is None:
            # Inicializa el atributo `apellido_paterno` con el resultado de llamar a `generar_apellido`.
            self.apellido_paterno = generar_apellido(self.pais)
            # Inicializa el atributo `apellido_materno` con el valor fijo `None`.
            self.apellido_materno = None
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Inicializa el atributo `apellido_paterno` con el resultado de `padre.apellido_paterno`.
            self.apellido_paterno = padre.apellido_paterno
            # Inicializa el atributo `apellido_materno` con el resultado de `madre.apellido_paterno`.
            self.apellido_materno = madre.apellido_paterno

        # Los nombres se escogen de bancos regionales preparados en caché.
        # Evalúa `nombre` y ejecuta el bloque si resulta verdadero.
        if nombre:
            # Inicializa el atributo `nombre` con el resultado de `nombre`.
            self.nombre = nombre
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Inicializa el atributo `nombre` con el resultado de llamar a `self._generar_nombre`.
            self.nombre = self._generar_nombre()
        # Inicializa el atributo `apodo` con el resultado de llamar a `obtener_apodo`.
        self.apodo = obtener_apodo(
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Completa los argumentos de la llamada a `obtener_apodo`.
            self.nombre, self.apellido_paterno, self.apellidos
        # Cierra la llamada a `obtener_apodo`.
        # Cierra la llamada a `obtener_apodo`.
        )

        # Guarda en `(self.tipo_documento, self.numero_documento)` el resultado de llamar a `generar_documento`.
        self.tipo_documento, self.numero_documento = generar_documento(self.pais)
        # Inicializa el atributo `edad` con el valor fijo `0`.
        self.edad = 0
        # Inicializa el atributo `vivo` con el valor fijo `True`.
        self.vivo = True
        # Recorre `(padre, madre)` y asigna cada elemento a `progenitor`.
        for progenitor in (padre, madre):
            # Evalúa `progenitor is not None` y ejecuta el bloque si resulta verdadero.
            if progenitor is not None:
                # Llama a `progenitor.hijos.append` para añadir un elemento a una lista.
                progenitor.hijos.append(self)

    # Aplica `@staticmethod` a la definición que aparece a continuación.
    @staticmethod
    # Declara la función `_obtener_ancestros` y comienza su definición.
    def _obtener_ancestros(personaje, profundidad_maxima=2):
        # Guarda en `ancestros` un diccionario con las entradas indicadas.
        ancestros = {}
        # Guarda en `pendientes` una lista con los elementos indicados.
        pendientes = [
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            (getattr(personaje, 'padre', None), 1),
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            (getattr(personaje, 'madre', None), 1),
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Repite el bloque mientras se cumpla la condición `pendientes`.
        # Repite el bloque mientras `pendientes` siga siendo verdadera.
        # Repite el bloque mientras `pendientes` siga siendo verdadera.
        # Repite el bloque mientras `pendientes` sea verdadero.
        # Repite el bloque mientras `pendientes` sea verdadero.
        # Repite el bloque mientras `pendientes` sea verdadero.
        # Repite el bloque mientras `pendientes` sea verdadero.
        # Repite el bloque mientras `pendientes` sea verdadero.
        while pendientes:
            # Guarda en `(ancestro, distancia)` el resultado de llamar a `pendientes.pop`.
            ancestro, distancia = pendientes.pop()
            # Evalúa `ancestro is None or distancia > profundidad_maxima` y ejecuta el bloque si resulta verdadero.
            if ancestro is None or distancia > profundidad_maxima:
                # Salta al siguiente ciclo del bucle actual.
                continue
            # Guarda en `identificador` el resultado de llamar a `id`.
            identificador = id(ancestro)
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Inicia una condición que continúa en las líneas siguientes.
            # Inicia una condición que continúa en las líneas siguientes.
            if (
                # Comprueba si `identificador in ancestros` cumple la condición de pertenencia.
                identificador in ancestros
                # Completa la condición de control con `and ancestros[identificador] <= distancia`.
                # Añade este criterio a la condición de control: `and ancestros[identificador] <= distancia`.
                and ancestros[identificador] <= distancia
            # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
            ):
                # Salta al siguiente ciclo del bucle actual.
                continue
            # Guarda en `ancestros[identificador]` el resultado de `distancia`.
            ancestros[identificador] = distancia
            # Evalúa `distancia < profundidad_maxima` y ejecuta el bloque si resulta verdadero.
            if distancia < profundidad_maxima:
                # Llama a `pendientes.extend` para añadir varios elementos a una lista.
                pendientes.extend((
                    # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
                    (getattr(ancestro, 'padre', None), distancia + 1),
                    # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
                    (getattr(ancestro, 'madre', None), distancia + 1),
                # Completa los argumentos de la llamada a `pendientes.extend`.
                ))
        # Devuelve `ancestros` como resultado de la función.
        return ancestros

    # Aplica `@classmethod` a la definición que aparece a continuación.
    @classmethod
    # Declara la función `_son_parientes_cercanos` y comienza su definición.
    def _son_parientes_cercanos(cls, primera_persona, segunda_persona):
        """Detecta ascendencia directa, hermanos, tíos/sobrinos y primos."""
        # Guarda en `ancestros_primera` el resultado de llamar a `cls._obtener_ancestros`.
        ancestros_primera = cls._obtener_ancestros(primera_persona)
        # Guarda en `ancestros_segunda` el resultado de llamar a `cls._obtener_ancestros`.
        ancestros_segunda = cls._obtener_ancestros(segunda_persona)
        # Inicia una condición que continúa en las líneas siguientes.
        # Inicia una condición que continúa en las líneas siguientes.
        if (
            # Comprueba si `id(primera_persona) in ancestros_segunda` cumple la condición de pertenencia.
            id(primera_persona) in ancestros_segunda
            # Completa la condición de control con `or id(segunda_persona) in ancestros_primera`.
            # Añade este criterio a la condición de control: `or id(segunda_persona) in ancestros_primera`.
            or id(segunda_persona) in ancestros_primera
        # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
        ):
            # Devuelve `True` como resultado de la función.
            return True
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Devuelve `any(` como resultado de la función.
        return any(
            # Completa los argumentos de la llamada a `any`.
            distancia_primera + ancestros_segunda[identificador] <= 4
            # Recorre `ancestros_primera.items()` y asigna cada elemento a `identificador, distancia_primera`.
            for identificador, distancia_primera in ancestros_primera.items()
            # Evalúa `identificador in ancestros_segunda` y ejecuta el bloque si resulta verdadero.
            if identificador in ancestros_segunda
        # Cierra la llamada a `any`.
        # Cierra la llamada a `any`.
        )

    # Aplica `@staticmethod` a la definición que aparece a continuación.
    @staticmethod
    # Declara la función `_aplicar_mutaciones_parentesco` y comienza su definición.
    def _aplicar_mutaciones_parentesco(
        # Declara el parámetro `mutaciones` que recibirá la función.
        mutaciones, padre, madre, parentesco_cercano
    # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
    ):
        """Hereda mutaciones parentales y puede añadir una de novo si hay parentesco."""
        # Evalúa `not parentesco_cercano` y ejecuta el bloque si resulta verdadero.
        if not parentesco_cercano:
            # Devuelve `mutaciones` como resultado de la función.
            return mutaciones

        # Guarda en `mutaciones_parentales` el resultado de llamar a `dict.fromkeys`.
        mutaciones_parentales = dict.fromkeys(
            # Completa los argumentos de la llamada a `dict.fromkeys`.
            mutacion
            # Recorre `(padre, madre)` y asigna cada elemento a `progenitor`.
            for progenitor in (padre, madre)
            # Recorre `(` y asigna cada elemento a `mutacion`.
            for mutacion in (
                # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
                *getattr(progenitor, 'mutaciones', ()),
                # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
                *getattr(progenitor, 'sindromes', ()),
            # Cierra la llamada a `dict.fromkeys`.
            # Cierra la llamada a `dict.fromkeys`.
            )
        # Cierra la llamada a `dict.fromkeys`.
        # Cierra la llamada a `dict.fromkeys`.
        )
        # Recorre `mutaciones_parentales` y asigna cada elemento a `mutacion`.
        for mutacion in mutaciones_parentales:
            # Evalúa `random.random() < 0.30 and mutacion not in mutaciones` y ejecuta el bloque si resulta verdadero.
            if random.random() < 0.30 and mutacion not in mutaciones:
                # Llama a `mutaciones.append` para añadir un elemento a una lista.
                mutaciones.append(mutacion)
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `random.random() < 0.10` y ejecuta el bloque si resulta verdadero.
        if random.random() < 0.10:
            # Llama a `mutaciones.append` para añadir un elemento a una lista.
            mutaciones.append('Mutación nueva por parentesco cercano')
        # Devuelve `mutaciones` como resultado de la función.
        return mutaciones

    # Declara la función `_generar_adn_fundador` y comienza su definición.
    def _generar_adn_fundador(self):
        """Crea un personaje completamente nuevo con 50% de probabilidad de gen/poder positivo."""
        # Los atributos se inicializan aquí para que cada fundador tenga estado independiente.
        # Inicializa el atributo `sangre` con un diccionario con las entradas indicadas.
        self.sangre = {
            # Registra `'grupo'` junto con el valor asociado a esa clave en `self.sangre`.
            'grupo': random.choice(['A', 'B', 'O', 'AB']),
            # Registra `'rh'` junto con el valor asociado a esa clave en `self.sangre`.
            'rh': random.choice(['+', '-', 'Neutro'])
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        
        # Inicializa el atributo `cromosomas` con un diccionario con las entradas indicadas.
        self.cromosomas = {}
        # Inicializa el atributo `poderes_activos` con el resultado de llamar a `set`.
        self.poderes_activos = set()
        # Inicializa el atributo `poderes_naturales` con una lista vacía.
        self.poderes_naturales = []
        
        # Los cromosomas 1–22 combinan genes y la posibilidad de activar un poder.
        # Recorre `range(1, 23)` y asigna cada elemento a `i`.
        for i in range(1, 23):
            # Guarda en `tiene_poder` el resultado de `random.random() < 0.5`.
            tiene_poder = random.random() < 0.5
            # Guarda en `genes` el resultado de `random.choice(['AB', 'Ab', 'aB', 'ab']) if not tiene_poder else 'AB'`.
            genes = random.choice(['AB', 'Ab', 'aB', 'ab']) if not tiene_poder else 'AB'
            
            # Inicializa el atributo `cromosomas[i]` con un diccionario con las entradas indicadas.
            self.cromosomas[i] = {
                # Registra `'genes'` junto con el valor asociado a esa clave en `self.cromosomas[i]`.
                'genes': genes,
                # Registra `'poder'` junto con el valor asociado a esa clave en `self.cromosomas[i]`.
                'poder': 1 if tiene_poder else 0
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            }
            # Evalúa `tiene_poder` y ejecuta el bloque si resulta verdadero.
            if tiene_poder:
                # Llama a `self.poderes_activos.add` para incorporar un elemento a un conjunto.
                self.poderes_activos.add(i)
                # Llama a `self.poderes_naturales.append` para añadir un elemento a una lista.
                self.poderes_naturales.append(f"Cromosoma {i}: {obtener_nombre_poder(i, self.genero)}")
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                
        # El cromosoma 23 representa el género según las reglas ficticias del simulador.
        # Inicializa el atributo `cromosomas[23]` con un diccionario con las entradas indicadas.
        self.cromosomas[23] = {
            # Registra `'genes'` junto con el valor asociado a esa clave en `self.cromosomas[23]`.
            'genes': 'AB' if self.sexo_cromosomico == 'M' else 'ab',
            # Registra `'poder'` junto con el valor asociado a esa clave en `self.cromosomas[23]`.
            'poder': 1 if self.sexo_cromosomico == 'M' else 0
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Llama a `self.poderes_naturales.append` para añadir un elemento a una lista.
        self.poderes_naturales.append(
            # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
            f"Cromosoma 23: {obtener_nombre_poder(23, self.genero)}"
        # Cierra la llamada a `self.poderes_naturales.append`.
        # Cierra la llamada a `self.poderes_naturales.append`.
        )

        # Los rasgos visibles se generan independientemente de los genes anteriores.
        # Inicializa el atributo `fenotipo` con un diccionario con las entradas indicadas.
        self.fenotipo = {
            # Registra `'pelo'` junto con el valor asociado a esa clave en `self.fenotipo`.
            'pelo': random.choice(COLORES_PELO),
            # Registra `'piel'` junto con el valor asociado a esa clave en `self.fenotipo`.
            'piel': random.choice(TONOS_PIEL),
            # Registra `'ojos'` junto con el valor asociado a esa clave en `self.fenotipo`.
            'ojos': random.choice(COLORES_OJOS),
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Llama a `self.fenotipo.update` para actualizar las entradas de una estructura.
        self.fenotipo.update(generar_detalles_fenotipo())

        # edeninfinity centraliza las mutaciones; las variantes se guardan por separado.
        # Guarda en `(self.sindromes, self.poderes_mutantes)` el resultado de llamar a `evaluar_mutaciones`.
        self.sindromes, self.poderes_mutantes = evaluar_mutaciones(
            # Completa los argumentos de la llamada a `evaluar_mutaciones`.
            self.sexo_cromosomico, factor_sindrome=False
        # Cierra la llamada a `evaluar_mutaciones`.
        # Cierra la llamada a `evaluar_mutaciones`.
        )
        # Inicializa el atributo `mutaciones` con el resultado de llamar a `list`.
        self.mutaciones = list(self.sindromes)
        # Ejecuta `self._actualizar_genero_por_condiciones` con los valores indicados y obtiene su resultado.
        self._actualizar_genero_por_condiciones()
        # Inicializa el atributo `variantes` con un diccionario con las entradas indicadas.
        self.variantes = {
            # Registra `'neurovariantes'` junto con el valor asociado a esa clave en `self.variantes`.
            'neurovariantes': [v for v in ('TEA', 'TDA', 'TDH') if random.random() < 0.05],
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Registra `'ludopathy'` junto con el valor asociado a esa clave en `self.variantes`.
            'ludopathy': random.random() < 0.02,
            # Registra `'diabetes'` junto con el valor asociado a esa clave en `self.variantes`.
            'diabetes': random.choice([None, 'A', 'B', 'Otros tipos']) if random.random() < 0.05 else None,
            # Registra `'dioptria'` junto con el valor asociado a esa clave en `self.variantes`.
            'dioptria': random.randint(1, 10) if random.random() < 0.2 else None,
            # Registra `'gafas'` junto con el valor asociado a esa clave en `self.variantes`.
            'gafas': random.random() < 0.3,
            # Registra `'omnisciencia'` junto con el valor asociado a esa clave en `self.variantes`.
            'omnisciencia': self.genero == 'M' and random.randint(1, 7**77) == 777
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Inicializa el atributo `genotipo_biologico` con el resultado de llamar a `crear_genotipo_biologico_fundador`.
        self.genotipo_biologico = crear_genotipo_biologico_fundador(
            # Completa los argumentos de la llamada a `crear_genotipo_biologico_fundador`.
            self.sexo_cromosomico, self.pais
        # Cierra la llamada a `crear_genotipo_biologico_fundador`.
        # Cierra la llamada a `crear_genotipo_biologico_fundador`.
        )
        # Inicializa el atributo `adicciones` con el resultado de llamar a `generar_adicciones`.
        self.adicciones = generar_adicciones()
        # Inicializa el atributo `condiciones_salud` con el resultado de llamar a `generar_condiciones_salud`.
        self.condiciones_salud = generar_condiciones_salud()
        # Guarda en `(self.rasgos_biologicos, poderes_biologicos)` el resultado de llamar a `evaluar_rasgos_biologicos`.
        self.rasgos_biologicos, poderes_biologicos = evaluar_rasgos_biologicos(
            # Completa los argumentos de la llamada a `evaluar_rasgos_biologicos`.
            self.sexo_cromosomico, self.genotipo_biologico
        # Cierra la llamada a `evaluar_rasgos_biologicos`.
        # Cierra la llamada a `evaluar_rasgos_biologicos`.
        )
        # Inicializa el atributo `nino_de_oro` con el resultado de `self.generacion >= 3 and pedigree_espanol_completo(self)`.
        self.nino_de_oro = (
            # Ejecuta `pedigree_espanol_completo` con los valores indicados y obtiene su resultado.
            self.generacion >= 3 and pedigree_espanol_completo(self)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Llama a `self.mutaciones.extend` para añadir varios elementos a una lista.
        self.mutaciones.extend(self.rasgos_biologicos)
        # Llama a `self.poderes_mutantes.extend` para añadir varios elementos a una lista.
        self.poderes_mutantes.extend(poderes_biologicos)
        # Evalúa `self.nino_de_oro` y ejecuta el bloque si resulta verdadero.
        if self.nino_de_oro:
            # Llama a `self.poderes_mutantes.append` para añadir un elemento a una lista.
            self.poderes_mutantes.append('Golden baby')
        # Inicializa el atributo `personalidades` con una lista vacía.
        self.personalidades = []
        # Ejecuta `self._registrar_tid` con los valores indicados y obtiene su resultado.
        self._registrar_tid()

    # Declara la función `_heredar_adn` y comienza su definición.
    def _heredar_adn(self, padre, madre, probabilidad_adicional=0.0):
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        """Hereda el genoma usando las funciones reales de edeninfinity.py."""
        # Inicializa el atributo `parentesco_cercano` con el resultado de llamar a `self._son_parientes_cercanos`.
        self.parentesco_cercano = self._son_parientes_cercanos(padre, madre)
        # Guarda en `es_primer_hijo_especial` el resultado de llamar a `any`.
        es_primer_hijo_especial = any(
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            getattr(progenitor, 'entidad_especial', None)
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            and not getattr(progenitor, 'hijos', ())
            # Recorre `(padre, madre)` y asigna cada elemento a `progenitor`.
            for progenitor in (padre, madre)
        # Cierra la llamada a `any`.
        # Cierra la llamada a `any`.
        )
        # Los helpers compartidos mantienen las mismas reglas en ambos generadores.
        # Inicializa el atributo `sangre` con un diccionario con las entradas indicadas.
        self.sangre = {
            # Registra `'grupo'` junto con el valor asociado a esa clave en `self.sangre`.
            'grupo': determinar_grupo_sanguineo(padre.sangre['grupo'], madre.sangre['grupo']),
            # Registra `'rh'` junto con el valor asociado a esa clave en `self.sangre`.
            'rh': determinar_rh_hijo(padre.sangre['rh'], madre.sangre['rh'])
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        
        # Herencia de genoma de edeninfinity
        # Guarda en `(genoma_hijo, _)` el resultado de llamar a `heredar_genoma`.
        genoma_hijo, _ = heredar_genoma(
            # Completa los argumentos de la llamada a `heredar_genoma`.
            padre.cromosomas, madre.cromosomas, self.sexo_cromosomico
        # Cierra la llamada a `heredar_genoma`.
        # Cierra la llamada a `heredar_genoma`.
        )
        
        # Fenotipos parentales
        # Guarda en `(pelo, piel, ojos)` el resultado de llamar a `determinar_rasgos_hijo`.
        pelo, piel, ojos = determinar_rasgos_hijo(
            # Completa los argumentos de la llamada a `determinar_rasgos_hijo`.
            {'fenotipo': padre.fenotipo}, 
            # Completa los argumentos de la llamada a `determinar_rasgos_hijo`.
            {'fenotipo': madre.fenotipo}
        # Cierra la llamada a `determinar_rasgos_hijo`.
        # Cierra la llamada a `determinar_rasgos_hijo`.
        )
        # Inicializa el atributo `fenotipo` con un diccionario con las entradas indicadas.
        self.fenotipo = {'pelo': pelo, 'piel': piel, 'ojos': ojos}
        # Llama a `self.fenotipo.update` para actualizar las entradas de una estructura.
        self.fenotipo.update(
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Ejecuta `generar_detalles_fenotipo` con los valores indicados y obtiene su resultado.
            generar_detalles_fenotipo(padre.fenotipo, madre.fenotipo)
        # Cierra la llamada a `self.fenotipo.update`.
        # Cierra la llamada a `self.fenotipo.update`.
        )
        
        # Evaluación de mutaciones
        # Guarda en `tiene_sindrome_padres` el resultado de `len(getattr(padre, 'sindromes', [])) > 0 or len(getattr(madre, 'sindromes', [])) > 0`.
        tiene_sindrome_padres = len(getattr(padre, 'sindromes', [])) > 0 or len(getattr(madre, 'sindromes', [])) > 0
        # Guarda en `(muts, pod_muts)` el resultado de llamar a `evaluar_mutaciones`.
        muts, pod_muts = evaluar_mutaciones(
            # Completa los argumentos de la llamada a `evaluar_mutaciones`.
            self.sexo_cromosomico, tiene_sindrome_padres,
            # Completa los argumentos de la llamada a `evaluar_mutaciones`.
            probabilidad_adicional
        # Cierra la llamada a `evaluar_mutaciones`.
        # Cierra la llamada a `evaluar_mutaciones`.
        )
        # Ejecuta `self._aplicar_mutaciones_parentesco` con los valores indicados y obtiene su resultado.
        self._aplicar_mutaciones_parentesco(
            # Completa los argumentos de la llamada a `self._aplicar_mutaciones_parentesco`.
            muts, padre, madre, self.parentesco_cercano
        # Cierra la llamada a `self._aplicar_mutaciones_parentesco`.
        # Cierra la llamada a `self._aplicar_mutaciones_parentesco`.
        )
        # Inicializa el atributo `sindromes` con el resultado de `muts`.
        self.sindromes = muts
        # Inicializa el atributo `mutaciones` con el resultado de llamar a `list`.
        self.mutaciones = list(muts)
        # Ejecuta `self._actualizar_genero_por_condiciones` con los valores indicados y obtiene su resultado.
        self._actualizar_genero_por_condiciones()
        # Inicializa el atributo `poderes_activos` con el resultado de llamar a `set`.
        self.poderes_activos = set()
        # Inicializa el atributo `poderes_naturales` con una lista vacía.
        self.poderes_naturales = []
        # Recorre `range(1, 23)` y asigna cada elemento a `numero`.
        for numero in range(1, 23):
            # Guarda en `(activo, poder_nuevo, mutacion_positiva)` el resultado de llamar a `evaluar_poder_cromosomico`.
            activo, poder_nuevo, mutacion_positiva = evaluar_poder_cromosomico(
                # Completa los argumentos de la llamada a `evaluar_poder_cromosomico`.
                numero, padre.cromosomas, madre.cromosomas, genoma_hijo
            # Cierra la llamada a `evaluar_poder_cromosomico`.
            # Cierra la llamada a `evaluar_poder_cromosomico`.
            )
            # Evalúa `activo` y ejecuta el bloque si resulta verdadero.
            if activo:
                # Llama a `self.poderes_activos.add` para incorporar un elemento a un conjunto.
                self.poderes_activos.add(numero)
                # Guarda en `detalle` el resultado de `' (poder nuevo, 3%)' if poder_nuevo else ''`.
                detalle = ' (poder nuevo, 3%)' if poder_nuevo else ''
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Llama a `self.poderes_naturales.append` para añadir un elemento a una lista.
                self.poderes_naturales.append(
                    # Completa los argumentos de la llamada a `self.poderes_naturales.append`.
                    f'Cromosoma {numero}: '
                    # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
                    f'{obtener_nombre_poder(numero, self.sexo_cromosomico)}'
                    # Completa los argumentos de la llamada a `self.poderes_naturales.append`.
                    f'{detalle}'
                # Cierra la llamada a `self.poderes_naturales.append`.
                # Cierra la llamada a `self.poderes_naturales.append`.
                )
            # Evalúa `mutacion_positiva` y ejecuta el bloque si resulta verdadero.
            if mutacion_positiva:
                # Llama a `pod_muts.append` para añadir un elemento a una lista.
                pod_muts.append(
                    # Completa los argumentos de la llamada a `pod_muts.append`.
                    f"Mutación positiva del cromosoma {numero}"
                # Cierra la llamada a `pod_muts.append`.
                # Cierra la llamada a `pod_muts.append`.
                )
        # Llama a `self.poderes_naturales.append` para añadir un elemento a una lista.
        self.poderes_naturales.append(
            # Completa los argumentos de la llamada a `self.poderes_naturales.append`.
            f'Cromosoma 23: '
            # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
            f'{obtener_nombre_poder(23, self.genero)}'
        # Cierra la llamada a `self.poderes_naturales.append`.
        # Cierra la llamada a `self.poderes_naturales.append`.
        )
        # Inicializa el atributo `cromosomas` con una colección construida a partir de los elementos que cumplen su condición.
        self.cromosomas = {
            # Define el dato `i` y su valor o anotación `: {`.
            # Añade este elemento a la estructura de datos `self.cromosomas`.
            i: {
                # Registra `'genes'` junto con el valor asociado a esa clave en `self.cromosomas`.
                'genes': genoma_hijo[i],
                # Registra `'poder'` junto con el valor asociado a esa clave en `self.cromosomas`.
                'poder': (
                    # Ejecuta `int` con los valores indicados y obtiene su resultado.
                    int(i in self.poderes_activos)
                    # Evalúa `i < 23` y ejecuta el bloque si resulta verdadero.
                    if i < 23
                    # Ejecuta `int` con los valores indicados y obtiene su resultado.
                    else int(self.genero == 'M')
                # Añade este elemento a la estructura de datos `self.cromosomas`.
                ),
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            }
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Recorre `range(1, 24)` y asigna cada elemento a `i`.
            for i in range(1, 24)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Inicializa el atributo `genotipo_biologico` con el resultado de llamar a `heredar_genotipo_biologico`.
        self.genotipo_biologico = heredar_genotipo_biologico(
            # Completa los argumentos de la llamada a `heredar_genotipo_biologico`.
            self.sexo_cromosomico, padre.genotipo_biologico,
            # Completa los argumentos de la llamada a `heredar_genotipo_biologico`.
            madre.genotipo_biologico,
            # Ejecuta `obtener_ancestria_paises` con los valores indicados y obtiene su resultado.
            self.pais, obtener_ancestria_paises(self)
        # Cierra la llamada a `heredar_genotipo_biologico`.
        # Cierra la llamada a `heredar_genotipo_biologico`.
        )
        # Guarda en `(self.rasgos_biologicos, poderes_biologicos)` el resultado de llamar a `evaluar_rasgos_biologicos`.
        self.rasgos_biologicos, poderes_biologicos = evaluar_rasgos_biologicos(
            # Completa los argumentos de la llamada a `evaluar_rasgos_biologicos`.
            self.sexo_cromosomico, self.genotipo_biologico
        # Cierra la llamada a `evaluar_rasgos_biologicos`.
        # Cierra la llamada a `evaluar_rasgos_biologicos`.
        )
        # Inicializa el atributo `adicciones` con el resultado de llamar a `generar_adicciones`.
        self.adicciones = generar_adicciones((
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            getattr(padre, 'adicciones', ()),
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            getattr(madre, 'adicciones', ()),
        # Completa los argumentos de la llamada a `generar_adicciones`.
        ))
        # Inicializa el atributo `nino_de_oro` con el resultado de `self.generacion >= 3 and pedigree_espanol_completo(self)`.
        self.nino_de_oro = (
            # Ejecuta `pedigree_espanol_completo` con los valores indicados y obtiene su resultado.
            self.generacion >= 3 and pedigree_espanol_completo(self)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Inicializa el atributo `condiciones_salud` con el resultado de llamar a `generar_condiciones_salud`.
        self.condiciones_salud = generar_condiciones_salud((
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            getattr(padre, 'condiciones_salud', ()),
            # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
            getattr(madre, 'condiciones_salud', ()),
        # Completa los argumentos de la llamada a `generar_condiciones_salud`.
        ))
        # Llama a `self.mutaciones.extend` para añadir varios elementos a una lista.
        self.mutaciones.extend(self.rasgos_biologicos)
        # Inicializa el atributo `poderes_mutantes` con una lista con los elementos indicados.
        self.poderes_mutantes = [*pod_muts, *poderes_biologicos]
        # Evalúa `self.nino_de_oro` y ejecuta el bloque si resulta verdadero.
        if self.nino_de_oro:
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Llama a `self.poderes_mutantes.append` para añadir un elemento a una lista.
            self.poderes_mutantes.append('Golden baby')
        # Inicializa el atributo `variantes` con un diccionario con las entradas indicadas.
        self.variantes = {'neurovariantes': [], 'ludopathy': False, 'diabetes': None, 'dioptria': None, 'gafas': False, 'omnisciencia': False}
        # Inicializa el atributo `personalidades` con una lista vacía.
        self.personalidades = []
        # Ejecuta `self._registrar_tid` con los valores indicados y obtiene su resultado.
        self._registrar_tid()
        # Evalúa `es_primer_hijo_especial` y ejecuta el bloque si resulta verdadero.
        if es_primer_hijo_especial:
            # Ejecuta `self._aplicar_singularidad` con los valores indicados y obtiene su resultado.
            self._aplicar_singularidad()

    # Aplica `@property` a la definición que aparece a continuación.
    @property
    # Declara la función `puede_reproducirse` y comienza su definición.
    def puede_reproducirse(self):
        """Indica si el personaje participa en la reproducción binaria del motor."""
        # Devuelve `(` como resultado de la función.
        return (
            # Añade este elemento a la estructura de datos `actual`.
            self.genero in {'M', 'F'}
            # Completa la expresión con `and not self.es_intersexual` para calcular el valor que necesita la instrucción.
            and not self.es_intersexual
            # Completa la expresión con `and not self.cambio_genero_simulado` para calcular el valor que necesita la instrucción.
            and not self.cambio_genero_simulado
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )

    # Declara la función `_actualizar_genero_por_condiciones` y comienza su definición.
    def _actualizar_genero_por_condiciones(self):
        """Aplica las reglas ficticias de intersexualidad y cambio infrecuente."""
        # Guarda en `(self.genero, self.es_intersexual, self.cambio_genero_simulado)` el resultado de llamar a `aplicar_reglas_genero_simulado`.
        (
            # Añade este elemento a la estructura de datos `(self.genero, self.es_intersexual, self.cambio_genero_simulado)`.
            self.genero,
            # Añade este elemento a la estructura de datos `(self.genero, self.es_intersexual, self.cambio_genero_simulado)`.
            self.es_intersexual,
            # Añade este elemento a la estructura de datos `(self.genero, self.es_intersexual, self.cambio_genero_simulado)`.
            self.cambio_genero_simulado,
        # Ejecuta `aplicar_reglas_genero_simulado` con los valores indicados y obtiene su resultado.
        ) = aplicar_reglas_genero_simulado(
            # Completa los argumentos de la llamada a `aplicar_reglas_genero_simulado`.
            self.genero, (*self.sindromes, *self.mutaciones)
        # Cierra la llamada a `aplicar_reglas_genero_simulado`.
        # Cierra la llamada a `aplicar_reglas_genero_simulado`.
        )
        # Evalúa `getattr(self, 'poderes_naturales', None)` y ejecuta el bloque si resulta verdadero.
        if getattr(self, 'poderes_naturales', None):
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Inicializa el atributo `poderes_naturales[-1]` con el resultado de `f'Cromosoma 23: {obtener_nombre_poder(23, self.genero)}'`.
            self.poderes_naturales[-1] = (
                # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
                f'Cromosoma 23: {obtener_nombre_poder(23, self.genero)}'
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )
        # Evalúa `getattr(self, 'cromosomas', None) and 23 in self.cromosomas` y ejecuta el bloque si resulta verdadero.
        if getattr(self, 'cromosomas', None) and 23 in self.cromosomas:
            # Inicializa el atributo `cromosomas[23]['poder']` con el resultado de llamar a `int`.
            self.cromosomas[23]['poder'] = int(self.genero == 'M')

    # Declara la función `_registrar_tid` y comienza su definición.
    def _registrar_tid(self):
        """Añade el TID ficticio y sus poderes alternativos al personaje."""
        # Guarda en `(tid, poder)` el resultado de llamar a `determinar_tid`.
        tid, poder = determinar_tid()
        # Evalúa `not tid` y ejecuta el bloque si resulta verdadero.
        if not tid:
            # Devuelve `None` como resultado de la función.
            return
        # Llama a `self.mutaciones.append` para añadir un elemento a una lista.
        self.mutaciones.append(tid)
        # Llama a `self.poderes_mutantes.append` para añadir un elemento a una lista.
        self.poderes_mutantes.append(poder)
        # Inicializa el atributo `personalidades` con el resultado de llamar a `generar_personalidades_tid`.
        self.personalidades = generar_personalidades_tid(
            # Completa los argumentos de la llamada a `generar_personalidades_tid`.
            self.poderes_activos, self.genero
        # Cierra la llamada a `generar_personalidades_tid`.
        # Cierra la llamada a `generar_personalidades_tid`.
        )

    # Declara la función `_aplicar_singularidad` y comienza su definición.
    def _aplicar_singularidad(self):
        """Da al primer hijo de una entidad especial todos los poderes sin efectos negativos."""
        # Inicializa el atributo `es_singularidad` con el valor fijo `True`.
        self.es_singularidad = True
        # Inicializa el atributo `es_inmortal` con el valor fijo `True`.
        self.es_inmortal = True
        # Inicializa el atributo `rasgos_especiales` con una lista con los elementos indicados.
        self.rasgos_especiales = ['Singularidad', 'Inmortalidad']
        # Inicializa el atributo `sindromes` con una lista vacía.
        self.sindromes = []
        # Inicializa el atributo `mutaciones` con una lista vacía.
        self.mutaciones = []
        # Inicializa el atributo `rasgos_biologicos` con una lista vacía.
        self.rasgos_biologicos = []
        # Inicializa el atributo `adicciones` con una lista vacía.
        self.adicciones = []
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Inicializa el atributo `condiciones_salud` con una lista vacía.
        self.condiciones_salud = []
        # Inicializa el atributo `personalidades` con una lista vacía.
        self.personalidades = []
        # Inicializa el atributo `genotipo_biologico` con una colección construida a partir de los elementos que cumplen su condición.
        self.genotipo_biologico = {
            # Define el dato `nombre` y su valor o anotación `: 0 for nombre in self.genotipo_biologico`.
            # Completa la expresión con `nombre: 0 for nombre in self.genotipo_biologico` para calcular el valor que necesita la instrucción.
            nombre: 0 for nombre in self.genotipo_biologico
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Ejecuta `self._activar_todos_los_cromosomas` con los valores indicados y obtiene su resultado.
        self._activar_todos_los_cromosomas()
        # Inicializa el atributo `poderes_mutantes` con el resultado de llamar a `sorted`.
        self.poderes_mutantes = sorted(
            # Completa los argumentos de la llamada a `sorted`.
            PODERES_MUTANTES_CONOCIDOS | {'Singularidad', 'Inmortalidad'}
        # Cierra la llamada a `sorted`.
        # Cierra la llamada a `sorted`.
        )

    # Declara la función `_activar_todos_los_cromosomas` y comienza su definición.
    def _activar_todos_los_cromosomas(self):
        """Activa los poderes genéticos cromosómicos del personaje."""
        # Inicializa el atributo `cromosomas` con una colección construida a partir de los elementos que cumplen su condición.
        self.cromosomas = {
            # Define el dato `numero` y su valor o anotación `: {`.
            # Añade este elemento a la estructura de datos `self.cromosomas`.
            numero: {
                # Registra `'genes'` junto con el valor asociado a esa clave en `self.cromosomas`.
                'genes': 'AB',
                # Registra `'poder'` junto con el valor asociado a esa clave en `self.cromosomas`.
                'poder': 1 if numero <= 22 else self.cromosomas[numero]['poder'],
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            }
            # Recorre `range(1, 24)` y asigna cada elemento a `numero`.
            for numero in range(1, 24)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Inicializa el atributo `poderes_activos` con el resultado de llamar a `set`.
        self.poderes_activos = set(range(1, 23))
        # Inicializa el atributo `poderes_naturales` con una colección construida a partir de los elementos que cumplen su condición.
        self.poderes_naturales = [
            # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
            f'Cromosoma {numero}: {obtener_nombre_poder(numero, self.genero)}'
            # Recorre `range(1, 23)` y asigna cada elemento a `numero`.
            for numero in range(1, 23)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"

    # Declara la función `aplicar_rol_nacimiento_multiple` y comienza su definición.
    def aplicar_rol_nacimiento_multiple(self, rol, entidad_progenitora=None):
        """Aplica las habilidades especiales asignadas a una camada excepcional."""
        # Inicializa el atributo `rol_nacimiento_multiple` con el resultado de `rol`.
        self.rol_nacimiento_multiple = rol
        # Evalúa `rol == 'Singularidad'` y ejecuta el bloque si resulta verdadero.
        if rol == 'Singularidad':
            # Ejecuta `self._aplicar_singularidad` con los valores indicados y obtiene su resultado.
            self._aplicar_singularidad()
        # Evalúa `rol == 'Arcángel'` si las condiciones anteriores fueron falsas.
        elif rol == 'Arcángel':
            # Inicializa el atributo `rasgos_especiales` con una lista con los elementos indicados.
            self.rasgos_especiales = ['Arcángel']
            # Ejecuta `self._activar_todos_los_cromosomas` con los valores indicados y obtiene su resultado.
            self._activar_todos_los_cromosomas()
            # Inicializa el atributo `poderes_mutantes` con el resultado de llamar a `sorted`.
            self.poderes_mutantes = sorted(
                # Completa los argumentos de la llamada a `sorted`.
                {*self.poderes_mutantes, 'Arcángel'}
            # Cierra la llamada a `sorted`.
            # Cierra la llamada a `sorted`.
            )
        # Evalúa `rol == 'Rey Divino Infernal'` si las condiciones anteriores fueron falsas.
        elif rol == 'Rey Divino Infernal':
            # Inicializa el atributo `rasgos_especiales` con una lista con los elementos indicados.
            self.rasgos_especiales = ['Rey Divino Infernal']
            # Ejecuta `self._activar_todos_los_cromosomas` con los valores indicados y obtiene su resultado.
            self._activar_todos_los_cromosomas()
            # Inicializa el atributo `poderes_mutantes` con el resultado de llamar a `sorted`.
            self.poderes_mutantes = sorted(
                # Completa los argumentos de la llamada a `sorted`.
                TODOS_LOS_PODERES
                # Completa los argumentos de la llamada a `sorted`.
                | {'Rey Divino Infernal', 'Nulificación de cromosomas'}
            # Cierra la llamada a `sorted`.
            # Cierra la llamada a `sorted`.
            )
            # Evalúa `entidad_progenitora == 'DIOS'` y ejecuta el bloque si resulta verdadero.
            if entidad_progenitora == 'DIOS':
                # Llama a `self.poderes_mutantes.extend` para añadir varios elementos a una lista.
                self.poderes_mutantes.extend(('Cristo', 'Convertir agua en vino'))
                # Inicializa el atributo `adicciones` con el resultado de llamar a `sorted`.
                self.adicciones = sorted({*self.adicciones, 'alcohol'})

    # Declara la función `_generar_nombre` y comienza su definición.
    def _generar_nombre(self):
        """Selecciona un nombre del banco precalculado para región y género."""
        # Guarda en `region` el resultado de llamar a `REGION_POR_PAIS.get`.
        region = REGION_POR_PAIS.get(self.pais, 'Europe')
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `nombres` el resultado de llamar a `_obtener_nombres_disponibles`.
        nombres = _obtener_nombres_disponibles(region, self.genero)
        # Guarda en `nombre_pila` el resultado de llamar a `random.choice`.
        nombre_pila = random.choice(nombres)
        # Devuelve `f"{nombre_pila} {self.apellidos}"` como resultado de la función.
        return f"{nombre_pila} {self.apellidos}"

    # Aplica `@property` a la definición que aparece a continuación.
    @property
    # Declara la función `apellidos` y comienza su definición.
    def apellidos(self):
        """Une los apellidos existentes sin introducir separadores vacíos."""
        # Devuelve `' '.join(` como resultado de la función.
        return ' '.join(
            # Completa los argumentos de la llamada a `' '.join`.
            apellido for apellido in (self.apellido_paterno, self.apellido_materno)
            # Evalúa `apellido` y ejecuta el bloque si resulta verdadero.
            if apellido
        # Cierra la llamada a `' '.join`.
        # Cierra la llamada a `' '.join`.
        )

    # Aplica `@property` a la definición que aparece a continuación.
    @property
    # Declara la función `nombre_visible` y comienza su definición.
    def nombre_visible(self):
        """Devuelve el nombre completo y, si corresponde, su apodo personalizado."""
        # Guarda en `nombre_completo` el resultado de `self.nombre`.
        nombre_completo = self.nombre
        # Guarda en `tokens_nombre` el resultado de llamar a `tuple`.
        tokens_nombre = tuple(
            # Ejecuta `clave_normalizada_nombre` con los valores indicados y obtiene su resultado.
            clave_normalizada_nombre(token) for token in nombre_completo.split()
        # Cierra la llamada a `tuple`.
        # Cierra la llamada a `tuple`.
        )
        # Guarda en `tokens_apellidos` el resultado de llamar a `tuple`.
        tokens_apellidos = tuple(
            # Ejecuta `clave_normalizada_nombre` con los valores indicados y obtiene su resultado.
            clave_normalizada_nombre(token) for token in self.apellidos.split()
        # Cierra la llamada a `tuple`.
        # Cierra la llamada a `tuple`.
        )
        # Inicia una condición que continúa en las líneas siguientes.
        # Inicia una condición que continúa en las líneas siguientes.
        if (
            # Comprueba este criterio de la condición de control: `tokens_apellidos`.
            tokens_apellidos
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Completa la condición de control con `and tokens_nombre[-len(tokens_apellidos):] != tokens_apellidos`.
            # Añade este criterio a la condición de control: `and tokens_nombre[-len(tokens_apellidos):] != tokens_apellidos`.
            and tokens_nombre[-len(tokens_apellidos):] != tokens_apellidos
        # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
        ):
            # Guarda en `nombre_completo` el resultado de llamar a `f'{nombre_completo} {self.apellidos}'.strip`.
            nombre_completo = f'{nombre_completo} {self.apellidos}'.strip()
        # Devuelve `(` como resultado de la función.
        return (
            # Completa la expresión con `f'{nombre_completo}, {self.apodo}'` para calcular el valor que necesita la instrucción.
            f'{nombre_completo}, {self.apodo}'
            # Evalúa `self.apodo else nombre_completo` y ejecuta el bloque si resulta verdadero.
            if self.apodo else nombre_completo
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )

    # Declara la función `reproducir` y comienza su definición.
    def reproducir(
        # Declara el parámetro `self` que recibirá la función.
        self, pareja, *, generacion=None, probabilidad_adicional=0.0
    # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
    ):
        """Crea un descendiente y asigna los papeles parentales según el género."""
        # Evalúa `not self.puede_reproducirse or not pareja.puede_reproducirse` y ejecuta el bloque si resulta verdadero.
        if not self.puede_reproducirse or not pareja.puede_reproducirse:
            # Lanza `ValueError(` para comunicar el error.
            raise ValueError(
                # Completa los argumentos de la llamada a `ValueError`.
                'Los personajes sin capacidad reproductiva no pueden tener '
                # Completa los argumentos de la llamada a `ValueError`.
                'descendencia en esta simulación.'
            # Cierra la llamada a `ValueError`.
            # Cierra la llamada a `ValueError`.
            )
        # Evalúa `self.genero == pareja.genero` y ejecuta el bloque si resulta verdadero.
        if self.genero == pareja.genero:
            # Lanza `ValueError("No se pueden reproducir personajes del mismo género.")` para comunicar el error.
            raise ValueError("No se pueden reproducir personajes del mismo género.")
        
        # Guarda en `padre` el resultado de `self if self.genero == 'M' else pareja`.
        padre = self if self.genero == 'M' else pareja
        # Guarda en `madre` el resultado de `self if self.genero == 'F' else pareja`.
        madre = self if self.genero == 'F' else pareja
        
        # Devuelve `Personaje(` como resultado de la función.
        return Personaje(
            # Completa los argumentos de la llamada a `Personaje`.
            padre=padre, madre=madre, generacion=generacion,
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Completa los argumentos de la llamada a `Personaje`.
            probabilidad_adicional=probabilidad_adicional
        # Cierra la llamada a `Personaje`.
        # Cierra la llamada a `Personaje`.
        )

    # Declara la función `mostrar_ficha` y comienza su definición.
    def mostrar_ficha(self):
        """Imprime los rasgos principales del personaje en la terminal."""
        # Llama a `print` para mostrar información en la salida.
        print(f"\n--- FICHA: {self.nombre_visible} (ID: {self.id}) ---")
        # Llama a `print` para mostrar información en la salida.
        print(
            # Completa los argumentos de la llamada a `print`.
            f"Género: {self.genero_visible} | Edad: {self.edad} | "
            # Ejecuta `formatear_pais` con los valores indicados y obtiene su resultado.
            f"País: {formatear_pais(self.pais)}"
        # Cierra la llamada a `print`.
        # Cierra la llamada a `print`.
        )
        # Llama a `print` para mostrar información en la salida.
        print(f"Lugar de nacimiento: {self.localidad_nacimiento}")
        # Llama a `print` para mostrar información en la salida.
        print(
            # Completa los argumentos de la llamada a `print`.
            "Capacidad reproductiva: "
            # Completa los argumentos de la llamada a `print`.
            f"{'Sí' if self.puede_reproducirse else 'No'}"
        # Cierra la llamada a `print`.
        # Cierra la llamada a `print`.
        )
        # Llama a `print` para mostrar información en la salida.
        print(f"Sangre: {self.sangre['grupo']}({self.sangre['rh']})")
        # Llama a `print` para mostrar información en la salida.
        print(f"Fenotipo: Pelo {self.fenotipo['pelo']} | Piel {self.fenotipo['piel']} | Ojos {self.fenotipo['ojos']}")
        # Llama a `print` para mostrar información en la salida.
        print(f"Poderes Activos ({len(self.poderes_activos)}):")
        # Recorre `self.poderes_naturales` y asigna cada elemento a `p`.
        for p in self.poderes_naturales:
            # Llama a `print` para mostrar información en la salida.
            print(f"  * {p}")
        # Evalúa `self.entidad_especial` y ejecuta el bloque si resulta verdadero.
        if self.entidad_especial:
            # Llama a `print` para mostrar información en la salida.
            print(f"Entidad especial: {self.entidad_especial}")
        # Evalúa `self.rasgos_especiales` y ejecuta el bloque si resulta verdadero.
        if self.rasgos_especiales:
            # Llama a `print` para mostrar información en la salida.
            print(f"Rasgos especiales: {', '.join(self.rasgos_especiales)}")
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `self.es_inmortal` y ejecuta el bloque si resulta verdadero.
        if self.es_inmortal:
            # Llama a `print` para mostrar información en la salida.
            print("Inmortal: Sí")
        # Evalúa `self.adicciones` y ejecuta el bloque si resulta verdadero.
        if self.adicciones:
            # Llama a `print` para mostrar información en la salida.
            print(
                # Completa los argumentos de la llamada a `print`.
                "Conductas/adicciones simuladas (no diagnóstico): "
                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                f"{', '.join(self.adicciones)}"
            # Cierra la llamada a `print`.
            # Cierra la llamada a `print`.
            )
        # Evalúa `self.condiciones_salud` y ejecuta el bloque si resulta verdadero.
        if self.condiciones_salud:
            # Llama a `print` para mostrar información en la salida.
            print(
                # Completa los argumentos de la llamada a `print`.
                "Condiciones de salud simuladas (no diagnóstico): "
                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                f"{', '.join(self.condiciones_salud)}"
            # Cierra la llamada a `print`.
            # Cierra la llamada a `print`.
            )
        # Recorre `self.personalidades` y asigna cada elemento a `personalidad`.
        for personalidad in self.personalidades:
            # Llama a `print` para mostrar información en la salida.
            print(
                # Completa los argumentos de la llamada a `print`.
                f"{personalidad['nombre']} "
                # Completa los argumentos de la llamada a `print`.
                f"(género simulado: {personalidad['genero_simulado']}): "
                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                f"{', '.join(personalidad['poderes']) or 'Sin poderes'}"
            # Cierra la llamada a `print`.
            # Cierra la llamada a `print`.
            )
        # Evalúa `self.poderes_mutantes` y ejecuta el bloque si resulta verdadero.
        if self.poderes_mutantes:
            # Llama a `print` para mostrar información en la salida.
            print(f"Poderes Mutantes Despiertos: {', '.join(self.poderes_mutantes)}")
        # Evalúa `self.mutaciones` y ejecuta el bloque si resulta verdadero.
        if self.mutaciones:
            # Llama a `print` para mostrar información en la salida.
            print(f"Mutaciones/Síndromes: {', '.join(self.mutaciones)}")

    # Aplica `@property` a la definición que aparece a continuación.
    @property
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Declara la función `genero_visible` y comienza su definición.
    def genero_visible(self):
        """Traduce el código interno a una etiqueta legible."""
        # Devuelve `{` como resultado de la función.
        return {
            # Registra `'M'` junto con el valor asociado a esa clave en `el catálogo`.
            'M': 'Masculino',
            # Registra `'F'` junto con el valor asociado a esa clave en `el catálogo`.
            'F': 'Femenino',
            # Registra `'N'` junto con el valor asociado a esa clave en `el catálogo`.
            'N': 'Neutro (intersexual)',
        # Añade este elemento a la estructura de datos `actual`.
        }[self.genero]        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
