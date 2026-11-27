"""Reglas, catálogos y flujo interactivo de la simulación Eden Infinity."""

import random
import string
import unicodedata
from functools import lru_cache
from datetime import date, datetime, timedelta
from datetime import time as hora
from openpyxl import Workbook
from exportador_excel import (
    agregar_hoja_tabla,
    guardar_libro_unico,
)

# Tablas de control para los identificadores sintéticos con dígito de verificación.
_LETRAS_DNI = "TRWAGMYFPDXBNJZSQVHLCKE"
_VERHOEFF_D = (
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (1, 2, 3, 4, 0, 6, 7, 8, 9, 5),
    (2, 3, 4, 0, 1, 7, 8, 9, 5, 6),
    (3, 4, 0, 1, 2, 8, 9, 5, 6, 7),
    (4, 0, 1, 2, 3, 9, 5, 6, 7, 8),
    (5, 9, 8, 7, 6, 0, 4, 3, 2, 1),
    (6, 5, 9, 8, 7, 1, 0, 4, 3, 2),
    (7, 6, 5, 9, 8, 2, 1, 0, 4, 3),
    (8, 7, 6, 5, 9, 3, 2, 1, 0, 4),
    (9, 8, 7, 6, 5, 4, 3, 2, 1, 0),
)
_VERHOEFF_P = (
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (1, 5, 7, 6, 2, 8, 3, 0, 9, 4),
    (5, 8, 0, 3, 7, 9, 6, 1, 4, 2),
    (8, 9, 1, 6, 0, 4, 3, 5, 2, 7),
    (9, 4, 5, 3, 1, 2, 6, 8, 7, 0),
    (4, 2, 8, 6, 5, 7, 3, 9, 0, 1),
    (2, 7, 9, 3, 8, 0, 6, 4, 1, 5),
    (7, 0, 4, 6, 9, 1, 3, 2, 5, 8),
)

# Catálogo de países y regiones con documentos genéricos, siempre ficticios.
_PAISES_DOCUMENTO_NACIONAL = set("""
AD AL AT AX BA BE BG BY CH CY CZ DE DK EE ES FI FO FR GB GG GI GR HR HU
IE IM IS IT JE LI LT LU LV MC MD ME MK MT NL NO PL PT RO RS RU SE SI SJ
SK SM UA VA
AO BF BI BJ BW CD CF CG CI CM CV DJ DZ EG EH ER ET GA GH GM GN GQ GW
KE KM LR LS LY MA MG ML MR MU MW MZ NA NE NG RW SC SD SL SN SO SS ST
SZ TD TG TN TZ UG ZA ZM ZW
AE AF AM AZ BD BH BN CN GE ID IL IQ IR JO KG KH KP KR KW KZ LA LB LK
MM MN MV MY NP OM PH PK PS QA SA SG SY TH TJ TL TM TW UZ VN YE
AG AI AN AR AW BB BL BO BQ BS BZ CL CO CR CU CW DM DO EC FK GD GF GP
GT GY HN HT JM KN KY LC MF MQ MS MX NI PA PE PR PY SR SV SX TC TT UY
VC VE VG VI
AS AU CK FJ FM GU KI MH MP NC NF NR NU NZ PF PG PW SB TK TO TV VU WF WS
""".split())
_TIPO_DOCUMENTO_POR_PAIS = {
    pais: "Documento nacional de identidad sintético"
    for pais in _PAISES_DOCUMENTO_NACIONAL
}
_TIPO_DOCUMENTO_POR_PAIS.update({
    "US": "Documento estatal de identidad estadounidense sintético",
    "GB": "Pasaporte británico sintético",
    "AU": "Pasaporte australiano sintético",
    "AD": "DNI andorrano sintético",
    "FI": "Documento de identidad finlandés sintético",
    "MA": "Tarjeta nacional de identidad marroquí sintética",
    "CN": "Documento de identidad de residente chino sintético",
    "KP": "Documento de identidad norcoreano sintético",
    "RU": "Pasaporte interno ruso sintético",
})

MENSAJE_CIERRE_FICHA = (
    "🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬",
    "Has creado una aberración genética: saco de cromosomas a medio cocer.",
    "🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬",
)


def _generar_dni_espanol(rng):
    numero = rng.randrange(100_000_000)
    digitos = f"{numero:08d}"
    return "DNI español sintético", f"{digitos}{_LETRAS_DNI[numero % 23]}"


def _es_verhoeff_valido(numero):
    estado = 0
    for indice, digito in enumerate(reversed(numero)):
        estado = _VERHOEFF_D[estado][_VERHOEFF_P[indice % 8][int(digito)]]
    return estado == 0


def _generar_aadhaar_indio(rng):
    primeros = str(rng.randrange(20_000_000_000, 100_000_000_000))
    for verificador in range(10):
        candidato = f"{primeros}{verificador}"
        if _es_verhoeff_valido(candidato):
            return "Aadhaar indio sintético", candidato
    raise RuntimeError("No se pudo calcular el dígito de control Verhoeff.")


def _generar_cpf_brasileno(rng):
    digitos = [rng.randrange(10) for _ in range(9)]
    while len(set(digitos)) == 1:
        digitos = [rng.randrange(10) for _ in range(9)]

    for cantidad in (9, 10):
        suma = sum(
            digito * peso
            for digito, peso in zip(digitos, range(cantidad + 1, 1, -1))
        )
        resto = suma % 11
        digitos.append(0 if resto < 2 else 11 - resto)

    valor = "".join(map(str, digitos))
    return "CPF brasileño sintético", f"{valor[:3]}.{valor[3:6]}.{valor[6:9]}-{valor[9:]}"


def _generar_rut_chileno(rng):
    numero = rng.randrange(1_000_000, 100_000_000)
    suma = sum(
        int(digito) * peso
        for digito, peso in zip(str(numero)[::-1], (2, 3, 4, 5, 6, 7) * 2)
    )
    verificador = 11 - suma % 11
    letra = "0" if verificador == 11 else "K" if verificador == 10 else str(verificador)
    return "RUT chileno sintético", f"{numero}-{letra}"


def _generar_nif_portugues(rng):
    primeros = [rng.randrange(10) for _ in range(8)]
    suma = sum(digito * peso for digito, peso in zip(primeros, range(9, 1, -1)))
    verificador = (11 - suma % 11) % 11
    digitos = "".join(map(str, (*primeros, verificador if verificador < 10 else 0)))
    return "NIF portugués sintético", digitos


def _generar_bsn_neerlandes(rng):
    while True:
        primeros = [rng.randrange(10) for _ in range(8)]
        if primeros[0] == 0:
            continue
        suma = sum(digito * peso for digito, peso in zip(primeros, range(9, 1, -1)))
        verificador = (-suma) % 11
        if verificador < 10:
            digitos = "".join(map(str, (*primeros, verificador)))
            return "BSN neerlandés sintético", digitos


def _generar_sin_canadiense(rng):
    primeros = [rng.randrange(10) for _ in range(8)]
    suma = 0
    for indice, digito in enumerate(primeros):
        valor = digito * 2 if indice % 2 == 1 else digito
        suma += valor - 9 if valor > 9 else valor
    verificador = (-suma) % 10
    digitos = "".join(map(str, (*primeros, verificador)))
    return "SIN canadiense sintético", digitos


def _generar_my_number_japones(rng):
    primeros = [rng.randrange(10) for _ in range(11)]
    suma = sum(
        digito * peso
        for digito, peso in zip(reversed(primeros), (2, 3, 4, 5, 6, 7) * 2)
    )
    resto = suma % 11
    verificador = 0 if resto < 2 else 11 - resto
    digitos = "".join(map(str, (*primeros, verificador)))
    return "My Number japonés sintético", digitos


def _generar_tckn_turco(rng):
    digitos = [rng.randrange(1, 10), *(rng.randrange(10) for _ in range(8))]
    decimo = (sum(digitos[::2]) * 7 - sum(digitos[1::2])) % 10
    digitos.append(decimo)
    digitos.append(sum(digitos) % 10)
    return "TCKN turco sintético", "".join(map(str, digitos))


def _generar_identificador_sintetico(rng, tipo):
    hexadecimal = f"{rng.getrandbits(24):06X}"
    valor = int(hexadecimal, 16)
    orden_letras = list(string.ascii_uppercase)
    rng.shuffle(orden_letras)
    letra_1 = orden_letras[valor % 26]
    letra_2 = orden_letras[(valor // 26 + valor % 26) % 26]
    return tipo, f"{hexadecimal}{letra_1}{letra_2}"


def _generar_documento_sintetico(rng, pais, tipo):
    """Genera un marcador de prueba que no sigue el formato oficial del país."""
    return tipo, f"SIM-{pais}-{rng.getrandbits(32):08X}"


def generar_documento(pais, semilla=None):
    """Genera un identificador sintético; nunca representa una identidad real."""
    pais = pais.upper()
    if pais == "UK":
        pais = "GB"
    rng = random.Random(semilla)
    generadores = {
        "ES": _generar_dni_espanol,
        "BR": _generar_cpf_brasileno,
        "CL": _generar_rut_chileno,
        "PT": _generar_nif_portugues,
        "NL": _generar_bsn_neerlandes,
        "CA": _generar_sin_canadiense,
        "IN": _generar_aadhaar_indio,
        "JP": _generar_my_number_japones,
        "TR": _generar_tckn_turco,
    }

    if pais in {"ATL", "TER"}:
        return _generar_identificador_sintetico(
            rng, "Documento ficticio (hexadecimal)"
        )

    generar = generadores.get(pais)
    if generar:
        return generar(rng)
    tipo_documento = _TIPO_DOCUMENTO_POR_PAIS.get(pais)
    if tipo_documento:
        return _generar_documento_sintetico(rng, pais, tipo_documento)
    return _generar_identificador_sintetico(
        rng, "Identificador sintético (formato no oficial)"
    )


# Los códigos regionales son el catálogo central para validar y localizar países.
PAISES_POR_REGION = {'Africa': set('AO BF BI BJ BW CD CF CG CI CM CV DJ DZ EG EH ER ET GA GH GM GN GQ GW KE KM LR LS LY MA MG ML MR MU MW MZ NA NE NG RW SC SD SL SN SO SS ST SZ TD TG TN TZ UG ZA ZM ZW'.split()), 'Asia': set('AE AF AM AZ BD BH BN CN GE ID IL IN IQ IR JO JP KG KH KP KR KW KZ LA LB LK MM MN MV MY NP OM PH PK PS QA SA SG SY TH TJ TL TM TR TW UZ VN YE'.split()), 'Europe': set('AD AL AT AX BA BE BG BY CH CY CZ DE DK EE ES FI FO FR GB GG GI GR HR HU IE IM IS IT JE LI LT LU LV MC MD ME MK MT NL NO PL PT RO RS RU SE SI SJ SK SM UA VA'.split()), 'North America': set('BM BQ CA GL PM US'.split()), 'South America': set('AG AI AN AR AW BB BL BO BR BS BZ CL CO CR CU CW DM DO EC FK GD GF GP GT GY HN HT JM KN KY LC MF MQ MS MX NI PA PE PR PY SR SV SX TC TT UY VC VE VG VI'.split()), 'Oceania': set('AS AU CK FJ FM GU KI MH MP NC NF NR NU NZ PF PG PW SB TK TO TV VU WF WS'.split()), 'Fictional': {'ATL', 'TER'}}
TODOS_LOS_PAISES = set().union(*PAISES_POR_REGION.values())
# Este mapa evita recorrer todos los grupos cada vez que se consulta una región.
REGION_POR_PAIS = {
    pais: region
    for region, paises in PAISES_POR_REGION.items()
    for pais in paises
}
# Etiquetas legibles para mostrar los códigos de país en fichas e informes.
NOMBRES_PAISES = {
    'AD': 'Andorra', 'AE': 'Emiratos Árabes Unidos', 'AF': 'Afganistán',
    'AG': 'Antigua y Barbuda', 'AI': 'Anguila', 'AL': 'Albania',
    'AM': 'Armenia', 'AN': 'Antillas Neerlandesas', 'AO': 'Angola',
    'AR': 'Argentina', 'AS': 'Samoa Americana', 'AT': 'Austria',
    'AU': 'Australia', 'AW': 'Aruba', 'AX': 'Islas Åland',
    'AZ': 'Azerbaiyán', 'BA': 'Bosnia y Herzegovina', 'BB': 'Barbados',
    'BD': 'Bangladés', 'BE': 'Bélgica', 'BF': 'Burkina Faso',
    'BG': 'Bulgaria', 'BH': 'Baréin', 'BI': 'Burundi', 'BJ': 'Benín',
    'BL': 'San Bartolomé', 'BM': 'Bermudas', 'BN': 'Brunéi',
    'BO': 'Bolivia', 'BQ': 'Caribe neerlandés', 'BR': 'Brasil',
    'BS': 'Bahamas', 'BW': 'Botsuana', 'BY': 'Bielorrusia',
    'BZ': 'Belice', 'CA': 'Canadá',
    'CD': 'República Democrática del Congo',
    'CF': 'República Centroafricana', 'CG': 'Congo', 'CH': 'Suiza',
    'CI': 'Costa de Marfil', 'CK': 'Islas Cook', 'CL': 'Chile',
    'CM': 'Camerún', 'CN': 'China', 'CO': 'Colombia',
    'CR': 'Costa Rica', 'CU': 'Cuba', 'CV': 'Cabo Verde',
    'CW': 'Curazao', 'CY': 'Chipre', 'CZ': 'Chequia',
    'DE': 'Alemania', 'DJ': 'Yibuti', 'DK': 'Dinamarca',
    'DM': 'Dominica', 'DO': 'República Dominicana', 'DZ': 'Argelia',
    'EC': 'Ecuador', 'EE': 'Estonia', 'EG': 'Egipto',
    'EH': 'Sáhara Occidental', 'ER': 'Eritrea', 'ES': 'España',
    'ET': 'Etiopía', 'FI': 'Finlandia', 'FJ': 'Fiyi',
    'FK': 'Islas Malvinas', 'FM': 'Micronesia', 'FO': 'Islas Feroe',
    'FR': 'Francia', 'GA': 'Gabón', 'GB': 'Reino Unido',
    'GD': 'Granada', 'GE': 'Georgia', 'GF': 'Guayana Francesa',
    'GG': 'Guernesey', 'GH': 'Ghana', 'GI': 'Gibraltar',
    'GL': 'Groenlandia', 'GM': 'Gambia', 'GN': 'Guinea',
    'GP': 'Guadalupe', 'GQ': 'Guinea Ecuatorial', 'GR': 'Grecia',
    'GT': 'Guatemala', 'GU': 'Guam', 'GW': 'Guinea-Bisáu',
    'GY': 'Guyana', 'HN': 'Honduras', 'HR': 'Croacia',
    'HT': 'Haití', 'HU': 'Hungría', 'ID': 'Indonesia',
    'IE': 'Irlanda', 'IL': 'Israel', 'IM': 'Isla de Man',
    'IN': 'India', 'IQ': 'Irak', 'IR': 'Irán', 'IS': 'Islandia',
    'IT': 'Italia', 'JE': 'Jersey', 'JM': 'Jamaica',
    'JO': 'Jordania', 'JP': 'Japón', 'KE': 'Kenia',
    'KG': 'Kirguistán', 'KH': 'Camboya', 'KI': 'Kiribati',
    'KM': 'Comoras', 'KN': 'San Cristóbal y Nieves',
    'KP': 'Corea del Norte', 'KR': 'Corea del Sur', 'KW': 'Kuwait',
    'KY': 'Islas Caimán', 'KZ': 'Kazajistán', 'LA': 'Laos',
    'LB': 'Líbano', 'LC': 'Santa Lucía', 'LI': 'Liechtenstein',
    'LK': 'Sri Lanka', 'LR': 'Liberia', 'LS': 'Lesoto',
    'LT': 'Lituania', 'LU': 'Luxemburgo', 'LV': 'Letonia',
    'LY': 'Libia', 'MA': 'Marruecos', 'MC': 'Mónaco',
    'MD': 'Moldavia', 'ME': 'Montenegro', 'MF': 'San Martín',
    'MG': 'Madagascar', 'MH': 'Islas Marshall',
    'MK': 'Macedonia del Norte', 'ML': 'Malí',
    'MM': 'Myanmar (Birmania)', 'MN': 'Mongolia',
    'MP': 'Islas Marianas del Norte', 'MQ': 'Martinica',
    'MR': 'Mauritania', 'MS': 'Montserrat', 'MT': 'Malta',
    'MU': 'Mauricio', 'MV': 'Maldivas', 'MW': 'Malaui',
    'MX': 'México', 'MY': 'Malasia', 'MZ': 'Mozambique',
    'NA': 'Namibia', 'NC': 'Nueva Caledonia', 'NE': 'Níger',
    'NF': 'Isla Norfolk', 'NG': 'Nigeria', 'NI': 'Nicaragua',
    'NL': 'Países Bajos', 'NO': 'Noruega', 'NP': 'Nepal',
    'NR': 'Nauru', 'NU': 'Niue', 'NZ': 'Nueva Zelanda',
    'OM': 'Omán', 'PA': 'Panamá', 'PE': 'Perú',
    'PF': 'Polinesia Francesa', 'PG': 'Papúa Nueva Guinea',
    'PH': 'Filipinas', 'PK': 'Pakistán', 'PL': 'Polonia',
    'PM': 'San Pedro y Miquelón', 'PR': 'Puerto Rico',
    'PS': 'Territorios Palestinos', 'PT': 'Portugal',
    'PW': 'Palaos', 'PY': 'Paraguay', 'QA': 'Catar',
    'RO': 'Rumanía', 'RS': 'Serbia', 'RU': 'Rusia', 'RW': 'Ruanda',
    'SA': 'Arabia Saudí', 'SB': 'Islas Salomón', 'SC': 'Seychelles',
    'SD': 'Sudán', 'SE': 'Suecia', 'SG': 'Singapur',
    'SI': 'Eslovenia', 'SJ': 'Svalbard y Jan Mayen',
    'SK': 'Eslovaquia', 'SL': 'Sierra Leona', 'SM': 'San Marino',
    'SN': 'Senegal', 'SO': 'Somalia', 'SR': 'Surinam',
    'SS': 'Sudán del Sur', 'ST': 'Santo Tomé y Príncipe',
    'SV': 'El Salvador', 'SX': 'Sint Maarten', 'SY': 'Siria',
    'SZ': 'Esuatini', 'TC': 'Islas Turcas y Caicos', 'TD': 'Chad',
    'TG': 'Togo', 'TH': 'Tailandia', 'TJ': 'Tayikistán',
    'TK': 'Tokelau', 'TL': 'Timor-Leste', 'TM': 'Turkmenistán',
    'TN': 'Túnez', 'TO': 'Tonga', 'TR': 'Turquía',
    'TT': 'Trinidad y Tobago', 'TV': 'Tuvalu', 'TW': 'Taiwán',
    'TZ': 'Tanzania', 'UA': 'Ucrania', 'UG': 'Uganda',
    'US': 'Estados Unidos', 'UY': 'Uruguay', 'UZ': 'Uzbekistán',
    'VA': 'Ciudad del Vaticano', 'VC': 'San Vicente y las Granadinas',
    'VE': 'Venezuela', 'VG': 'Islas Vírgenes Británicas',
    'VI': 'Islas Vírgenes de EE. UU.', 'VN': 'Vietnam',
    'VU': 'Vanuatu', 'WF': 'Wallis y Futuna', 'WS': 'Samoa',
    'YE': 'Yemen', 'ZA': 'Sudáfrica', 'ZM': 'Zambia',
    'ZW': 'Zimbabue', 'ATL': 'Atlantis', 'TER': 'Terrícola',
}
NOMBRES_PAISES_ESPECIALES = {'ATL': 'Atlantis', 'TER': 'Terrícola'}
BANCO_NOMBRES_POR_REGION = {'Africa': {'M': 'Omgombo Ayo Kwame Amadou Kofi Moussa Chidi Olu Tendai Thabo Sipho Bongani Mandela Sefu Jelani Zuberi Abasi Bakari Baraka Dakarai Faraji Hasani Idris Jabari Kato Lekan Mandla Nnamdi Obi Rashidi Said Tau Udo Yared Zola Abebe Ade Alemayehu Bamidele Cheikh Demba Femi Gamba Ikenna Kagiso Luthando Mosi Olumide Sadio Taye Mohamed'.split(), 'F': 'Amara Amina Zuri Fatou Nia Adanna Aaliyah Abena Adaeze Aisha Akosua Alaba Anuli Ayana Bolanle Binta Chiamaka Dayo Ebele Efua Eshe Folami Hadiya Imani Jamila Khadija Lulu Makena Malaika Mirembe Nala Ngozi Nkechi Ona Safiya Sade Thandiwe Yewande Zalika Zawadi Abeni Deka Esinam Ifunanya Kesia Lerato Mbali Nandi Sibongile'.split(), 'N': 'Ayo Imani Lesedi Sasha Kaya Kehinde Leke Mosa Neo Tendai Tumi Zola'.split()}, 'Asia': {'M': 'Murasakibara Haruto Yuto Sota Ren Yuki Daiki Akira Hiroshi Takeshi Kenji Riku Kaito Minato Jin Haru Takumi Arjun Aarav Vihaan Ishaan Rohan Dev Kabir Aditya Rahul Sanjay Ananda Budi Dimas Eko Fajar Hendra Indra Joko Surya Wei Ming Jun Tao Chen Liang Jian Seojun Jiho Hyun Minho Taeyang Sang Francisco Paco Ace Donald Mickey Sergio José'.split(), 'F': 'Damai Mei Aiko Yuna Sakura Ananya Hana Sora Aoi Emi Keiko Yui Rin Mio Ayaka Nari Hyejin Minji Soyeon Jiwoo Seoyeon Priya Diya Anika Kavya Isha Aditi Saanvi Meera Lakshmi Nisha Ayu Citra Dewi Intan Kartika Lestari Putri Ratna Sari Thao Linh Mai Ngoc Ying Xia Lan Hui Ning Amaya Mina'.split(), 'N': 'Kai Ren Akira Noa Haruka Hikaru Jun Makoto Min Sora Yuki Yu'.split()}, 'Europe': {'M': 'Antonio Izan Daniel Peter Ethan Santiago Luca Matteo Giovanni Alessandro Enzo Nikolai Milan Lukas Felix Leon Oscar Hugo Gabriel Adrian Mateo Pablo Javier Diego Andres Rafael Tiago Joao Dimitri Andrei Stefan Marek Tomas Jan Kacper Bjorn Soren Magnus Oliver Arthur Louis Theo Hendrik Emil Rasmus Ivo Mihai Viktor Boris Aleksandar Kristian Marcos Marco Cristian'.split(), 'F': 'Sofia Mia Elena Lucia Freya Ines Giulia Francesca Alessia Chiara Isabella Valentina Martina Camila Carmen Irene Clara Alba Marina Laia Ainhoa Catalina Beatriz Leonor Matilde Anais Amelie Celine Margot Louise Chloe Astrid Greta Ingrid Linnea Katarina Zuzana Klara Anja Milena Nadia Tatiana Eliska Dagmar Ewa Maja Zofia Daphne Iris Theodora'.split(), 'N': 'Alex Noa Dani Andrea Ari Cleo Dominique Eden Luca Mika Sasha Teo'.split()}, 'North America': {'M': 'Anthony Noah James Liam Mason Logan Benjamin Elijah Lucas Maverick Jackson Aiden Carter Wyatt Grayson Owen Levi Caleb Isaac Ezra Miles Dylan Hunter Cooper Easton Asher Jaxon Connor Parker Austin Chase Derek Malik Xavier Andre Joaquin Emilio Rafael Tomas Diego Luis Mateo Thiago Ramon Carlos José Cruz Orion Phoenix River'.split(), 'F': 'Olivia Emma Maya Ava Harper Evelyn Abigail Emily Ella Scarlett Grace Chloe Zoey Riley Nora Lily Hannah Layla Ellie Paisley Violet Aurora Savannah Brooklyn Kennedy Skylar Madison Addison Aubrey Claire Naomi Gabriella Aaliyah Jade Amara Mackenzie Sierra Brianna Kiara Mckenna Dakota Sage Peyton Morgan Taylor Avery Quinn Reese Rowan Wren'.split(), 'N': 'Alex Jordan Taylor Noa Avery Cameron Casey Drew Jamie Morgan Parker Quinn'.split()}, 'South America': {'M': 'Santiago Mateo Thiago Joao Pedro Gabriel Davi Heitor Bernardo Lorenzo Enzo Miguel Arthur Theo Benicio Gael Ravi Nicolas Benjamin Samuel Lucas Martin Tomas Felipe Joaquin Agustin Facundo Lautaro Franco Bruno Emiliano Maximo Benjamim Caio Murilo Ruan Leandro Ronaldo Eder Cauã Yago Iker Cristobal Esteban Renato Jorge Manuel Luciano Dante Alonso'.split(), 'F': 'Valentina Camila Isabella Antonella Manuela Isabel Helena Alice Laura Luiza Heloisa Cecilia Luna Aurora Maite Martina Emilia Julieta Renata Bianca Agustina Florencia Catalina Josefina Abril Alma Pilar Milagros Aitana Mariana Daniela Gabriela Fernanda Bruna Leticia Yasmin Larissa Beatriz Vitória Eloá Isadora Manuella Rafaela Talita Noemi Paloma Clarice Catarina Iara Luz'.split(), 'N': 'Alex Dani Noa Ariel Cris Dara Gael Guadalupe Jaci Jules Ren Sol'.split()}, 'Oceania': {'M': 'Kai Manaia Tane Ariki Ari Wiremu Tama Rangi Tawhiri Nikau Koa Ihaia Matiu Rawiri Tui Hemi Tamauri Anaru Hoani Pita Niko Jone Sione Tevita Leka Semisi Manu Iosefa Fetu Malakai Afa Peni Viliami Solomon Lachlan Hamish Angus Callum Rhys Flynn Bodhi Jai Arlo Coen Dane Kieran Marlow Taj Zac'.split(), 'F': 'Moana Anahera Aroha Mere Maia Marama Hine Kiri Ataahua Ria Awhina Hinemoa Kaia Mele Litia Salote Malia Luisa Sina Fia Talia Leilani Alani Kalani Mahana Aulani Mauri Siale Teuila Mereana Kiriana Aniva Isla Matilda Charlotte Harriet Poppy Evie Ruby Mila Willow Indi Tahlia Imogen Freya Zara Elodie Sienna Pippa Clementine'.split(), 'N': 'Ari Kai Noa Riley Aroha Haru Kauri Koa Manu Mika Tui Wai'.split()}, 'Fictional': {'M': ('Izan', 'Ethan', 'Daniel', 'Murasakibara', 'Omgombo'), 'F': ('Amara', 'Mia', 'Sofia', 'Aiko', 'Zuri', 'Noa', 'Damai'), 'N': ('Alex', 'Ari', 'Kai', 'Noa')}}
NOMBRES_ADICIONALES_POR_REGION = {'Africa': {'M': 'Abdou Abiola Abiodun Abioye Adewale Afolabi Agyei Akintunde Amare Ashenafi Ayodele Babatunde Bhekizizwe Chike Chisom Dayo Ekon Enoch Fikru Ganiu Gebre Hakeem Kelechi Khamisi Lamine Madu Nkosana Oladipo Olufemi Onyeka Sekou Tafari Ubong Useni Yaw', 'F': 'Abosede Aderonke Afolake Akachi Alaba Alemitu Almaz Anaya Ashanti Bimpe Chidinma Chinwe Dalia Dalmar Eniola Faduma Foluke Gbemisola Halima Ifeoma Kadija Kaltuma Kanyinsola Kikelomo Masego Mojisola Nkiruka Oluchi Omolara Simisola Temitope Uchenna Wanjiku Yaa', 'N': 'Desta Fisayo Kalu Kwezi Nuru Rehema Sanyu Tinashe Zikomo'.split()}, 'Asia': {'M': 'Abdul Akio Akiro Anwar Bao Bảo Byung Chan Chang Daisuke Eiji Faisal Farhan Goku Hakim Hitoshi Isamu Jae Joon Kazuki Kenta Le Minh Nam Naveen Nikhil Pranav Qiang Ramesh Rizwan Ryota San Satoshi Shota Tariq Tenzin Usman Vinh Xiaobo Yao Yash Zain', 'F': 'Aaradhya Akari Amrita Anushka Asma Bảo Bich Chiyo Dawa Eri Farah Fatima Hikari Hoa Indira Jaya Jyoti Kanya Khushi Kyoko Laila Malini Mariam Nandini Noor Parvati Qian Rina Roshni Samira Shreya Sonam Tenzin Usha Vanna Xiu Yasmin Zahra', 'N': 'Ashwin Baek Dae Huan Kiran Lian Nima Pema Qori Sen Umang'.split()}, 'Europe': {'M': 'Alvaro Ander Borja Bruno Carles Caspar Cesc Dario Elio Esteban Ferran Francisco Gorka Guillem Iago Ismael Jacobo Jesús Jon Marc Marcos Mikel Nacho Pau Paco Quim Raul Sergio Unai Xabier Yago Agustin Alistair Alphonse Anselm Bastian Cillian', 'F': 'Adela Aina Alicia Amalia Ana Angela Arantxa Ariadna Blanca Bruna Carlota Covadonga Daniela Elia Elisa Estrella Eva Fiona Gabriela Ines Jimena Joana Leire Lola Mar Marionna Maria Marisol Nuria Olalla Raquel Rocio Salome Teresa Ursula Vega Ximena Yaiza Adriana Almudena Candela', 'N': 'Aimar Aitzol Andrea Eneko Izar Jules Kim Noa Pau Tristan'.split()}, 'North America': {'M': 'Ace Adam Adrian Alan Albert Amos Andy Antonio Archie Arlo August Beau Beckett Bowie Brooks Camden Clark Cody Colt Damian Dean Donald Dustin Edgar Edward Elliot Felix Finn Forrest Frank Frankie George Graham Henry Mickey Nico Oscar Otto Percy Reid Remy Salvador Simon Spencer Victor Wesley', 'F': 'Adeline Alice Amara Amelia Angelica Annabelle Annie Beatrice Bella Bonnie Callie Caroline Cecilia Daisy Delilah Eden Eleanor Eliza Esther Francesca Georgia Hazel Iris Josephine Juliet Katherine Leah Maeve Margot Maria Marionna Matilda Molly Nina Opal Rose Ruby Sadie Stella Thea Vera Winnie', 'N': 'Angel Billie Blair Charlie Darcy Emerson Hollis Indigo Kit Lennon Marlowe'.split()}, 'South America': {'M': 'Alejandro Alexis Alfonso Alvaro Anibal Antonio Armando Bastian Batman Bautista Ciro Claudio Dario Eduardo Ezequiel Fabio Fabricio Francisco Gael Gonzalo Ignacio Ivan Jacinto Javier Jeremias Jesús Leonel Lorenzo Luciano Marcelo Mariano Mario Nicolas Paco Patricio Piero Ramiro Sergio Vicente', 'F': 'Agustina Amparo Ana Antonella Ariadna Aurora Belen Brisa Carolina Constanza Delfina Dolores Emilia Esmeralda Estefania Guadalupe Ines Josefina Juana Juliana Malena Maria Marionna Milena Mora Olivia Paloma Pilar Rocio Rosario Salome Trinidad Violeta Xiomara Zaira Zoe', 'N': 'Amaru Azul Beltran Cruz Inti Jani Lujan Mar Sol Thiago'.split()}, 'Oceania': {'M': 'Aidan Albie Archie Ariki Blake Cooper Darcy Eli Finn George Hamish Harrison Hunter Jack Lachie Lewis Liam Mason Mitchell Ned Oliver Oscar Patrick Quinn Reuben Sam Samuel Sonny Spencer Stanley Thomas Toby Tom Vincent Xavier', 'F': 'Aisha Alice Annabelle Arabella Bonnie Chelsea Ella Elsie Frankie Georgia Grace Harlow Hazel Isla Jemima Jessica Kate Layla Lily Lucy Mackenzie Maisie Matilda Millie Olive Paige Phoebe Piper Quinn Rose Ruby Sadie Sophie Summer Violet Zoe', 'N': 'Ash Billie Charlie Darcy Frankie Jules Kelly Lake Mackenzie Robin'.split()}, 'Fictional': {'M': 'Ace Donald Mickey Paco Francisco José Sergio'.split(), 'F': 'Damai Maria Marionna Pilar'.split(), 'N': 'Alex Ari Kai Noa'.split()}}
NOMBRES_EXTRA_POR_REGION = {'Africa': {'M': 'Abanoub Abayomi Abdi Abiola Abubakar Adisa Akin Akinyi Amadou Amari Amadouba Anas Anwar Babacar Boubacar Cheikh Daouda Diarra El Hadji Fodé Habib Ibrahima Ismail Koffi Mamadou Modibo Oumar Samba Sékou Souleymane Youssouf Abdullahi Biko Chibuzo Dlamini Fikile Gamba Juma Khamisi Lethabo Makhaya Mlungisi Nkosinathi Obinna Olumide Paki Themba Thulani Uche Wekesa', 'F': 'Aïssatou Awa Binta Coumba Diarra Fatoumata Fanta Hawa Khady Kumba Mariama Mame Mounia Ndeye Rokhaya Salimata Sira Sokhna Tenin Yacine Yasmin Zainab Abimbola Abla Adia Afiya Aisha Amondi Asha Bontle Chiamaka Eshe Fikile Gugu Ijeoma Kendi Lindiwe Mpho Nia Nomsa Onika Palesa Rehema', 'N': 'Amari Bayo Kande Sadio Sira Yacine Amani Banele Khotso Lindi'.split()}, 'Asia': {'M': 'Akihiko Akira Arata Asahi Daichi Eren Hiro Hoshi Issei Kiyoshi Kouki Kuro Lee Masaru Naoki Noboru Osamu Ryo Shiro Takashi Taro Tomoya Yoshi Yoshiro Yuma Kintaro Rentarou Akash Amrit Aravind Bharat Chandra Deven Gaurav Harish Jatin Kalyan Manish Om Prakash Suresh Vikas Enrique Coque Josemari Nishio Michael Toñete Isaias Isaac Adolf Izuku Shoto Ywatch Nathan Goku Teseo Mario Rayman Raimond Raimundo Rick Morty Homer Sócrates Leónidas Sukuna Naruto Ali Steve Miguel Morato Benito', 'F': 'Aimi Akane Amaya Asami Chika Etsuko Fumiko Harumi Hitomi Izumi Kaede Koharu Kumi Madoka Nanami Natsuki Nozomi Rei Riko Sayuri Shizuka Sumire Yoko Yukiko Damai Mai Mei Anjali Bhavna Charu Deepa Gauri Indu Kalpana Lalita Neha Pooja Rani Sita Tanvi Uma Mina Laura Ochako Alba Summer Mia Rosa Amparo Nona', 'N': 'Aki Chihiro Honekushi Itsuki Kaoru Kazumi Nao Puppet Aoi Fumi Nori Kyubutsu Sura Tenko Zewhui Pikachu Capi Toad Po Angra Spenta Bobi'.split()}, 'Europe': {'M': 'Alcides Alistair Ambrose Ansel Arthur Bael Belial Basil Benedict Casimir Cedric Jesús Zeus Leviatán Clement Conrad Dorian Edmund Elias Fabian Florian Hugo Ignatius Leopold Lucian Matthias Maximilian Octavian Percival Quentin Raphael Sebastian Tristan Ulysses Valentin Xavier Alaric Ambrosius Arvid Balthazar Cassian Cosmo Evander Hadrian Isidore Lysander Peregrine Stellan Thaddeus Valerian Wolfgang', 'F': 'Adelaide Agnes Antonia Beatrix Celeste Cordelia Delphine Elodie Estelle Evangeline Florence Genevieve Helena Isadora Josephine Lavinia Marguerite Octavia Ophelia Penelope Philippa Seraphina Sylvia Theodora Vivienne Adelina Agatha Anastasia Annika Aurelia Cecily Eleanora Eulalia Gwendolyn Henrietta Isolde Leonora Lucinda Magnolia Mirabel Ottilie Rosalind', 'N': 'Aubrey Camille Dominique Ellis Hollis Jules Noa Remy Robin Arden Bellamy'.split()}, 'North America': {'M': 'Alcides Amos Arthur Atticus Axel Beckett Bennett Brooks Calvin Caspian Cyrus Declan Everett Felix Finn Gideon Jasper Jonah Julian Milo Nathaniel Nolan Percy Quentin Ronan Silas Theodore Wesley Wyatt Zachary Freddy Eduardo Alistair Anderson August Banks Bowen Colson Desmond Everett Franklin Garrett Holden Israel Jett Keaton Lawson Maddox Preston Sterling Thayer', 'F': 'Adeline Annika Aurora Brielle Callista Celeste Delaney Elowen Ember Esme Fiona Freya Gemma Hazel Isla Juniper Liana Maeve Nadia Ophelia Phoebe Quinn Rowan Sloane Tessa Willa Alana Aspen Cassidy Colette Daphne Elodie Felicity Heidi Jocelyn Laurel Mallory Noelle Priscilla Ramona Sabrina Teagan', 'N': 'Auden Bellamy Briar Chus Hollis Indigo Kit Lane Lyric Onyx Scout Shiloh Sidney'.split()}, 'South America': {'M': 'Alcides Baltazar Camilo Dante Elias Facundo Gaspar Isandro Leandro Lorenzo Matias Octavio Ramiro Salvador Teodoro Valentín Xavier Zacarías Ademar Alvaro Amadeo Anselmo Apolo Ciro Damián Elian Estanislao Fabricio Hernan Lisandro Nahuel Rafael Santino Tadeo', 'F': 'Alondra Amalia Anahi Ayelen Bruna Candelaria Delfina Eliana Fiorella Isidora Josefina Luciana Malena Micaela Rocio Selena Tamara Uxia Valeria Ysabel Ailén Anabella Antonina Carmela Delfina Elvira Guillermina Irupé Jimena Luján Maribel Nuria Perla Romina Soledad', 'N': 'Ariel Cielo Irupe Luan Maru Paz Belén Cris Eluney Jasy'.split()}, 'Oceania': {'M': 'Arihi Atarangi Hemi Kahu Kauri Māui Nikau Pounamu Rāwiri Rongo Tāne Tūmatauenga Whakaari Awanui Eruera Haami Kahurangi Makarini Paora Pita Ropata Tame Tāmati', 'F': 'Aroha Atarangi Hinewai Kahurangi Marama Matariki Pounamu Raukura Rongomai Tiare Waiora Anahera Hinerangi Kiriwai Maata Ngaio Parehuia Rereata Te Aroha', 'N': 'Ahi Hoku Kiri Mahi Nalu Awhi Huriwai'.split()}, 'Fictional': {'M': 'Bael Belial Eduardo Freddy Jesús Kintaro Leviatán Zeus Chus Rentarou Honekushi Alcides Elmo', 'F': 'Mai Mei Shizuka Damai'.split(), 'N': 'Alex Chus Puppet'.split()}}
NOMBRES_ESPECIALES_POR_GENERO = {'M': 'Alcides Zeus Jesús Bael Belial Leviatán Kintaro Rentarou Freddy Eduardo Gabriel Sergio', 'F': 'Damai Shizuka Mai Mei Marionna Maria Pilar', 'N': 'Chus Alex Puppet Honekushi'}
for region, nombres_por_genero in NOMBRES_ADICIONALES_POR_REGION.items():
    for genero_nombre, nombres_adicionales in nombres_por_genero.items():
        BANCO_NOMBRES_POR_REGION[region][genero_nombre] = tuple(BANCO_NOMBRES_POR_REGION[region][genero_nombre]) + tuple(nombres_adicionales.split() if isinstance(nombres_adicionales, str) else nombres_adicionales)
for region, nombres_por_genero in NOMBRES_EXTRA_POR_REGION.items():
    for genero_nombre, nombres_adicionales in nombres_por_genero.items():
        BANCO_NOMBRES_POR_REGION[region][genero_nombre] = tuple(BANCO_NOMBRES_POR_REGION[region][genero_nombre]) + tuple(nombres_adicionales.split() if isinstance(nombres_adicionales, str) else nombres_adicionales)
for genero_nombre, nombres_especiales in NOMBRES_ESPECIALES_POR_GENERO.items():
    BANCO_NOMBRES_POR_REGION['Fictional'][genero_nombre] = tuple(BANCO_NOMBRES_POR_REGION['Fictional'][genero_nombre]) + tuple(nombres_especiales.split())

NOMBRES_PAREJAS_DAI_DAI = (
    'Hakari', 'Karane', 'Shizuka', 'Nano', 'Kusuri', 'Hahari', 'Kurumi',
    'Mei', 'Iku', 'Mimimi', 'Meme', 'Chiyo', 'Nadeshiko', 'Yamame',
    'Momiji', 'Yaku', 'Kishika',
)
PODER_DAI_DAI_DAISUKI = 'Dai dai dai daisuki'
BANCO_NOMBRES_POR_REGION['Asia']['F'] = tuple(dict.fromkeys((
    *BANCO_NOMBRES_POR_REGION['Asia']['F'],
    *NOMBRES_PAREJAS_DAI_DAI,
)))

@lru_cache(maxsize=1024)
def clave_normalizada_nombre(nombre):
    """Normaliza un nombre para detectar duplicados ignorando acentos y mayúsculas."""
    nombre_sin_acentos = ''.join((caracter for caracter in unicodedata.normalize('NFKD', nombre) if not unicodedata.combining(caracter)))
    return nombre_sin_acentos.casefold()


APODOS_PERSONALIZADOS = {
    (('izan',), 'drago'): ('el creador',),
    (('santiago',), 'morato'): ('Weby Wabo',),
    (('carlos',), 'mejias'): ('Skater',),
    (('sergio',), 'morato'): ('Sigi',),
    (('juan', 'manuel'), 'delhoyo'): ('Juanma',),
    (('pedro',), 'sanchez'): ('dimisión',),
    (('antonio',), 'morato'): ('Morato', 'Toñete'),
    (('goizargi',), 'marcos'): ('Goy',),
    (('juan',), 'cuesta'): ('Presidente',),
    (('antonio',), 'recio'): ('Soy un mayorista',),
    (('cid',), 'matamoros'): ('El CID',),
    (('quijote',), 'de la mancha'): ('Molino',),
    (('victoria'), 'suarez'):('La Puta'),
    (('sinosuke',), 'nohara'): ('Trompa...',),
    (('donald',), 'trump'): ('golfo de america',),
    (('jesus',), 'vazquez'): ('Chus',),
    (('timmy',), 'burch'): ('TIMMY!',),
    (('honekushi',), 'bonestone'): ('Fushoku',),
    (('edmund',), 'mcmillen'): ('MEWGENICS!',),
    (('steven',), 'steven'): ('STEVENEVETS',),
    (('emilio',), 'delgado'): ('CONSERJE',),
    (('jorge',), 'calatrava'): ('Koke',),
    (('loreto',), 'gomez'): ('yaya Lore',),
    (('nadia',), 'krysiuk'): ('NDK',),
    (('enma',), 'daio'): ('postrensen',),
}


def obtener_apodo(nombre, apellido_paterno, apellidos):
    """Busca un apodo por nombre(s) de pila y primer apellido, ignorando acentos."""
    nombre_normalizado = tuple(
        clave_normalizada_nombre(token) for token in nombre.split()
    )
    apellidos_normalizados = tuple(
        clave_normalizada_nombre(token) for token in apellidos.split()
    )
    if (
        apellidos_normalizados
        and len(nombre_normalizado) > len(apellidos_normalizados)
        and nombre_normalizado[-len(apellidos_normalizados):] == apellidos_normalizados
    ):
        nombre_normalizado = nombre_normalizado[:-len(apellidos_normalizados)]
    apellido_normalizado = clave_normalizada_nombre(apellido_paterno)
    coincidencias = [
        (len(nombres), apodos)
        for (nombres, apellido), apodos in APODOS_PERSONALIZADOS.items()
        if apellido == apellido_normalizado
        and nombre_normalizado[:len(nombres)] == nombres
    ]
    if not coincidencias:
        return None
    longitud_maxima = max(longitud for longitud, _ in coincidencias)
    apodos = next(
        apodos for longitud, apodos in coincidencias
        if longitud == longitud_maxima
    )
    return random.choice(apodos)


def quitar_nombres_duplicados(nombres):
    """Conserva el primer nombre y elimina repeticiones por grafía normalizada."""
    unicos = []
    vistos = set()
    for nombre in nombres:
        clave = clave_normalizada_nombre(nombre)
        if clave and clave not in vistos:
            vistos.add(clave)
            unicos.append(nombre)
    return tuple(unicos)
for banco_region in BANCO_NOMBRES_POR_REGION.values():
    for genero_nombre, nombres in banco_region.items():
        banco_region[genero_nombre] = quitar_nombres_duplicados(nombres)
    claves_por_genero = {genero_nombre: {clave_normalizada_nombre(nombre) for nombre in nombres} for genero_nombre, nombres in banco_region.items()}
    claves_compartidas = claves_por_genero['M'] & claves_por_genero['F'] | claves_por_genero['M'] & claves_por_genero['N'] | claves_por_genero['F'] & claves_por_genero['N']
    nombres_neutros = list(banco_region['N'])
    claves_neutras = set(claves_por_genero['N'])
    for genero_nombre in ('M', 'F'):
        nombres_exclusivos = []
        for nombre in banco_region[genero_nombre]:
            clave = clave_normalizada_nombre(nombre)
            if clave in claves_compartidas:
                if clave not in claves_neutras:
                    nombres_neutros.append(nombre)
                    claves_neutras.add(clave)
            else:
                nombres_exclusivos.append(nombre)
        banco_region[genero_nombre] = tuple(nombres_exclusivos)
    banco_region['N'] = quitar_nombres_duplicados(nombres_neutros)
nombres_vistos_globalmente = set()
for banco_region in BANCO_NOMBRES_POR_REGION.values():
    for genero_nombre in ('M', 'F', 'N'):
        nombres_unicos = []
        for nombre in banco_region[genero_nombre]:
            clave = clave_normalizada_nombre(nombre)
            if clave not in nombres_vistos_globalmente:
                nombres_vistos_globalmente.add(clave)
                nombres_unicos.append(nombre)
        banco_region[genero_nombre] = tuple(nombres_unicos)
PROVINCIAS_ESPANA = {'A Coruña': ['A Coruña', 'Santiago de Compostela'], 'Albacete': ['Albacete'], 'Alicante': ['Alicante', 'Elche'], 'Almería': ['Almería'], 'Araba/Álava': ['Vitoria-Gasteiz'], 'Asturias': ['Oviedo', 'Gijón'], 'Ávila': ['Ávila'], 'Badajoz': ['Badajoz', 'Mérida'], 'Barcelona': ['Barcelona', 'Montcada i Reixac'], 'Burgos': ['Burgos'], 'Cáceres': ['Cáceres'], 'Cádiz': ['Cádiz', 'San Roque'], 'Cantabria': ['Santander'], 'Castellón': ['Castellón de la Plana'], 'Ciudad Real': ['Ciudad Real'], 'Córdoba': ['Córdoba'], 'Cuenca': ['Cuenca'], 'Girona': ['Girona', 'La Junquera'], 'Granada': ['Granada'], 'Guadalajara': ['Guadalajara'], 'Gipuzkoa': ['San Sebastián'], 'Huelva': ['Huelva'], 'Huesca': ['Huesca'], 'Illes Balears': ['Palma'], 'Jaén': ['Jaén'], 'León': ['León', 'Ponferrada'], 'Lleida': ['Lleida'], 'Lugo': ['Lugo'], 'Madrid': ['Madrid', 'Alcalá de Henares'], 'Málaga': ['Málaga', 'Marbella'], 'Murcia': ['Murcia', 'Cartagena'], 'Navarra': ['Pamplona'], 'Ourense': ['Ourense'], 'Palencia': ['Palencia'], 'Las Palmas': ['Las Palmas de Gran Canaria'], 'Pontevedra': ['Pontevedra', 'Vigo'], 'La Rioja': ['Logroño'], 'Salamanca': ['Salamanca'], 'Santa Cruz de Tenerife': ['Santa Cruz de Tenerife'], 'Segovia': ['Segovia'], 'Sevilla': ['Sevilla'], 'Soria': ['Soria'], 'Tarragona': ['Tarragona'], 'Teruel': ['Teruel'], 'Toledo': ['Toledo'], 'Valencia': ['Valencia'], 'Valladolid': ['Valladolid'], 'Bizkaia': ['Bilbao'], 'Zamora': ['Zamora'], 'Zaragoza': ['Zaragoza'], 'Ceuta': ['Ceuta'], 'Melilla': ['Melilla']}
ESTADOS_UNIDOS = ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Carolina del Norte', 'Carolina del Sur', 'Colorado', 'Connecticut', 'Dakota del Norte', 'Dakota del Sur', 'Delaware', 'Florida', 'Georgia', 'Hawái', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Luisiana', 'Maine', 'Maryland', 'Massachusetts', 'Míchigan', 'Minnesota', 'Misisipi', 'Misuri', 'Montana', 'Nebraska', 'Nevada', 'Nueva Jersey', 'Nueva York', 'Nuevo Hampshire', 'Nuevo México', 'Ohio', 'Oklahoma', 'Oregón', 'Pensilvania', 'Rhode Island', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Virginia Occidental', 'Washington', 'Wisconsin', 'Wyoming']
LOCALIDADES_POR_PAIS = {'ATL': ['Atlantis'], 'AD': ['Andorra la Vella', 'Escaldes-Engordany'], 'AR': ['Buenos Aires', 'Córdoba', 'Rosario'], 'AU': ['Canberra', 'Sídney', 'Melbourne'], 'AT': ['Viena', 'Graz', 'Salzburgo'], 'BE': ['Bruselas', 'Amberes', 'Gante'], 'BO': ['Sucre', 'La Paz', 'Santa Cruz de la Sierra'], 'BR': ['Brasilia', 'São Paulo', 'Río de Janeiro'], 'CA': ['Ottawa', 'Toronto', 'Vancouver'], 'CL': ['Santiago', 'Valparaíso', 'Concepción'], 'CN': ['Pekín', 'Shanghái', 'Cantón'], 'CO': ['Bogotá', 'Medellín', 'Cali'], 'CU': ['La Habana', 'Santiago de Cuba'], 'CZ': ['Praga', 'Brno', 'Ostrava'], 'DE': ['Berlín', 'Hamburgo', 'Múnich'], 'DK': ['Copenhague', 'Aarhus'], 'EG': ['El Cairo', 'Alejandría'], 'ES': [ciudad for ciudades in PROVINCIAS_ESPANA.values() for ciudad in ciudades], 'FI': ['Helsinki', 'Tampere', 'Turku'], 'FR': ['París', 'Lyon', 'Marsella'], 'GB': ['Londres', 'Manchester', 'Edimburgo'], 'GR': ['Atenas', 'Salónica'], 'HU': ['Budapest', 'Debrecen'], 'ID': ['Yakarta', 'Surabaya', 'Bandung'], 'IE': ['Dublín', 'Cork', 'Galway'], 'IL': ['Jerusalén', 'Tel Aviv'], 'IN': ['Nueva Delhi', 'Bombay', 'Bangalore'], 'IS': ['Reikiavik', 'Akureyri'], 'IT': ['Roma', 'Milán', 'Nápoles'], 'JP': ['Tokio', 'Osaka', 'Kioto'], 'KR': ['Seúl', 'Busan', 'Incheon'], 'MA': ['Rabat', 'Casablanca', 'Marrakech'], 'MX': ['Ciudad de México', 'Guadalajara', 'Monterrey'], 'NG': ['Abuya', 'Lagos', 'Kano'], 'NL': ['Ámsterdam', 'Róterdam', 'La Haya'], 'NO': ['Oslo', 'Bergen', 'Trondheim'], 'NZ': ['Wellington', 'Auckland', 'Christchurch'], 'PE': ['Lima', 'Cusco', 'Arequipa'], 'PH': ['Manila', 'Cebú', 'Dávao'], 'PL': ['Varsovia', 'Cracovia', 'Gdansk'], 'PT': ['Lisboa', 'Oporto', 'Coímbra'], 'RU': ['Moscú', 'San Petersburgo', 'Novosibirsk'], 'SA': ['Riad', 'Yeda', 'La Meca'], 'SE': ['Estocolmo', 'Gotemburgo', 'Malmö'], 'SG': ['Singapur'], 'TH': ['Bangkok', 'Chiang Mai', 'Phuket'], 'TR': ['Ankara', 'Estambul', 'Esmirna'], 'TW': ['Taipéi', 'Kaohsiung'], 'TER': ['Terrícola'], 'UA': ['Kyiv', 'Járkiv', 'Odesa'], 'US': ESTADOS_UNIDOS + ['Washington D. C.', 'Nueva York', 'Los Ángeles'], 'VE': ['Caracas', 'Maracaibo', 'Valencia'], 'VN': ['Hanói', 'Ciudad Ho Chi Minh', 'Da Nang'], 'ZA': ['Pretoria', 'Ciudad del Cabo', 'Johannesburgo']}
CAPITALES_POR_PAIS = {'ATL': 'Atlantis', 'AD': 'Andorra la Vella', 'AE': 'Abu Dhabi', 'AF': 'Kabul', 'AG': "St. John's", 'AI': 'The Valley', 'AL': 'Tirana', 'AM': 'Yerevan', 'AN': 'Willemstad', 'AO': 'Luanda', 'AR': 'Buenos Aires', 'AS': 'Pago Pago', 'AT': 'Viena', 'AU': 'Canberra', 'AW': 'Oranjestad', 'AX': 'Mariehamn', 'AZ': 'Baku', 'BA': 'Sarajevo', 'BB': 'Bridgetown', 'BD': 'Dhaka', 'BE': 'Bruselas', 'BF': 'Ouagadougou', 'BG': 'Sofía', 'BH': 'Manama', 'BI': 'Gitega', 'BJ': 'Porto-Novo', 'BL': 'Gustavia', 'BM': 'Hamilton', 'BN': 'Bandar Seri Begawan', 'BO': 'Sucre', 'BQ': 'Willemstad', 'BR': 'Brasilia', 'BS': 'Nassau', 'BW': 'Gaborone', 'BY': 'Minsk', 'BZ': 'Belmopan', 'CA': 'Ottawa', 'CD': 'Kinshasa', 'CF': 'Bangui', 'CG': 'Brazzaville', 'CH': 'Berna', 'CI': 'Yamoussoukro', 'CK': 'Avarua', 'CL': 'Santiago', 'CM': 'Yaoundé', 'CN': 'Pekín', 'CO': 'Bogotá', 'CR': 'San José', 'CU': 'La Habana', 'CV': 'Praia', 'CW': 'Willemstad', 'CY': 'Nicosia', 'CZ': 'Praga', 'DE': 'Berlín', 'DJ': 'Yibuti', 'DK': 'Copenhague', 'DM': 'Roseau', 'DO': 'Santo Domingo', 'DZ': 'Argel', 'EC': 'Quito', 'EE': 'Tallin', 'EG': 'El Cairo', 'EH': 'El Aaiún', 'ER': 'Asmara', 'ES': 'Madrid', 'ET': 'Adís Abeba', 'FI': 'Helsinki', 'FJ': 'Suva', 'FK': 'Stanley', 'FM': 'Palikir', 'FO': 'Tórshavn', 'FR': 'París', 'GA': 'Libreville', 'GB': 'Londres', 'GD': "St. George's", 'GE': 'Tiflis', 'GF': 'Cayena', 'GG': 'St Peter Port', 'GH': 'Acra', 'GI': 'Gibraltar', 'GL': 'Nuuk', 'GM': 'Banjul', 'GN': 'Conakri', 'GP': 'Basse-Terre', 'GQ': 'Ciudad de la Paz', 'GR': 'Atenas', 'GT': 'Ciudad de Guatemala', 'GU': 'Hagåtña', 'GW': 'Bisáu', 'GY': 'Georgetown', 'HN': 'Tegucigalpa', 'HR': 'Zagreb', 'HT': 'Puerto Príncipe', 'HU': 'Budapest', 'ID': 'Yakarta', 'IE': 'Dublín', 'IL': 'Jerusalén', 'IM': 'Douglas', 'IN': 'Nueva Delhi', 'IQ': 'Bagdad', 'IR': 'Teherán', 'IS': 'Reikiavik', 'IT': 'Roma', 'JE': 'Saint Helier', 'JM': 'Kingston', 'JO': 'Amán', 'JP': 'Tokio', 'KE': 'Nairobi', 'KG': 'Biskek', 'KH': 'Nom Pen', 'KI': 'Tarawa', 'KM': 'Moroni', 'KN': 'Basseterre', 'KP': 'Pionyang', 'KR': 'Seúl', 'KW': 'Kuwait', 'KY': 'George Town', 'KZ': 'Astaná', 'LA': 'Vientián', 'LB': 'Beirut', 'LC': 'Castries', 'LI': 'Vaduz', 'LK': 'Colombo', 'LR': 'Monrovia', 'LS': 'Maseru', 'LT': 'Vilna', 'LU': 'Luxemburgo', 'LV': 'Riga', 'LY': 'Trípoli', 'MA': 'Rabat', 'MC': 'Mónaco', 'MD': 'Chisináu', 'ME': 'Podgorica', 'MF': 'Marigot', 'MG': 'Antananarivo', 'MH': 'Majuro', 'MK': 'Skopie', 'ML': 'Bamako', 'MM': 'Naipyidó', 'MN': 'Ulán Bator', 'MP': 'Saipán', 'MQ': 'Fort-de-France', 'MR': 'Nuakchot', 'MS': 'Plymouth', 'MT': 'La Valeta', 'MU': 'Port Louis', 'MV': 'Malé', 'MW': 'Lilongüe', 'MX': 'Ciudad de México', 'MY': 'Kuala Lumpur', 'MZ': 'Maputo', 'NA': 'Windhoek', 'NC': 'Numea', 'NE': 'Niamey', 'NF': 'Kingston', 'NG': 'Abuya', 'NI': 'Managua', 'NL': 'Ámsterdam', 'NO': 'Oslo', 'NP': 'Katmandú', 'NR': 'Yaren', 'NU': 'Alofi', 'NZ': 'Wellington', 'OM': 'Mascate', 'PA': 'Ciudad de Panamá', 'PE': 'Lima', 'PF': 'Papeete', 'PG': 'Port Moresby', 'PH': 'Manila', 'PK': 'Islamabad', 'PL': 'Varsovia', 'PM': 'Saint-Pierre', 'PR': 'San Juan', 'PS': 'Jerusalén Este', 'PT': 'Lisboa', 'PW': 'Melekeok', 'PY': 'Asunción', 'QA': 'Doha', 'RO': 'Bucarest', 'RS': 'Belgrado', 'RU': 'Moscú', 'RW': 'Kigali', 'SA': 'Riad', 'SB': 'Honiara', 'SC': 'Victoria', 'SD': 'Jartum', 'SS': 'Yuba', 'SE': 'Estocolmo', 'SG': 'Singapur', 'SI': 'Liubliana', 'SJ': 'Longyearbyen', 'SK': 'Bratislava', 'SL': 'Freetown', 'SM': 'San Marino', 'SN': 'Dakar', 'SO': 'Mogadiscio', 'SR': 'Paramaribo', 'ST': 'Santo Tomé', 'SV': 'San Salvador', 'SX': 'Philipsburg', 'SY': 'Damasco', 'SZ': 'Mbabane', 'TC': 'Cockburn Town', 'TD': 'Yamena', 'TG': 'Lomé', 'TH': 'Bangkok', 'TJ': 'Dusambé', 'TK': 'Atafu', 'TL': 'Dili', 'TM': 'Asjabad', 'TN': 'Túnez', 'TO': 'Nukualofa', 'TR': 'Ankara', 'TT': 'Puerto España', 'TV': 'Funafuti', 'TW': 'Taipéi', 'TER': 'Terrícola', 'TZ': 'Dodoma', 'UA': 'Kyiv', 'UG': 'Kampala', 'US': 'Washington D. C.', 'UY': 'Montevideo', 'UZ': 'Taskent', 'VA': 'Ciudad del Vaticano', 'VC': 'Kingstown', 'VE': 'Caracas', 'VG': 'Road Town', 'VI': 'Charlotte Amalie', 'VN': 'Hanói', 'VU': 'Port Vila', 'WF': 'Mata Utu', 'WS': 'Apia', 'YE': 'Saná', 'ZA': 'Pretoria', 'ZM': 'Lusaka', 'ZW': 'Harare'}
CIUDADES_JAPON = "\nAbashiri\nAbiko, Chiba\nAgano, Niigata\nAgeo\nAioi, Hyōgo\nAira, Kagoshima\nAisai\nAizuwakamatsu\nAkabira\nAkaiwa\nAkashi, Hyōgo\nAki, Kōchi\nAkiruno, Tokyo\nAkishima, Tokyo\nAkita (city)\nAkitakata\nAkune, Kagoshima\nAkō, Hyōgo\nAma, Aichi\nAmagasaki\nAmakusa, Kumamoto\nAmami, Kagoshima\nAnan, Tokushima\nAnjō\nAnnaka, Gunma\nAomori\nArao, Kumamoto\nArida, Wakayama\nAsago, Hyōgo\nAsahi, Chiba\nAsahikawa\nAsaka, Saitama\nAsakuchi\nAsakura, Fukuoka\nAshibetsu\nAshikaga, Tochigi\nAshiya, Hyōgo\nAso, Kumamoto\nAtami\nAtsugi\nAwa, Tokushima\nAwaji, Hyōgo\nAwara, Fukui\nAyabe, Kyoto\nAyase, Kanagawa\nAzumino\nBandō, Ibaraki\nBeppu\nBibai\nBizen, Okayama\nBungo-Ōno\nBungotakada, Ōita\nBuzen, Fukuoka\nChiba (city)\nChichibu, Saitama\nChigasaki, Kanagawa\nChikugo, Fukuoka\nChikuma, Nagano\nChikusei\nChikushino, Fukuoka\nChino, Nagano\nChiryū\nChita, Aichi\nChitose, Hokkaido\nChōfu\nChōshi\nChūō, Yamanashi\nDaisen, Akita\nDaitō, Osaka\nDate, Fukushima\nDate, Hokkaido\nDazaifu, Fukuoka\nEbetsu\nEbina, Kanagawa\nEbino, Miyazaki\nEchizen, Fukui\nEna, Gifu\nEniwa, Hokkaido\nEtajima, Hiroshima\nFuchū, Hiroshima\nFuchū, Tokyo\nFuefuki\nFuji, Shizuoka\nFujieda, Shizuoka\nFujiidera\nFujimi, Saitama\nFujimino, Saitama\nFujinomiya, Shizuoka\nFujioka, Gunma\nFujisawa, Kanagawa\nFujiyoshida\nFukagawa, Hokkaido\nFukaya, Saitama\nFukuchiyama, Kyoto\nFukui (city)\nFukuoka\nFukuroi, Shizuoka\nFukushima (city)\nFukutsu, Fukuoka\nFukuyama, Hiroshima\nFunabashi\nFurano, Hokkaido\nFussa, Tokyo\nFuttsu\nGamagōri\nGero, Gifu\nGifu\nGinowan, Okinawa\nGobō, Wakayama\nGojō, Nara\nGose, Nara\nGosen, Niigata\nGoshogawara\nGotemba, Shizuoka\nGotō, Nagasaki\nGujō, Gifu\nGyōda\nGōtsu, Shimane\nHabikino\nHachimantai, Iwate\nHachinohe\nHachiōji\nHadano, Kanagawa\nHagi, Yamaguchi\nHakodate\nHakui, Ishikawa\nHakusan, Ishikawa\nHamada, Shimane\nHamamatsu\nHamura, Tokyo\nHanamaki, Iwate\nHanda, Aichi\nHannan, Osaka\nHannō\nHanyū, Saitama\nHashima, Gifu\nHashimoto, Wakayama\nHasuda, Saitama\nHatsukaichi\nHekinan\nHida, Gifu\nHidaka, Saitama\nHigashihiroshima\nHigashikagawa, Kagawa\nHigashikurume, Tokyo\nHigashimatsushima\nHigashimatsuyama, Saitama\nHigashimurayama, Tokyo\nHigashine\nHigashiyamato, Tokyo\nHigashiōmi\nHigashiōsaka\nHikari, Yamaguchi\nHikone, Shiga\nHimeji\nHimi, Toyama\nHino, Tokyo\nHioki, Kagoshima\nHirado, Nagasaki\nHirakata\nHirakawa, Aomori\nHiratsuka\nHirosaki\nHiroshima\nHita, Ōita\nHitachi, Ibaraki\nHitachinaka, Ibaraki\nHitachiōmiya\nHitachiōta, Ibaraki\nHitoyoshi, Kumamoto\nHokota, Ibaraki\nHokuto, Hokkaido\nHokuto, Yamanashi\nHonjō, Saitama\nHyūga, Miyazaki\nHōfu\nIbara\nIbaraki, Osaka\nIbusuki\nIchihara, Chiba\nIchikawa, Chiba\nIchikikushikino\nIchinomiya, Aichi\nIchinoseki, Iwate\nIga, Mie\nIida, Nagano\nIiyama, Nagano\nIizuka, Fukuoka\nIkeda, Osaka\nIki, Nagasaki\nIkoma, Nara\nImabari, Ehime\nImari, Saga\nImizu\nIna, Nagano\nInabe\nInagi\nInashiki\nInazawa\nInuyama, Aichi\nInzai\nIruma, Saitama\nIsa, Kagoshima\nIsahaya, Nagasaki\nIse, Mie\nIsehara, Kanagawa\nIsesaki\nIshigaki, Okinawa\nIshikari, Hokkaido\nIshinomaki\nIshioka, Ibaraki\nIsumi\nItako, Ibaraki\nItami\nItoigawa\nItoman, Okinawa\nItoshima, Fukuoka\nItō, Shizuoka\nIwade, Wakayama\nIwaki, Fukushima\nIwakuni\nIwakura, Aichi\nIwamizawa\nIwanuma\nIwata, Shizuoka\nIyo, Ehime\nIzu, Shizuoka\nIzumi, Kagoshima\nIzumi, Osaka\nIzumisano\nIzumiōtsu\nIzumo, Shimane\nIzunokuni\nJōetsu, Niigata\nJōsō\nJōyō, Kyoto\nKadoma, Osaka\nKaga, Ishikawa\nKagoshima\nKahoku, Ishikawa\nKai, Yamanashi\nKainan, Wakayama\nKaizu\nKaizuka, Osaka\nKakamigahara\nKakegawa, Shizuoka\nKakogawa, Hyōgo\nKakuda, Miyagi\nKama, Fukuoka\nKamagaya\nKamaishi, Iwate\nKamakura\nKameoka, Kyoto\nKameyama, Mie\nKami, Kōchi\nKami-Amakusa\nKaminoyama\nKamisu\nKamo, Niigata\nKamogawa, Chiba\nKan'onji, Kagawa\nKanazawa\nKani, Gifu\nKanoya, Kagoshima\nKanuma, Tochigi\nKanzaki, Saga\nKaratsu, Saga\nKariya, Aichi\nKasai, Hyōgo\nKasama, Ibaraki\nKasaoka\nKashiba, Nara\nKashihara, Nara\nKashima, Ibaraki\nKashima, Saga\nKashiwa\nKashiwara\nKashiwazaki, Niigata\nKasuga, Fukuoka\nKasugai, Aichi\nKasukabe, Saitama\nKasumigaura, Ibaraki\nKatagami, Akita\nKatano\nKatori, Chiba\nKatsuragi, Nara\nKatsuura, Chiba\nKatsuyama, Fukui\nKatō, Hyōgo\nKawachinagano\nKawagoe, Saitama\nKawaguchi, Saitama\nKawanishi, Hyōgo\nKawasaki, Kanagawa\nKazo, Saitama\nKazuno, Akita\nKesennuma\nKikuchi, Kumamoto\nKikugawa\nKimitsu\nKinokawa, Wakayama\nKirishima, Kagoshima\nKiryū, Gunma\nKisarazu\nKishiwada, Osaka\nKitaakita\nKitahiroshima, Hokkaido\nKitaibaraki, Ibaraki\nKitakami, Iwate\nKitakata, Fukushima\nKitakyushu\nKitami\nKitamoto, Saitama\nKitanagoya\nKitsuki, Ōita\nKiyose, Tokyo\nKiyosu\nKizugawa, Kyoto\nKobayashi, Miyazaki\nKobe\nKodaira, Tokyo\nKoga, Fukuoka\nKoga, Ibaraki\nKoganei, Tokyo\nKokubunji, Tokyo\nKomae, Tokyo\nKomagane, Nagano\nKomaki\nKomatsu, Ishikawa\nKomatsushima, Tokushima\nKomoro, Nagano\nKonan, Shiga\nKosai, Shizuoka\nKoshigaya\nKudamatsu\nKuji, Iwate\nKuki, Saitama\nKumagaya\nKumamoto\nKumano, Mie\nKunisaki\nKunitachi, Tokyo\nKurashiki\nKurayoshi, Tottori\nKure, Hiroshima\nKurihara, Miyagi\nKurobe, Toyama\nKuroishi, Aomori\nKurume\nKusatsu, Shiga\nKushima, Miyazaki\nKushiro\nKuwana, Mie\nKyoto\nKyōtanabe, Kyoto\nKyōtango\nKōchi, Kōchi\nKōfu\nKōka, Shiga\nKōnan, Aichi\nKōnan, Kōchi\nKōnosu\nKōriyama\nKōshi, Kumamoto\nKōshū, Yamanashi\nMachida, Tokyo\nMaebashi\nMaibara, Shiga\nMaizuru\nMakinohara\nMakurazaki, Kagoshima\nManiwa\nMarugame, Kagawa\nMasuda, Shimane\nMatsubara\nMatsudo\nMatsue\nMatsumoto, Nagano\nMatsusaka\nMatsuura, Nagasaki\nMatsuyama\nMidori, Gunma\nMihara, Hiroshima\nMikasa, Hokkaido\nMiki, Hyōgo\nMima, Tokushima\nMimasaka, Okayama\nMinamata, Kumamoto\nMinami-Alps, Yamanashi\nMinamiashigara, Kanagawa\nMinamiawaji\nMinamibōsō\nMinamikyūshū\nMinamisatsuma\nMinamishimabara\nMinamisōma\nMinamiuonuma\nMine, Yamaguchi\nMino, Gifu\nMinoh\nMinokamo, Gifu\nMisato, Saitama (city)\nMisawa, Aomori\nMishima, Shizuoka\nMitaka, Tokyo\nMito, Ibaraki\nMitoyo, Kagawa\nMitsuke\nMiura, Kanagawa\nMiyako, Iwate\nMiyakojima, Okinawa\nMiyakonojō\nMiyama, Fukuoka\nMiyawaka\nMiyazaki (city)\nMiyazu, Kyoto\nMiyoshi, Aichi\nMiyoshi, Hiroshima\nMiyoshi, Tokushima\nMizuho, Gifu\nMizunami, Gifu\nMobara\nMonbetsu, Hokkaido\nMooka, Tochigi\nMoriguchi, Osaka\nMorioka\nMoriya, Ibaraki\nMoriyama, Shiga\nMotomiya, Fukushima\nMotosu, Gifu\nMukō\nMunakata, Fukuoka\nMurakami, Niigata\nMurayama, Yamagata\nMuroran\nMuroto, Kōchi\nMusashimurayama, Tokyo\nMusashino, Tokyo\nMutsu, Aomori\nMyōkō, Niigata\nNabari, Mie\nNagahama, Shiga\nNagai, Yamagata\nNagakute\nNagano (city)\nNagaoka, Niigata\nNagaokakyō, Kyoto\nNagareyama\nNagasaki\nNagato, Yamaguchi\nNago\nNagoya\nNaha\nNaka, Ibaraki\nNakagawa, Fukuoka\nNakama, Fukuoka\nNakano, Nagano\nNakatsu, Ōita\nNakatsugawa\nNamegata\nNamerikawa, Toyama\nNan'yō, Yamagata\nNanao, Ishikawa\nNanjō\nNankoku, Kōchi\nNantan, Kyoto\nNanto, Toyama\nNara (city)\nNarashino\nNarita, Chiba\nNaruto, Tokushima\nNasukarasuyama\nNasushiobara\nNatori, Miyagi\nNayoro\nNemuro, Hokkaido\nNeyagawa, Osaka\nNichinan, Miyazaki\nNihonmatsu, Fukushima\nNiigata (city)\nNiihama\nNiimi\nNiiza, Saitama\nNikaho, Akita\nNikkō\nNinohe, Iwate\nNirasaki, Yamanashi\nNishinomiya\nNishinoomote, Kagoshima\nNishio\nNishitokyo\nNishiwaki, Hyōgo\nNisshin, Aichi\nNobeoka\nNoboribetsu\nNoda, Chiba\nNomi, Ishikawa\nNonoichi, Ishikawa\nNoshiro, Akita\nNumata, Gunma\nNumazu\nNōgata, Fukuoka\nObama, Fukui\nObanazawa\nObihiro\nOdawara\nOga, Akita\nOgi, Saga\nOgōri, Fukuoka\nOjiya, Niigata\nOkaya, Nagano\nOkayama\nOkazaki, Aichi\nOkegawa, Saitama\nOkinawa (city)\nOmaezaki\nOmitama\nOno, Hyōgo\nOnomichi\nOsaka\nOtaru\nOwariasahi\nOwase\nOyabe, Toyama\nOyama, Tochigi\nRikuzentakata, Iwate\nRittō, Shiga\nRumoi, Hokkaido\nRyūgasaki, Ibaraki\nSabae, Fukui\nSado, Niigata\nSaga (city)\nSagae\nSagamihara\nSaijō, Ehime\nSaikai, Nagasaki\nSaiki, Ōita\nSaitama (city)\nSaito, Miyazaki\nSakado, Saitama\nSakai\nSakai, Fukui\nSakaide, Kagawa\nSakaiminato, Tottori\nSakata, Yamagata\nSaku, Nagano\nSakura, Chiba\nSakura, Tochigi\nSakuragawa, Ibaraki\nSakurai, Nara\nSan'yō-Onoda\nSanda, Hyōgo\nSanjō, Niigata\nSanmu\nSano, Tochigi\nSanuki, Kagawa\nSapporo\nSasebo\nSatsumasendai, Kagoshima\nSatte, Saitama\nSayama\nSeiyo, Ehime\nSeki, Gifu\nSemboku, Akita\nSendai\nSennan, Osaka\nSeto, Aichi\nSetouchi, Okayama\nSettsu, Osaka\nShibata, Niigata\nShibetsu, Hokkaido\nShibukawa, Gunma\nShibushi, Kagoshima\nShijōnawate\nShiki, Saitama\nShikokuchūō\nShima, Mie\nShimabara, Nagasaki\nShimada, Shizuoka\nShimanto, Kōchi (city)\nShimoda, Shizuoka\nShimonoseki\nShimotsuke, Tochigi\nShimotsuma, Ibaraki\nShingū, Wakayama\nShinjō, Yamagata\nShinshiro\nShiogama\nShiojiri, Nagano\nShirakawa, Fukushima\nShiraoka, Saitama\nShiroi\nShiroishi, Miyagi\nShisō, Hyōgo\nShizuoka (city)\nShōbara\nShūnan\nSodegaura\nSoo, Kagoshima\nSuita\nSukagawa, Fukushima\nSukumo, Kōchi\nSumoto, Hyōgo\nSunagawa, Hokkaido\nSusaki, Kōchi\nSusono\nSuwa, Nagano\nSuzaka, Nagano\nSuzu, Ishikawa\nSuzuka, Mie\nSōja\nSōka\nSōma, Fukushima\nSōsa\nTachikawa, Tokyo\nTagajō\nTagawa, Fukuoka\nTahara, Aichi\nTainai\nTajimi\nTakahagi, Ibaraki\nTakahama, Aichi\nTakahashi, Okayama\nTakaishi, Osaka\nTakamatsu\nTakaoka, Toyama\nTakarazuka, Hyōgo\nTakasago, Hyōgo\nTakasaki\nTakashima, Shiga\nTakatsuki\nTakayama, Gifu\nTakehara, Hiroshima\nTakeo, Saga\nTaketa, Ōita\nTakikawa, Hokkaido\nTakizawa, Iwate\nTaku, Saga\nTama, Tokyo\nTamana, Kumamoto\nTamano\nTamba, Hyōgo\nTamba-Sasayama\nTamura, Fukushima\nTanabe, Wakayama\nTarumizu, Kagoshima\nTatebayashi, Gunma\nTateyama, Chiba\nTatsuno, Hyōgo\nTendō, Yamagata\nTenri, Nara\nToba, Mie\nTochigi (city)\nToda, Saitama\nToki, Gifu\nTokoname\nTokorozawa, Saitama\nTokushima (city)\nTokyo\nTomakomai\nTome, Miyagi\nTomigusuku, Okinawa\nTomioka, Gunma\nTomisato\nTomiya, Miyagi\nTonami, Toyama\nTondabayashi\nToride, Ibaraki\nTosa, Kōchi\nTosashimizu, Kōchi\nTosu, Saga\nTottori (city)\nTowada\nToyama (city)\nToyoake\nToyohashi\nToyokawa, Aichi\nToyonaka\nToyooka, Hyōgo\nToyota, Aichi\nTsu, Mie\nTsubame, Niigata\nTsuchiura\nTsugaru, Aomori\nTsukuba\nTsukubamirai, Ibaraki\nTsukumi, Ōita\nTsuru, Yamanashi\nTsuruga, Fukui\nTsurugashima, Saitama\nTsuruoka\nTsushima, Aichi\nTsushima, Nagasaki\nTsuyama\nTōgane\nTōkai, Aichi\nTōkamachi\nTōmi, Nagano\nTōno, Iwate\nTōon, Ehime\nUbe, Yamaguchi\nUda, Nara\nUeda, Nagano\nUenohara\nUji\nUki, Kumamoto\nUkiha, Fukuoka\nUnnan\nUnzen, Nagasaki\nUonuma\nUozu, Toyama\nUrasoe, Okinawa\nUrayasu\nUreshino, Saga\nUruma\nUsa, Ōita\nUshiku, Ibaraki\nUsuki, Ōita\nUtashinai\nUto, Kumamoto\nUtsunomiya\nUwajima, Ehime\nWajima, Ishikawa\nWakayama (city)\nWakkanai\nWakō, Saitama\nWarabi, Saitama\nYabu, Hyōgo\nYachimata\nYachiyo, Chiba\nYaita\nYaizu\nYamaga, Kumamoto\nYamagata (city)\nYamagata, Gifu\nYamaguchi (city)\nYamanashi (city)\nYamato, Kanagawa\nYamatokōriyama\nYamatotakada, Nara\nYame\nYanagawa, Fukuoka\nYanai, Yamaguchi\nYao, Osaka\nYashio, Saitama\nYasu, Shiga\nYasugi, Shimane\nYatomi\nYatsushiro\nYawata\nYawatahama\nYokkaichi\nYokohama\nYokosuka\nYokote, Akita\nYonago\nYonezawa, Yamagata\nYoshikawa, Saitama\nYoshinogawa, Tokushima\nYotsukaidō\nYufu\nYukuhashi, Fukuoka\nYurihonjō\nYuzawa, Akita\nYūbari, Hokkaido\nYūki, Ibaraki\nZama, Kanagawa\nZentsūji, Kagawa\nZushi, Kanagawa\nŌamishirasato\nŌbu\nŌda, Shimane\nŌdate\nŌfunato\nŌgaki\nŌita (city)\nŌkawa, Fukuoka\nŌmachi, Nagano\nŌme, Tokyo\nŌmihachiman\nŌmura, Nagasaki\nŌmuta, Fukuoka\nŌno, Fukui\nŌnojō\nŌsakasayama\nŌsaki, Miyagi\nŌshū, Iwate\nŌta, Gunma\nŌtake, Hiroshima\nŌtawara\nŌtsu\nŌtsuki, Yamanashi\nŌzu, Ehime\n".strip().splitlines()
LOCALIDADES_POR_PAIS['JP'] = CIUDADES_JAPON
LOCALIDADES_ADICIONALES_POR_PAIS = {'AD': ['les Escaldes', 'Encamp', 'Sant Julià de Lòria', 'la Massana', 'Canillo', 'Ordino'], 'AE': ['Dubai', 'Abu Dhabi', 'Sharjah', 'Al Ain City', 'Ajman', 'Dayrah', 'Ras Al Khaimah', 'Musaffah', 'Jebel Ali', 'Business Bay', 'Dubai Investments Park', 'Dubai Marina'], 'AF': ['Kabul', 'Herāt', 'Kandahār', 'Mazār-e Sharīf', 'Jalālābād', 'Kunduz', 'Ghazni', 'Balkh', 'Bagrām', 'Baghlān', 'Gardez', 'Khōst'], 'AG': ['Saint John’s', 'St. Paul Parish', 'St. George Parish', 'St. Mary Parish', 'St. Peter Parish', 'Piggotts', 'Bolands', 'Codrington', 'Parham', 'Freetown', 'Falmouth'], 'AI': ['The Valley', 'Blowing Point Village', 'East End Village', 'Sandy Hill', 'Sandy Ground Village', 'Farrington', 'George Hill', 'Island Harbour', 'North Hill Village', 'North Side', 'South Hill Village', 'Stoney Ground'], 'AL': ['Tirana', 'Durrës', 'Vlorë', 'Elbasan', 'Shkodër', 'Lushnjë', 'Berat', 'Fier-Çifçi', 'Korçë', 'Fier', 'Krujë', 'Pogradec'], 'AM': ['Yerevan', 'Malatia-Sebastia', 'Shengavit', 'Nor Nork', 'Kentron', 'Erebuni', 'Ajapnyak', 'Arabkir', 'Gyumri', 'Vanadzor', 'Kanaker-Zeytun', 'Avan'], 'AN': ['Willemstad', 'Philipsburg', 'Kralendijk'], 'AO': ['Luanda', 'Mulenvos', 'Viana', 'Kikolo', 'Maianga', 'Camama', 'Golfe', 'Calumbo', 'Hoji ya Henda', 'Lubango', 'Huambo', 'Benguela'], 'AR': ['Mar del Plata', 'San Miguel de Tucumán', 'Salta', 'Santa Fe', 'Avellaneda', 'Corrientes', 'Posadas', 'Bahía Blanca', 'Resistencia', 'Merlo', 'Quilmes', 'San Salvador de Jujuy'], 'AS': ['Pago Pago', 'Tāfuna', 'Ta`ū', 'Taulaga'], 'AT': ['Vienna', 'Linz', 'Favoriten', 'Donaustadt', 'Floridsdorf', 'Salzburg', 'Innsbruck', 'Ottakring', 'Simmering', 'Klagenfurt am Wörthersee', 'Landstraße', 'Penzing'], 'AU': ['Sydney', 'Brisbane', 'Perth', 'Adelaide', 'Gold Coast', 'Newcastle', 'Sunshine Coast', 'Central Coast', 'Logan City', 'Geelong', 'Wollongong', 'Hobart'], 'AW': ['Oranjestad', 'Noord', 'Tanki Leendert', 'Santa Cruz', 'Butucu', 'San Nicolas', 'Paradera', 'Savaneta', 'Malmok', 'Palm Beach', 'Pos Chiquito', 'Alto Vista'], 'AX': ['Mariehamn', 'Ytterby', 'Yomala'], 'AZ': ['Baku', 'Sumgayit', 'Ganja', 'Khirdalan', 'Yevlakh', 'Mingachevir', 'Naxçıvan', 'Lankaran', 'Qaraçuxur', 'Lerik', 'Şirvan', 'Sheki'], 'BA': ['Sarajevo', 'Banja Luka', 'Zenica', 'Tuzla', 'Mostar', 'Bihać', 'Ilidža', 'Lukavac', 'Bugojno', 'Brčko', 'Bijeljina', 'Prijedor'], 'BB': ['Bridgetown', 'White Hill', 'Speightstown', 'Oistins', 'Bathsheba', 'Holetown', 'Crane', 'Greenland', 'Checker Hall', 'Four Cross Roads', 'Welchman Hall'], 'BD': ['Dhaka', 'Chattogram', 'Gazipur', 'Khulna', 'Rangpur', 'Rajshahi', 'Comilla', 'Pallabi', 'Mirpur Model Thana', 'Mohammadpur', 'Hāthazāri', 'Shibganj'], 'BE': ['Brussels', 'Antwerp', 'Gent', 'Charleroi', 'Liège', 'Anderlecht', 'Schaerbeek', 'Brugge', 'Namur', 'Leuven', 'Molenbeek-Saint-Jean', 'Mons'], 'BF': ['Ouagadougou', 'Bobo-Dioulasso', 'Koudougou', 'Saaba', 'Ouahigouya', 'Kaya', 'Banfora', 'Pouytenga', 'Houndé', "Fada N'gourma", 'Nioko I', 'Dédougou'], 'BG': ['Sofia', 'Plovdiv', 'Varna', 'Burgas', 'Stara Zagora', 'Ruse', 'Pleven', 'Sliven', 'Pernik', 'Shumen', 'Dobrich', 'Blagoevgrad'], 'BH': ['Al Muharraq', 'Manama', 'Madīnat Ḩamad', 'Ar Rifā‘', 'Sitrah', 'Jidd Ḩafş', 'Dār Kulayb', 'Madīnat ‘Īsá', 'Al Ḩadd', 'Az Zallāq', 'Sanābis', 'Sār'], 'BI': ['Bujumbura', 'Gitega', 'Ngozi', 'Mpanda', 'Rumonge', 'Cibitoke', 'Kayanza', 'Cendajuru', 'Bubanza', 'Vyanda', 'Zanandore', 'Gatumba'], 'BJ': ['Cotonou', 'Abomey-Calavi', 'Porto-Novo', 'Parakou', 'Godomè', 'Abomey', 'Djougou', 'Bohicon', 'Ekpé', 'Nikki', 'Malanville', 'Kandi'], 'BL': ['Gustavia', 'Saint-Jean', 'Lorient', 'Colombier'], 'BM': ['Pembroke Parish', 'Warwick Parish', 'Sandys Parish', 'Devonshire Parish', 'Southampton Parish', 'Hamilton Parish', 'Paget Parish', "St George's Parish", "Smith's Parish", 'Hamilton'], 'BN': ['Bandar Seri Begawan', 'Sengkurong', 'Mentiri', 'Kuala Belait', 'Tutong', 'Serasa', 'Liang', 'Perumahan Negara Panchor', 'Telamba', 'Telisai', 'Kota Batu', 'Kampung Tanah Jambu'], 'BO': ['Cochabamba', 'Oruro', 'Sacaba', 'Quillacollo', 'Tarija', 'Potosí', 'Riberalta', 'Montero', 'Viacha', 'Trinidad', 'Yacuiba', 'Tiquipaya'], 'BQ': ['Kralendijk', 'Oranjestad', 'The Bottom'], 'BR': ['Belo Horizonte', 'Salvador', 'Fortaleza', 'Manaus', 'Curitiba', 'Recife', 'Goiânia', 'Belém', 'Porto Alegre', 'Guarulhos', 'Maceió', 'Campinas'], 'BS': ['Nassau', 'Lucaya', 'Freeport', 'Killarney', 'West End', 'Cooper’s Town', 'San Andros', 'George Town', 'Marsh Harbour', 'High Rock', 'Clarence Town', 'Spanish Wells'], 'BW': ['Gaborone', 'Francistown', 'Mogoditshane', 'Maun', 'Molepolole', 'Serowe', 'Tlokweng', 'Palapye', 'Mochudi', 'Mahalapye', 'Kanye', 'Selebi-Phikwe'], 'BY': ['Minsk', "Homyel'", 'Hrodna', 'Vitebsk', 'Mahilyow', 'Brest', 'Bobruysk', 'Baranovichi', 'Barysaw', 'Pinsk', 'Mazyr', 'Lida'], 'BZ': ['Belize City', 'San Ignacio', 'San Pedro', 'Orange Walk', 'Belmopan', 'Dangriga', 'Corozal', 'Santa Elena', 'Ladyville', 'Benque Viejo el Carmen', 'Bella Vista', 'Trial Farm'], 'CA': ['Montréal', 'Calgary', 'Edmonton', 'Winnipeg', 'Mississauga', 'Brampton', 'Hamilton', 'Surrey', 'Québec', 'Halifax', 'Laval', 'London'], 'CD': ['Kinshasa', 'Lubumbashi', 'Mbuji-Mayi', 'Kisangani', 'Kananga', 'Bukavu', 'Kolwezi', 'Likasi', 'Tshikapa', 'Kikwit', 'Masina', 'Mbandaka'], 'CF': ['Bangui', 'Bimbo', 'Bégoua', 'Carnot', 'Berbérati', 'Bambari', 'Bouar', 'Bossangoa', 'Kaga-Bandoro', 'Bangassou', 'Paoua', 'Bria'], 'CG': ['Brazzaville', 'Pointe-Noire', 'Dolisie', 'Nkayi', 'Kayes', 'Impfondo', 'Ouesso', 'Owando', 'Sibiti', 'Loutété', 'Bouansa', 'Gamboma'], 'CH': ['Zürich', 'Geneva', 'Basel', 'Lausanne', 'Bern', 'Winterthur', 'Luzern', 'Sankt Gallen', 'Lugano', 'Biel/Bienne', 'Zürich (Kreis 11)', 'Zürich (Kreis 3)'], 'CI': ['Abidjan', 'Abobo', 'Bouaké', 'Korhogo', 'Daloa', 'Koumassi', 'San-Pédro', 'Gagnoa', 'Yamoussoukro', 'Sinfra', 'Man', 'Marcory'], 'CK': ['Avarua', 'Arutanga', 'Amuri', 'Muri'], 'CL': ['Puente Alto', 'Maipú', 'Antofagasta', 'Viña del Mar', 'Ñuñoa', 'San Bernardo', 'Puerto Montt', 'Arica', 'Peñalolén', 'Temuco', 'Rancagua', 'Quilicura'], 'CM': ['Douala', 'Yaoundé', 'Bamenda', 'Bafoussam', 'Maroua', 'Ngaoundéré', 'Kumba', 'Nkongsamba', 'Buea', 'Kousséri', 'Bertoua', 'Limbe'], 'CN': ['Chongqing', 'Chengdu', 'Beijing', 'Guangzhou', 'Shenzhen', 'Tianjin', 'Wuhan', 'Xi’an', 'Hangzhou', 'Harbin', 'Dongguan', 'Hefei'], 'CO': ['Barranquilla', 'Kennedy', 'Cartagena', 'Cúcuta', 'Soacha', 'Bucaramanga', 'Ibagué', 'Santa Marta', 'Montería', 'Valledupar', 'Pereira', 'Manizales'], 'CR': ['San José', 'Limón', 'San Francisco', 'Alajuela', 'Liberia', 'Paraíso', 'Puntarenas', 'San Isidro', 'Curridabat', 'San Vicente', 'San Vicente de Moravia', 'Purral'], 'CU': ['Havana', 'Camagüey', 'Holguín', 'Guantánamo', 'Santa Clara', 'Almendares', 'Diez de Octubre', 'Arroyo Naranjo', 'Mantilla', 'Las Tunas', 'Bayamo', 'Boyeros'], 'CV': ['Praia', 'Mindelo', 'Espargos', 'Assomada', 'Tarrafal', 'Palmarejo', 'Porto Novo', 'Sal Rei', 'Achada Santo Antonio', 'São Filipe', 'Pedra Badejo', 'Santa Cruz'], 'CW': ['Willemstad', 'Bandariba', 'Bandabou', 'St. Michiel', 'Santa Rosa', 'Sint Michiel Liber'], 'CY': ['Nicosia', 'Limassol', 'Larnaca', 'Stróvolos', 'Famagusta', 'Káto Lakatámeia', 'Paphos', 'Kyrenia', 'Mórfou', 'Káto Polemídia', 'Aradíppou', 'Aglantziá'], 'CZ': ['Prague', 'Pilsen', 'Liberec', 'Olomouc', 'České Budějovice', 'Hradec Králové', 'Ústí nad Labem', 'Pardubice', 'Brno střed', 'Havířov', 'Zlín', 'Kladno'], 'DE': ['Hamburg', 'Köln', 'Frankfurt am Main', 'Düsseldorf', 'Stuttgart', 'Essen', 'Dortmund', 'Dresden', 'Bremen', 'Nuremberg', 'Hannover', 'Leipzig'], 'DJ': ['Djibouti', 'Balbala', 'Ali Sabih', 'Dikhil', 'Tadjoura', 'Arta', 'Obock', '‘As ‘Êla', 'Damêrdjôg'], 'DK': ['Copenhagen', 'Århus', 'Odense', 'Aalborg', 'Frederiksberg', 'Esbjerg', 'Randers', 'Kolding', 'Horsens', 'Vejle', 'Hvidovre', 'Avedøre'], 'DM': ['Roseau', 'Portsmouth', 'Marigot', 'Berekua', 'Saint Joseph', 'Wesley', 'Soufrière', 'Pointe Michel', 'Colihaut', 'Rosalie', 'Pont Cassé'], 'DO': ['Santo Domingo', 'Santiago de los Caballeros', 'Santo Domingo Oeste', 'Santo Domingo Este', 'San Pedro de Macorís', 'La Romana', 'Bella Vista', 'San Cristóbal', 'Puerto Plata', 'San Francisco de Macorís', 'Salvaleón de Higüey', 'La Vega'], 'DZ': ['Algiers', 'Oran', 'Constantine', 'Annaba', 'Blida', 'Batna', 'Bab Ezzouar', 'Djelfa', 'Sétif', 'Sidi Bel Abbes', 'Biskra', 'Tébessa'], 'EC': ['Quito', 'Guayaquil', 'Cuenca', 'Santo Domingo de los Colorados', 'Ambato', 'Portoviejo', 'Eloy Alfaro', 'Machala', 'Loja', 'Manta', 'Riobamba', 'Ibarra'], 'EE': ['Tallinn', 'Lasnamäe', 'Tartu', 'Mustamäe', 'Kesklinn', 'Põhja-Tallinn', 'Narva', 'Haabersti', 'Pärnu', 'Nõmme', 'Kohtla-Järve', 'Kristiine'], 'EG': ['Cairo', 'Alexandria', 'Giza', 'Shubrā al Khaymah', 'Port Said', 'Suez', 'Madīnat an Naşr', 'Al Mansurah', 'Al Maḩallah al Kubrá', 'Tanta', 'Assiut', 'Al Fayyum'], 'EH': ['Laayoune', 'Dakhla', 'Boujdour', 'El Marsa', 'Meharrize', 'Tichla', 'El Aargub'], 'ER': ['Asmara', 'Keren', 'Himora', 'Af’abet', 'Massawa', 'Assab', 'Mendefera', 'Barentu', 'Adi Keyh', 'Edd', 'Dek’emhāre', 'Ak’ordat'], 'ES': ['Eixample', 'Gasteiz / Vitoria', "L'Hospitalet de Llobregat", 'Latina', 'Carabanchel', 'Puente de Vallecas', 'Fuencarral', 'Sant Martí', 'Ciudad Lineal', 'Fuencarral-El Pardo', 'Terrassa', 'Badalona'], 'ET': ['Addis Ababa', 'Jijiga', 'Gonder', "Mek'ele", 'Nazrēt', 'Warder', 'Awasa', 'Bahir Dar', 'Dire Dawa', 'Dessie', 'Jimma', 'Shashamane'], 'FI': ['Espoo', 'Vantaa', 'Oulu', 'East Helsinki', 'Jyväskylä', 'Kuopio', 'Lahti', 'Pori', 'Joensuu', 'Kouvola', 'Lappeenranta', 'Vaasa'], 'FJ': ['Nasinu', 'Suva', 'Lautoka', 'Nadi', 'Labasa', 'Lami', 'Sigatoka', 'Ba', 'Tavua', 'Levuka', 'Savusavu', 'Vaileka'], 'FK': ['Stanley', 'Goose Green', 'Port Howard', 'Fox Bay'], 'FM': ['Weno', 'Tofol', 'Colonia', 'Palikir', 'Kolonia', 'Kolonia Town'], 'FO': ['Tórshavn', 'Klaksvík', 'Fuglafjørður', 'Miðvágur', 'Tvøroyri', 'Sandur'], 'FR': ['Marseille', 'Toulouse', 'Nice', 'Nantes', 'Marne La Vallée', 'Strasbourg', 'Bordeaux', 'Montpellier', 'Lille', 'Paris 15 Vaugirard', 'Rennes', 'Reims'], 'GA': ['Libreville', 'Port-Gentil', 'Franceville', 'Owendo', 'Oyem', 'Moanda', 'Ntoum', 'Lambaréné', 'Mouila', 'Akanda', 'Tchibanga', 'Bitam'], 'GB': ['London', 'Birmingham', 'Glasgow', 'Sheffield', 'Leeds', 'Edinburgh', 'Liverpool', 'Bristol', 'Cardiff', 'Leicester', 'Bradford', 'Belfast'], 'GD': ["Saint George's", 'Gouyave', 'Grenville', 'Victoria', 'Saint David’s', 'Sauteurs', 'Hillsborough'], 'GE': ['Tbilisi', 'Batumi', 'Kutaisi', 'Rustavi', 'Sokhumi', 'Gori', 'Poti', 'Zugdidi', 'Ts’khinvali', 'Stantsiya Novyy Afon', 'Marneuli', 'Khashuri'], 'GF': ['Cayenne', 'Matoury', 'Saint-Laurent-du-Maroni', 'Kourou', 'Rémire-Montjoly', 'Apatou', 'Grand-Santi', 'Macouria', 'Maripasoula', 'Mana'], 'GG': ['Saint Peter Port', 'Vale Parish', 'Saint Sampson', 'Saint Pierre du Bois Parish', 'Forest Parish', 'Castel', 'Saint Andrew', 'Saint Saviour', 'St Anne', 'St Martin', 'Torteval'], 'GH': ['Kumasi', 'Accra', 'Tamale', 'Takoradi', 'Sekondi', 'Cape Coast', 'Atsiaman', 'Ashaiman', 'Obuase', 'Tema', 'Koforidua', 'Teshi Old Town'], 'GI': ['Gibraltar', 'Reclamation Areas', 'South District'], 'GL': ['Nuuk', 'Sisimiut', 'Ilulissat', 'Qaqortoq', 'Aasiaat'], 'GM': ['Serekunda', 'Brikama', 'Bununka Kunda', 'Sukuta', 'Talinding', 'Faji Kunda', 'Bakau', 'Banjul', 'Nema Kunku', 'Farafenni', 'Bakau New Town', 'Busumbala'], 'GN': ['Conakry', 'Camayenne', 'Nzérékoré', 'Kankan', 'Manéah', 'Dixinn', 'Dubréka', 'Kindia', 'Siguiri', 'Kamsar', 'Kissidougou', 'Labé'], 'GP': ['Les Abymes', 'Baie-Mahault', 'Le Gosier', 'Petit-Bourg', 'Sainte-Anne', 'Le Moule', 'Sainte-Rose', 'Capesterre-Belle-Eau', 'Pointe-à-Pitre', 'Lamentin', 'Saint-François', 'Basse-Terre'], 'GQ': ['Bata', 'Malabo', 'Ebebiyin', 'Añisoc', 'Aconibe', 'Luba', 'Evinayong', 'Rebola', 'Abaamang', 'Mongomo', 'Aual', 'Mikomeseng'], 'GR': ['Athens', 'Thessaloníki', 'Pátra', 'Piraeus', 'Lárisa', 'Peristéri', 'Irákleion', 'Kallithéa', 'Acharnés', 'Kalamariá', 'Níkaia', 'Glyfáda'], 'GT': ['Guatemala City', 'Villa Nueva', 'Mixco', 'Cobán', 'Quetzaltenango', 'Jalapa', 'Escuintla', 'Villa Canales', 'Jutiapa', 'Chichicastenango', 'San Juan Sacatepéquez', 'Petapa'], 'GU': ['Dededo Village', 'Yigo Village', 'Tamuning', 'Tamuning-Tumon-Harmon Village', 'Mangilao Village', 'Barrigada Village', 'Santa Rita Village', 'Mongmong-Toto-Maite Village', 'Chalan Pago-Ordot Village', 'Yona Village', 'Apotgan', 'Agana Heights Village'], 'GW': ['Bissau', 'Bairro Militar', 'Gabú', 'Contumo', 'Reino de Bandim', 'Missira', 'Bafatá', 'Reino de Antula', 'Quelele', 'Plaque', 'Luanda', 'Sintra-Nema'], 'GY': ['Georgetown', 'Linden', 'New Amsterdam', 'Anna Regina', 'Corriverton', 'Bartica', 'Tuschen', 'Rose Hall', 'Mabaruma', 'Skeldon', 'Rosignol', 'Mahdia'], 'HN': ['Tegucigalpa', 'San Pedro Sula', 'Danlí', 'La Ceiba', 'Puerto Cortez', 'Catacamas', 'Choloma', 'Siguatepeque', 'Olanchito', 'Tocoa', 'El Progreso', 'Santa Cruz de Yojoa'], 'HR': ['Zagreb', 'Split', 'Rijeka', 'Osijek', 'Zadar', 'Sesvete', 'Pula', 'Slavonski Brod', 'Karlovac', 'Centar', 'Varaždin', 'Šibenik'], 'HT': ['Port-au-Prince', 'Carrefour', 'Delmas', 'Pétionville', 'Port-de-Paix', 'Saint-Marc', 'Cité Soleil', 'Croix-des-Bouquets', 'Dessalines', 'Jacmel', 'Cap-Haïtien', 'Léogâne'], 'HU': ['Pest', 'Buda', 'Szeged', 'Miskolc', 'Pécs', 'Budapest XI. kerület', 'Zugló', 'Győr', 'Budapest III. kerület', 'Nyíregyháza', 'Budapest XIII. kerület', 'Kecskemét'], 'ID': ['Jakarta', 'Bekasi', 'Medan', 'Depok', 'Tangerang', 'Palembang', 'Semarang', 'Makassar', 'South Tangerang', 'Batam', 'Jepara', 'Pekanbaru'], 'IE': ['South Dublin', 'Limerick', 'Tallaght', 'Waterford', 'Drogheda', 'Dundalk', 'Swords', 'Navan', 'Bray', 'Dún Laoghaire', 'Ennis', 'Carlow'], 'IL': ['Jerusalem', 'West Jerusalem', 'Haifa', 'Rishon LeTsiyyon', 'Petaẖ Tiqva', 'Netanya', 'Ashdod', 'Bnei Brak', 'H̱olon', 'Beersheba', 'Ramat Gan', 'Reẖovot'], 'IM': ['Douglas', 'Ramsey', 'Peel', 'Port Erin', 'Castletown', 'Laxey', 'Andreas', 'Ballabeg', 'Ballasalla', 'Ballaugh', 'Bride', 'Crosby'], 'IN': ['Mumbai', 'Delhi', 'Bengaluru', 'Hyderabad', 'Ahmedabad', 'Chennai', 'Kolkata', 'Surat', 'Pune', 'Jaipur', 'Kanpur', 'Navi Mumbai'], 'IQ': ['Baghdad', 'Al Mawşil al Jadīdah', 'Mosul', 'Erbil', 'Basrah', 'Karbala', 'Sadr City', 'Kirkuk', 'Abū Ghurayb', 'Sulaymaniyah', 'Nasiriyah', 'Najaf'], 'IR': ['Tehran', 'Mashhad', 'Isfahan', 'Karaj', 'Tabriz', 'Shiraz', 'Qom', 'Ahvaz', 'Kermanshah', 'Rasht', 'Kerman', 'Orūmīyeh'], 'IS': ['Reykjavík', 'Kópavogur', 'Hafnarfjörður', 'Reykjanesbær', 'Keflavík', 'Mosfellsbær', 'Garðabær', 'Selfoss', 'Akranes', 'Ísafjörður', 'Sauðárkrókur', 'Egilsstaðir'], 'IT': ['Rome', 'Naples', 'Turin', 'Palermo', 'Genoa', 'Bologna', 'Florence', 'Bari', 'Catania', 'Verona', 'Messina', 'Trieste'], 'JE': ['Saint Helier', 'St Lawrence', 'Le Hocq'], 'JM': ['Kingston', 'New Kingston', 'Spanish Town', 'Portmore', 'Montego Bay', 'Mandeville', 'May Pen', 'Ocho Rios', 'Old Harbour', 'Linstead', 'Half Way Tree', 'Barrett Town'], 'JO': ['Amman', 'Zarqa', 'Irbid', 'Russeifa', 'Ḩayy Khildā', 'Khuraybat as Sūq', 'Wādī as Sīr', 'Ar Ramthā', 'Ṣuwayliḥ', '‘Ajlūn', 'As Salţ', 'Aqaba'], 'JP': ['Kawasaki', 'Saitama', 'Chiba', 'Setagaya', 'Niigata', 'Ōta', 'Aihara', 'Edogawe', 'Adachi', 'Shizuoka', 'Honchō', 'Kawaguchi'], 'KE': ['Nairobi', 'Kakamega', 'Mombasa', 'Nakuru', 'Ruiru', 'Eldoret', 'Kisumu', 'Kikuyu', 'Thika', 'Naivasha', 'Karuri', 'Matuga'], 'KG': ['Bishkek', 'Osh', 'Manas', 'Karakol', 'Tokmok', 'Uzgen', 'Kara-Balta', 'Balykchy', 'Naryn', 'Bazar-Korgon', 'Talas', 'Razzakov'], 'KH': ['Phnom Penh', 'Takeo', 'Siem Reap', 'Battambang', 'Paoy Paet', 'Dangkao', 'Kampong Chhnang', 'Sihanoukville', 'Preaek Prasab', 'Kampong Cham', 'Anlong Veaeng', 'Pursat'], 'KI': ['Tarawa', 'Betio Village', 'Bikenibeu Village'], 'KM': ['Moroni', 'Moutsamoudou', 'Fomboni', 'Tsimbeo', 'Domoni', 'Mirontsi', 'Adda-Douéni', 'Ouani', 'Nkourani', 'Sima', 'Koni-Djodjo', 'Moya'], 'KN': ['Basseterre', 'Sandy Point Town', 'Fig Tree', 'Market Shop', 'Saint Paul’s', 'Middle Island', 'Nicola Town', 'Trinity', 'Charlestown', 'Cayon', 'Dieppe Bay Town', 'Monkey Hill'], 'KP': ['Pyongyang', 'Hamhŭng', 'Namp’o', 'Sunch’ŏn', 'Hŭngnam', 'Kaesŏng', 'Wŏnsan', 'Chongjin', 'Man’gyŏngdae-ri', 'Kaech’ŏn', 'Sariwŏn-si', 'Sinŭiju'], 'KR': ['Seoul', 'Daegu', 'Daejeon', 'Gwangju', 'Suwon', 'Ulsan', 'Goyang-si', 'Changwon', 'Seongnam-si', 'Cheongju-si', 'Bucheon-si', 'Cheonan'], 'KW': ['Al Aḩmadī', 'Ḩawallī', 'As Sālimīyah', 'Şabāḩ as Sālim', 'Al Farwānīyah', 'Al Faḩāḩīl', 'Kuwait City', 'Ar Rumaythīyah', 'Ar Riqqah', 'Salwá', 'Al Manqaf', 'Ar Rābiyah'], 'KY': ['George Town', 'West Bay', 'Bodden Town', 'Channel Land', 'Midland Acres', 'Further Ground', 'The Mountain', 'North Sound Estates', 'Breakers', 'Frank Sound', 'Whitehall Estates', 'North Ward'], 'KZ': ['Almaty', 'Astana', 'Shymkent', 'Aktobe', 'Karagandy', 'Taraz', 'Kyzylorda', 'Oral', 'Pavlodar', 'Ust-Kamenogorsk', 'Semey', 'Atyrau'], 'LA': ['Vientiane', 'Savannakhet', 'Thakhèk', 'Pakse', 'Ban Khoan', 'Xam Nua', 'Luang Prabang', 'Muang Phônsavan', 'Ban Xénô', 'Muang Xay', 'Vang Vieng', 'Muang Sing'], 'LB': ['Beirut', 'Ra’s Bayrūt', 'Tripoli', 'Sidon', 'Tyre', 'Aley', 'Nabatîyé et Tahta', 'Habboûch', 'Jounieh', 'Zahlé', 'Aarsâl', 'Ghazieh'], 'LC': ['Gros Islet', 'Castries', 'Bisee', 'Dennery', 'Laborie', 'Choiseul', 'Vieux Fort', 'Micoud', 'Soufrière', 'Anse La Raye'], 'LI': ['Schaan', 'Triesen', 'Vaduz', 'Balzers', 'Eschen', 'Mauren', 'Triesenberg', 'Ruggell', 'Gamprin', 'Schellenberg', 'Planken'], 'LK': ['Colombo', 'Dehiwala-Mount Lavinia', 'Maharagama', 'Jaffna', 'Moratuwa', 'Negombo', 'Pita Kotte', 'Sri Jayewardenepura Kotte', 'Kandy', 'Trincomalee', 'Kalmunai', 'Galle'], 'LR': ['Monrovia', 'Gbarnga', 'Buchanan', 'Ganta', 'Kakata', 'Zwedru', 'Harbel', 'Harper', 'Pleebo City', 'Foya Kamara', 'New Yekepa', 'Voinjama'], 'LS': ['Maseru', 'Maputsoe', "Mohale's Hoek", 'Mafeteng', 'Hlotse', 'Butha-Buthe', 'Mabote', 'Quthing', 'Teyateyaneng', 'Qacha’s Nek', 'Thaba-Tseka', 'Mokhotlong'], 'LT': ['Vilnius', 'Kaunas', 'Klaipėda', 'Šiauliai', 'Panevėžys', 'Dainava (Kaunas)', 'Alytus', 'Šilainiai', 'Eiguliai', 'Antakalnis', 'Fabijoniškės', 'Naujoji Vilnia'], 'LU': ['Luxembourg', 'Esch-sur-Alzette', 'Dudelange', 'Bonnevoie-Sud', 'Belair', 'Limpertsberg', 'Gare', 'Kirchberg', 'Gasperich', 'Belvaux', 'Schifflange', 'Walferdange'], 'LV': ['Riga', 'Daugavpils', 'Liepāja', 'Jelgava', 'Jūrmala', 'Ventspils', 'Rēzekne', 'Valmiera', 'Ogre', 'Jēkabpils', 'Mārupe', 'Salaspils'], 'LY': ['Tripoli', 'Benghazi', 'Misratah', 'Zliten', 'Al Khums', 'Az Zāwīyah', 'Zawiya', 'Janzūr', 'Sabha', 'Tobruk', 'Ajdabiya', 'Al Ajaylat'], 'MA': ['Fes', 'Tangier', 'Marrakesh', 'Salé', 'Agadir', 'Meknes', 'Oujda', 'Kenitra', 'Tétouan', 'Al Hoceïma', 'Temara', 'Safi'], 'MC': ['Monaco', 'Monte-Carlo', 'La Condamine', 'La Rousse', 'Jardin Exotique'], 'MD': ['Chisinau', 'Tiraspol', 'Bălţi', 'Bender', 'Rîbniţa', 'Cahul', 'Ungheni', 'Soroca', 'Durleşti', 'Orhei', 'Dubăsari', 'Comrat'], 'ME': ['Podgorica', 'Nikšić', 'Herceg Novi', 'Pljevlja', 'Budva', 'Bar', 'Bijelo Polje', 'Cetinje', 'Berane', 'Ulcinj', 'Rožaje', 'Tivat'], 'MF': ['Grand-Case', 'Concordia', 'Marigot'], 'MG': ['Antananarivo', 'Toamasina', 'Antsirabe', 'Mahajanga', 'Fianarantsoa', 'Toliara', 'Antsiranana', 'Sambava', 'Imerintsiatosika', 'Antalaha', 'Tôlanaro', 'Antanifotsy'], 'MH': ['Majuro', 'Dalap-Uliga-Dorrit', 'Ebaye', 'Arno', 'Jabor', 'Wotje', 'Mili', 'Namdrik', 'Ebon', 'Kili', 'Likiep', 'Ailuk'], 'MK': ['Skopje', 'Kumanovo', 'Prilep', 'Bitola', 'Čair', 'Tetovo', 'Kisela Voda', 'Veles', 'Gostivar', 'Shtip', 'Centar Župa', 'Ohrid'], 'ML': ['Bamako', 'Sikasso', 'Koutiala', 'Ségou', 'Kayes', 'Mopti', 'Kalaban-Koro', 'Gao', 'Kati', 'San', 'Bougouni', 'Timbuktu'], 'MM': ['Yangon', 'Mandalay', 'Nay Pyi Taw', 'Hlaingthaya', 'Mawlamyine', 'Kalemyo', 'Insein', 'Bago', 'Amarapura', 'Pathein', 'Yawnghwe', 'Monywa'], 'MN': ['Ulan Bator', 'Erdenet', 'Darhan', 'Choibalsan', 'Nalayh', 'Mörön', 'Bayanhongor', 'Ulaangom', 'Khovd', 'Arvayheer', 'Ölgii', 'Bogd'], 'MP': ['Saipan', 'San Jose Village'], 'MQ': ['Fort-de-France', 'Le Lamentin', 'Le Robert', 'Sainte-Marie', 'Le François', 'Ducos', 'Saint-Joseph', 'La Trinité', 'Rivière-Pilote', 'Le Gros-Morne', 'Sainte-Luce', 'Saint-Esprit'], 'MR': ['Nouakchott', 'Nouadhibou', 'Kiffa', 'Dar Naim', 'Néma', 'Mbera', 'Ksar', 'Kaédi', 'Zouérat', 'Tevragh Zeina', 'Bougadoum', 'Sélibaby'], 'MS': ['Brades', 'Plymouth', 'Saint Peters'], 'MT': ['San Pawl il-Baħar', 'Birkirkara', 'Mosta', 'Sliema', 'Qormi', 'Żabbar', 'Naxxar', 'San Ġwann', 'Swieqi', 'San Ġiljan', 'Imsida', 'Birżebbuġa'], 'MU': ['Port Louis', 'Vacoas', 'Beau Bassin-Rose Hill', 'Curepipe', 'Quatre Bornes', 'Triolet', 'Goodlands', 'Bel Air Rivière Sèche', 'Bambous', 'Centre de Flacq', 'Mahébourg', 'Saint Pierre'], 'MV': ['Male', 'Fuvahmulah', 'Hithadhoo', 'Kulhudhuffushi', 'Thinadhoo', 'Naifaru', 'Dhihdhoo', 'Viligili', 'Funadhoo', 'Eydhafushi', 'Mahibadhoo', 'Fonadhoo'], 'MW': ['Lilongwe', 'Blantyre', 'Mzuzu', 'Zomba', 'Karonga', 'Kasungu', 'Mangochi', 'Salima', 'Liwonde', 'Balaka', 'Dedza', 'Nkhotakota'], 'MX': ['Mexico City', 'Tijuana', 'Iztapalapa', 'Puebla', 'Ecatepec de Morelos', 'Santiago de Querétaro', 'León de los Aldama', 'Ciudad Juárez', 'Zapopan', 'Mérida', 'Gustavo Adolfo Madero', 'Ciudad Nezahualcoyotl'], 'MY': ['Kuala Lumpur', 'Johor Bahru', 'Kampung Baru Subang', 'Petaling Jaya', 'Ipoh', 'Shah Alam', 'Subang Jaya', 'Bukit Rahman Putra', 'Pelentong', 'Malacca', 'Iskandar Puteri', 'Kota Bharu'], 'MZ': ['Maputo', 'Matola', 'Nampula', 'Beira', 'Chimoio', 'Tete', 'Quelimane', 'Lichinga', 'Nacala', 'Pemba', 'Mocuba', 'Gurúè'], 'NA': ['Windhoek', 'Rundu', 'Walvis Bay', 'Swakopmund', 'Oshakati', 'Rehoboth', 'Katima Mulilo', 'Otjiwarongo', 'Ondangwa', 'Okahandja', 'Grootfontein', 'Ongwediva'], 'NC': ['Nouméa', 'Mont-Dore', 'Dumbéa', 'Païta', 'Wé', 'Vallée des Colons', 'Tadine', 'Magenta', 'Rivière-Salée', 'Bourail', 'Poindimié', 'Koné'], 'NE': ['Niamey', 'Maradi', 'Zinder', 'Tahoua', 'Agadez', 'Arlit', 'Alaghsas', 'Birni N Konni', 'Dosso', 'Gaya', 'Tessaoua', 'Diffa'], 'NF': ['Kingston', 'Burnt Pine'], 'NG': ['Ibadan', 'Abuja', 'Port Harcourt', 'Kaduna', 'Benin City', 'Onitsha', 'Aba', 'Maiduguri', 'Ilorin', 'Jos', 'Sokoto', 'Zaria'], 'NI': ['Managua', 'León', 'Masaya', 'Chinandega', 'Matagalpa', 'Estelí', 'Granada', 'Mateare', 'Jinotega', 'El Viejo', 'Nueva Guinea', 'Ciudad Sandino'], 'NL': ['Rotterdam', 'The Hague', 'Utrecht', 'Groningen', 'Eindhoven', 'Tilburg', 'Breda', 'Nijmegen', 'Almere Stad', 'Haarlem', 'Arnhem', "'s-Hertogenbosch"], 'NO': ['Stavanger', 'Kristiansand', 'Drammen', 'Lillestrøm', 'Sandnes', 'Fredrikstad', 'Sandefjord', 'Asker', 'Sarpsborg', 'Tønsberg', 'Ålesund', 'Skien'], 'NP': ['Kathmandu', 'Pokhara', 'Bharatpur', 'Pātan', 'Birgañj', 'Biratnagar', 'Dhangaḍhi̇̄', 'Hetauda', 'Janakpur', 'Butwāl', 'Dharān', 'Nepalgunj'], 'NR': ['Yangor', 'Yaren', 'Baiti', 'Anabar', 'Anibare', 'Uaboe', 'Ijuw'], 'NU': ['Alofi', 'Hakupu', 'Avatele', 'Mutalau', 'Tuapa'], 'NZ': ['Manukau City', 'North Shore', 'Hamilton', 'Tauranga', 'Dunedin', 'Lower Hutt', 'Palmerston North', 'New Plymouth', 'Hastings', 'Napier', 'Rotorua', 'Porirua'], 'OM': ['Muscat', 'Seeb', 'Bawshar', '‘Ibrī', 'Şalālah', 'Şaḩam', 'Rustaq', 'Sohar', 'As Suwayq', 'Barkā’', 'Samā’il', 'Al Buraymī'], 'PA': ['Panama City', 'San Miguelito', 'Juan Díaz', 'David', 'Colón', 'Arraiján', 'Las Cumbres', 'La Chorrera', 'Pedregal', 'Tocumen', 'Santiago de Veraguas', 'Parque Lefevre'], 'PE': ['Callao', 'Trujillo', 'Piura', 'Chiclayo', 'Huancayo', 'Iquitos', 'Pucallpa', 'Chimbote', 'Tacna', 'Ica', 'Santiago de Surco', 'Juliaca'], 'PF': ['Faaa', 'Papeete', 'Punaauia', 'Pirae', 'Mahina', 'Paea', 'Papao', 'Arue', 'Vaitoare', 'Afaahiti', 'Uturoa', 'Taiohae'], 'PG': ['Port Moresby', 'Lae', 'Arawa', 'Mount Hagen', 'Popondetta', 'Madang', 'Kokopo', 'Mendi', 'Kimbe', 'Goroka', 'Wewak', 'Bulolo'], 'PH': ['Quezon City', 'Caloocan', 'Taguig', 'Budta', 'Malingao', 'Zamboanga', 'Cebu City', 'Antipolo', 'Pasig City', 'Cagayan de Oro', 'Valenzuela', 'General Santos'], 'PK': ['Lahore', 'Karachi', 'Peshawar', 'Faisalabad', 'Rawalpindi', 'Gujranwala', 'Multan', 'Hyderabad', 'Quetta', 'Bannu', 'Sargodha', 'Sialkot'], 'PL': ['Warsaw', 'Kraków', 'Wrocław', 'Łódź', 'Poznań', 'Szczecin', 'Lublin', 'Bydgoszcz', 'Białystok', 'Katowice', 'Gdynia', 'Częstochowa'], 'PM': ['Saint-Pierre', 'Miquelon'], 'PR': ['San Juan', 'Bayamón', 'Carolina', 'Ponce', 'Arecibo', 'Caguas', 'Guaynabo', 'Trujillo Alto', 'Mayagüez', 'Fajardo', 'Levittown', 'Vega Baja'], 'PS': ['East Jerusalem', 'Gaza', 'Khān Yūnis', 'Jabālyā', 'Hebron', 'Nablus', 'Rafaḩ', 'Dayr al Balaḩ', 'Bayt Lāhyā', 'Battir', 'Ţūlkarm', 'Ramallah'], 'PT': ['Lisbon', 'Porto', 'Braga', 'Amadora', 'Leiria', 'Setúbal', 'Funchal', 'Viseu', 'Queluz', 'Cacém', 'Aveiro', 'Vila Nova de Gaia'], 'PW': ['Koror', 'Koror Town', 'Kloulklubed', 'Ulimang', 'Mengellang', 'Ngchesar Hamlet', 'Melekeok Village', 'Ngchemiangel', 'Ngerkeai', 'Ngardmau', 'Angaur State', 'Kayangel'], 'PY': ['Asunción', 'Ciudad del Este', 'San Lorenzo', 'Capiatá', 'Lambaré', 'Fernando de la Mora', 'Limpio', 'Nemby', 'Pedro Juan Caballero', 'Encarnación', 'Mariano Roque Alonso', 'Itauguá'], 'QA': ['Doha', 'Ar Rayyān', 'Lusail', 'Al Maţār al ‘Atīq', 'Al Manşūrah', 'Az̧ Z̧a‘āyin', 'Madīnat Khalīfah', 'An Najmah', 'Al ‘Unayzah', 'Umm Ghuwaylīnah', 'As Sadd', 'Farīj al Amīr'], 'RO': ['Bucharest', 'Sector 3', 'Iaşi', 'Sector 6', 'Constanţa', 'Sector 2', 'Sector 4', 'Cluj-Napoca', 'Sector 5', 'Braşov', 'Timişoara', 'Craiova'], 'RS': ['Belgrade', 'Niš', 'Novi Sad', 'Novi Beograd', 'Zemun', 'Kragujevac', 'Čačak', 'Subotica', 'Leskovac', 'Novi Pazar', 'Kraljevo', 'Zrenjanin'], 'RU': ['Moscow', 'Saint Petersburg', 'Yekaterinburg', 'Nizhniy Novgorod', 'Kazan', 'Chelyabinsk', 'Omsk', 'Samara', 'Rostov-on-Don', 'Ufa', 'Krasnoyarsk', 'Voronezh'], 'RW': ['Kigali', 'Gisenyi', 'Musanze', 'Nyagatare', 'Gitarama', 'Muhanga', 'Butare', 'Kibuye', 'Rwamagana', 'Kibungo', 'Cyangugu', 'Shyorongi'], 'SA': ['Jeddah', 'Riyadh', 'Makkah', 'Madinah', 'Dammam', 'Sulţānah', 'Buraydah', 'Ta’if', 'Tabuk', "Ha'il", 'Najrān', 'Al Kharj'], 'SB': ['Honiara', 'Panatina', 'Nggosi', 'Tandai', "Kola'a", 'Vura', 'Malango', 'Vavaea', 'Noro', 'Gizo', 'Auki', 'Mbumburu'], 'SC': ['Victoria', 'Cascade', 'Perseverance', 'Baie Sainte Anne', 'Anse Boileau', 'Bel Ombre', 'Beau Vallon', 'Anse Royale', 'Port Glaud', 'Takamaka', 'La Passe'], 'SD': ['Khartoum', 'Omdurman', 'Khartoum North', 'Nyala', 'Port Sudan', 'Kassala', 'El Obeid', 'Al Qadarif', 'Kosti', 'Wad Medani', 'El Daein', 'El Fasher'], 'SE': ['Stockholm', 'Gothenburg', 'Uppsala', 'Linköping', 'Örebro', 'Sollentuna', 'Umeå', 'Västerås', 'Södermalm', 'Jönköping', 'Helsingborg', 'Norrköping'], 'SG': ['Singapore', 'Bedok New Town', 'Ulu Bedok', 'Sengkang New Town', 'Tampines Estate', 'Jurong Town', 'Tampines New Town', 'Woodlands', 'Jurong West', 'Yishun New Town', 'Hougang New Town', 'Punggol'], 'SI': ['Ljubljana', 'Maribor', 'Celje', 'Kranj', 'Koper', 'Novo Mesto', 'Velenje', 'Ptuj', 'Trbovlje', 'Kamnik', 'Jesenice', 'Domžale'], 'SJ': ['Longyearbyen', 'Olonkinbyen'], 'SK': ['Bratislava', 'Košice', 'Petržalka', 'Nitra', 'Prešov', 'Žilina', 'Banská Bystrica', 'Trnava', 'Trenčín', 'Martin', 'Poprad', 'Staré Mesto'], 'SL': ['Freetown', 'Kenema', 'Bo', 'Koidu', 'Makeni', 'Waterloo', 'Port Loko', 'Njala', 'Lunsar', 'Goderich', 'Kabala', 'Segbwema'], 'SM': ['Serravalle', 'Dogana', 'Valdragone', 'Borgo Maggiore', 'San Marino', 'Domagnano', 'Fiorentino', 'Acquaviva', 'Faetano', 'Poggio di Chiesanuova', 'Monte Giardino'], 'SN': ['Dakar', 'Pikine', 'Touba', 'Guédiawaye', 'Thiès', 'Kaolack', 'Rufisque', 'Mbour', 'Saint-Louis', 'Thiès Nones', 'Rufisque est', 'Ziguinchor'], 'SO': ['Mogadishu', 'Borama', 'Hargeysa', 'Berbera', 'Kismayo', 'Marka', 'El Dibir', 'Ruqi', 'Baidoa', 'Cabudwaaq', 'Burao', 'Kaambooni'], 'SR': ['Paramaribo', 'Blauwgrond', 'Latour', 'Pontbuiten', 'Rainville', 'Flora', 'Welgelegen', 'Lelydorp', 'Munder Buiten', 'Beekhuizen', 'Weg naar Zee', 'Tammenga'], 'SS': ['Juba', 'Winejok', 'Yei', 'Malakal', 'Wau', 'Kuacjok', 'Pajok', 'Gogrial', 'Yambio', 'Aweil', 'Rumbek', 'Bor'], 'ST': ['São Tomé', 'Neves', 'Água Izé', 'Folha Fede', 'Santo António'], 'SV': ['San Salvador', 'Soyapango', 'San Miguel', 'Santa Ana', 'Mejicanos', 'Santa Tecla', 'Apopa', 'Delgado', 'Sonsonate', 'San Marcos', 'Usulután', 'Cojutepeque'], 'SX': ['Cul de Sac', 'Lower Prince’s Quarter', 'Koolbaai', 'Little Bay', 'Philipsburg'], 'SY': ['Aleppo', 'Damascus', 'Homs', 'Latakia', 'Ar Raqqah', 'Ḩamāh', 'Ţarţūs', 'Al Ḩasakah', 'Deir ez-Zor', 'Al Qāmishlī', 'Al Bāb', 'Idlib'], 'SZ': ['Manzini', 'Mbabane', 'Malkerns', 'Nhlangano', 'Mhlume', 'Hluti', 'Big Bend', 'Siteki', 'Piggs Peak', 'Lobamba'], 'TC': ['Providenciales', 'Cockburn Town'], 'TD': ["N'Djamena", 'Moundou', 'Abéché', 'Sarh', 'Kelo', 'Am Timan', 'Doba', 'Pala', 'Bongor', 'Goz Beida', 'Koumra', 'Mongo'], 'TG': ['Lomé', 'Sokodé', 'Kara', 'Atakpamé', 'Kpalimé', 'Bassar', 'Dapaong', 'Tsévié', 'Aného', 'Mango', 'Anié', 'Notsé'], 'TH': ['Samut Prakan', 'Mueang Nonthaburi', 'Chon Buri', 'Phra Pradaeng', 'Bang Khae', 'Hat Yai', 'Pak Kret', 'Sai Mai', 'Si Racha', 'Latkrabang', 'Watthana', 'Khlong Sam Wa'], 'TJ': ['Dushanbe', 'Isfara', 'Istaravshan', 'Kŭlob', 'Konibodom', 'Khujand', 'Bokhtar', 'Qayroqqum', 'Vahdat', 'Tursunzoda', 'Buston', 'Panjakent'], 'TK': ['Nukunonu', 'Atafu Village', 'Fale old settlement'], 'TL': ['Dili', 'Maliana', 'Suai', 'Likisá', 'Aileu', 'Lospalos', 'Atsabe', 'Maubara', 'Baukau', 'Venilale', 'Ainaro', 'Hatoudo'], 'TM': ['Ashgabat', 'Türkmenabat', 'Daşoguz', 'Mary', 'Türkmenbaşy', 'Balkanabat', 'Bayramaly', 'Tejen', 'Gyzylarbat', 'Magdanly', 'Boldumsaz', 'Abadan'], 'TN': ['Tunis', 'Sfax', 'Sousse', 'Sukrah', 'Kairouan', 'Bizerte', 'Sīdī Ḥusayn', 'Sakiet ed Daier', 'El Mourouj', 'Aryanah', 'Gabès', 'Hammamet'], 'TO': ['Nuku‘alofa', 'Neiafu', 'Pangai', "'Ohonua", 'Hihifo'], 'TR': ['Istanbul', 'Bursa', 'İzmir', 'Gaziantep', 'Diyarbakır', 'Adana', 'Kayseri', 'Konya', 'Antalya', 'Esenyurt', 'Eskişehir', 'Çankaya'], 'TT': ['Chaguanas', 'Mon Repos', 'San Fernando', 'Port of Spain', 'Rio Claro', 'Arima', 'Marabella', 'Diego Martin', 'Laventille', 'Point Fortin', 'Tunapuna', 'Scarborough'], 'TV': ['Funafuti', 'Savave Village', 'Tanrake Village', 'Toga Village', 'Asau Village', 'Kulia Village'], 'TW': ['New Taipei City', 'Taichung', 'Tainan', 'Banqiao', 'Taoyuan', 'Hsinchu', 'Keelung', 'Fengshan', 'Neihu', 'Chiayi City', 'Yongkang', 'Chang-hua'], 'TZ': ['Dar es Salaam', 'Mwanza', 'Dodoma', 'Zanzibar', 'Arusha', 'Mbeya', 'Morogoro', 'Kahama', 'Tanga', 'Geita', 'Tabora', 'Sumbawanga'], 'UA': ['Kharkiv', 'Dnipro', 'Donetsk', 'Lviv', 'Zaporizhzhya', 'Kryvyy Rih', 'Sevastopol', 'Mykolayiv', 'Vinnytsya', 'Saltivka', 'Luhansk', 'Desna'], 'UG': ['Kampala', 'Nansana', 'Kira', 'Bunamwaya', 'Kyengera', 'Kasangati', 'Mbarara', 'Njeru', 'Mukono', 'Gulu', 'Kajansi', 'Katabi'], 'US': ['New York City', 'Brooklyn', 'Chicago', 'Queens', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'Manhattan', 'San Diego', 'The Bronx', 'Dallas'], 'UY': ['Montevideo', 'Salto', 'Maldonado', 'Rivera', 'Paysandú', 'Las Piedras', 'Tacuarembó', 'Melo', 'Artigas', 'Mercedes', 'Durazno', 'Minas'], 'UZ': ['Tashkent', 'Andijon', 'Namangan', 'Samarkand', 'Yunusobod', 'Nukus', 'Fergana', 'Bukhara', 'Qarshi', 'Chilanzar', 'Qo‘qon', 'Marg‘ilon'], 'VA': ['Vatican City'], 'VC': ['Kingstown', 'Calliaqua', 'Georgetown', 'Barrouallie', 'Port Elizabeth', 'Chateaubelair', 'Layou'], 'VE': ['Barquisimeto', 'Ciudad Guayana', 'Barcelona', 'Maturín', 'Maracay', 'Ciudad Bolívar', 'Cumaná', 'Barinas', 'Puerto La Cruz', 'Petare', 'Cabimas', 'Turmero'], 'VG': ['Road Town', 'Spanish Town', 'The Settlement'], 'VI': ['Saint Croix', 'Charlotte Amalie', 'Tutu', 'Cruz Bay'], 'VN': ['Ho Chi Minh City', 'Haiphong', 'Cần Thơ', 'Huế', 'Biên Hòa', 'Thanh Hóa', 'Vinh', 'Thuận An', 'Nha Trang', 'Chợ Lớn', 'Bình Thạnh', 'Thủ Đức'], 'VU': ['Port-Vila', 'Luganville', 'Isangel', 'Sola', 'Lakatoro', 'Saratamata'], 'WF': ['Mata-Utu', 'Leava', 'Alo'], 'WS': ['Apia', 'Palauli', 'Vaitele', 'Asau', 'Mulifanua', 'Afega', 'Leulumoega', 'Safotu', 'Lufilufi', 'Vailoa', 'Samamea', 'Safotulafai'], 'YE': ['Sanaa', 'Aden', 'Taiz', 'Ibb', 'Al Ḩudaydah', 'Mukalla', 'Dhamār', '‘Amrān', 'Sayyān', 'Zabīd', "Sa'dah", 'Bājil'], 'ZA': ['Johannesburg', 'Cape Town', 'Durban', 'Soweto', 'Gqeberha', 'Soshanguve', 'Pietermaritzburg', 'Evaton', 'Benoni', 'Bloemfontein', 'Thembisa', 'East London'], 'ZM': ['Lusaka', 'Kitwe', 'Ndola', 'Chipata', 'Solwezi', 'Kabwe', 'Chingola', 'Luanshya', 'Kasama', 'Livingstone', 'Mansa', 'Mufulira'], 'ZW': ['Harare', 'Bulawayo', 'Chitungwiza', 'Mutare', 'Epworth', 'Gweru', 'Kwekwe', 'Kadoma', 'Ruwa', 'Chinhoyi', 'Masvingo', 'Norton']}
for _codigo_localidad, _localidades_adicionales in LOCALIDADES_ADICIONALES_POR_PAIS.items():
    LOCALIDADES_POR_PAIS.setdefault(_codigo_localidad, []).extend(_localidades_adicionales)
TIPOS_CANCER = ['cáncer de mama', 'cáncer de pulmón', 'cáncer colorrectal', 'cáncer de piel (melanoma)', 'cáncer de piel (no melanoma)', 'cáncer de páncreas', 'cáncer de hígado', 'cáncer de estómago', 'cáncer de esófago', 'cáncer de riñón', 'cáncer de vejiga', 'cáncer de tiroides', 'cáncer de cerebro', 'leucemia', 'linfoma de Hodgkin', 'linfoma no Hodgkin', 'mieloma múltiple', 'cáncer de hueso', 'cáncer de boca', 'cáncer de garganta', 'cáncer de laringe', 'cáncer de nasofaringe', 'cáncer de vesícula biliar', 'cáncer de vías biliares', 'cáncer de intestino delgado', 'cáncer de recto', 'cáncer de ano', 'mesotelioma', 'sarcoma', 'neuroblastoma', 'retinoblastoma', 'tumor carcinoide', 'cáncer de glándulas salivales']
TIPOS_CANCER_POR_GENERO = {'F': ['cáncer de ovario', 'cáncer de útero', 'cáncer de cuello uterino', 'cáncer de endometrio', 'cáncer de vulva', 'cáncer de vagina'], 'M': ['cáncer de próstata', 'cáncer testicular']}

def determinar_signo_zodiacal(fecha_nacimiento):
    """Devuelve el signo zodiacal occidental según el día y el mes."""
    limites = [((1, 20), 'Acuario'), ((2, 19), 'Piscis'), ((3, 21), 'Aries'), ((4, 20), 'Tauro'), ((5, 21), 'Géminis'), ((6, 21), 'Cáncer'), ((7, 23), 'Leo'), ((8, 23), 'Virgo'), ((9, 23), 'Libra'), ((10, 23), 'Escorpio'), ((11, 22), 'Sagitario'), ((12, 22), 'Capricornio')]
    fecha = (fecha_nacimiento.month, fecha_nacimiento.day)
    for (mes_inicio, dia_inicio), signo in reversed(limites):
        if fecha >= (mes_inicio, dia_inicio):
            return signo
    return 'Capricornio'

PROBABILIDAD_EDEN = 2 / 666 / 12345678910
PROBABILIDAD_HEREDAR_EDEN = 0.88
PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR = 0.10


def _determinar_localidad_aleatoria(pais, tirada=None, desplazamiento=0.0):
    """Escoge una localidad normal y conserva las probabilidades especiales previas."""
    probabilidad_atlantis = 1e-14
    probabilidad_espacio = 1e-07
    tirada_lugar_especial = random.random() if tirada is None else tirada
    if tirada_lugar_especial < desplazamiento + probabilidad_atlantis:
        return 'Atlantis'
    if tirada_lugar_especial < (
        desplazamiento + probabilidad_atlantis + probabilidad_espacio
    ):
        return 'Espacio'
    localidades = LOCALIDADES_POR_PAIS.get(pais, [])
    capital = CAPITALES_POR_PAIS.get(pais)
    if capital is None:
        raise ValueError(f'No hay localidades ni capital catalogadas para el país {pais}.')
    return random.choice(localidades or [capital])


def determinar_localidad_nacimiento(
    pais, *, generacion=0, localidad_padre=None, localidad_madre=None,
    es_primer_personaje=False
):
    """Determina la localidad y aplica la herencia limitada de EDEN."""
    if generacion == 1 and 'EDEN' in {
        localidad_padre, localidad_madre,
    }:
        tirada_herencia = random.random()
        if tirada_herencia < PROBABILIDAD_HEREDAR_EDEN:
            return 'EDEN'
        if (
            tirada_herencia
            < PROBABILIDAD_HEREDAR_EDEN
            + PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR
        ):
            localidad_otro_progenitor = (
                localidad_madre
                if localidad_padre == 'EDEN'
                else localidad_padre
            )
            if localidad_otro_progenitor is not None:
                return localidad_otro_progenitor
        return _determinar_localidad_aleatoria(pais)

    tirada = random.random()
    if (
        es_primer_personaje
        and generacion == 0
        and tirada < PROBABILIDAD_EDEN
    ):
        return 'EDEN'
    desplazamiento = PROBABILIDAD_EDEN if es_primer_personaje else 0.0
    return _determinar_localidad_aleatoria(
        pais, tirada=tirada, desplazamiento=desplazamiento
    )

def formatear_pais(pais):
    """Devuelve el código y el nombre del país para mostrarlo en informes."""
    nombre = NOMBRES_PAISES.get(pais)
    return f'{pais}, {nombre}' if nombre else pais

def determinar_tipo_cancer(genero):
    """Aplica la probabilidad ficticia de cáncer con tipos compatibles con el género."""
    if random.random() < 0.00031415926:
        opciones = TIPOS_CANCER + TIPOS_CANCER_POR_GENERO.get(genero, [])
        return random.choice(opciones)
    return None

def determinar_tid():
    """Determina el trastorno y la capacidad ficticia asociada."""
    if random.randint(1, 9218) != 3:
        return (None, None)
    poder_tid = 'Duplicarse' if random.choice(('cara', 'cruz')) == 'cara' else 'Otras mentes'
    return ('Trastorno de identidad disociativa', poder_tid)

def pedir_pais(nombre_progenitor):
    """Solicita un código reconocido y repite la pregunta si la entrada no es válida."""
    while True:
        # Lee el país de origen; UK se normaliza al código ISO GB.
        pais = input(f'Introduce el código del país de {nombre_progenitor} (por ejemplo, ES; ZW; FR; ATL; TER; JP...): ').strip().upper()
        if pais == 'UK':
            pais = 'GB'
        if pais in TODOS_LOS_PAISES:
            return pais
        print('Código de país inválido o no reconocido. Usa un código ISO, como ES (España), JP (Japón), ZW (Zimbabue)... ')

def obtener_region(pais):
    """Busca la región asociada al código; los catálogos deben incluir todos los países."""
    return REGION_POR_PAIS[pais]

def pedir_apellido(nombre_progenitor):
    """Pide un apellido obligatorio y no acepta una cadena vacía."""
    while True:
        apellido = input(f'Introduce el apellido de {nombre_progenitor}: ').strip()
        if apellido:
            return apellido
        print('El apellido no puede estar vacío.')

def pedir_nombre_padre():
    """Pide el nombre de pila del padre porque se usa para formar el nombre del hijo."""
    while True:
        nombre = input('Introduce el nombre de pila del padre: ').strip()
        if nombre:
            return nombre
        print('El nombre no puede estar vacío.')


def pedir_nombre_madre():
    """Pide el nombre de pila de la madre para incluirlo en su ficha."""
    while True:
        nombre = input('Introduce el nombre de pila de la madre: ').strip()
        if nombre:
            return nombre
        print('El nombre no puede estar vacío.')


def generar_nombre_hijo(genero, pais_padre, pais_madre, nombre_padre, apellido_padre, apellido_madre):
    """Genera nombre(s) regionales y los combina con ambos apellidos parentales."""
    paises_parentales = {pais_padre, pais_madre}
    if random.random() < 0.2:
        paises_con_banco = {pais for region, paises in PAISES_POR_REGION.items() if region in BANCO_NOMBRES_POR_REGION for pais in paises}
        paises_externos = sorted(paises_con_banco - paises_parentales)
        if not paises_externos:
            raise ValueError('No hay países externos disponibles para generar el nombre.')
        pais_origen_nombre = random.choice(paises_externos)
    else:
        pais_origen_nombre = random.choice((pais_padre, pais_madre))
    banco = BANCO_NOMBRES_POR_REGION[obtener_region(pais_origen_nombre)]
    nombres = quitar_nombres_duplicados((*banco[genero], *banco['N']))
    nombre = random.choice(nombres)
    tiene_segundo_nombre = random.random() < 0.33
    if tiene_segundo_nombre:
        clave_nombre = clave_normalizada_nombre(nombre)
        nombres_segundo = [opcion for opcion in nombres if clave_normalizada_nombre(opcion) != clave_nombre]
        segundo_nombre = random.choice(nombres_segundo)
        nombre = f'{nombre} {segundo_nombre}'
    if clave_normalizada_nombre(nombre.split()[0]) == clave_normalizada_nombre(nombre_padre.split()[0]):
        nombre = f'{nombre} Junior'
    nombre_completo = f'{nombre} {apellido_padre} {apellido_madre}'
    return (nombre_completo, pais_origen_nombre, tiene_segundo_nombre)

def elegir_pais_de_region(region, excluir):
    """Escoge de forma estable entre los países de una región que no estén excluidos."""
    opciones = sorted(PAISES_POR_REGION[region] - excluir)
    return random.choice(opciones) if opciones else None

def elegir_otro_pais(excluir):
    """Elige un país fuera del conjunto excluido; India tiene aquí un peso preferente."""
    opciones = sorted(TODOS_LOS_PAISES - excluir)
    if not opciones:
        raise ValueError('No hay países alternativos disponibles para la simulación.')
    if 'IN' in opciones and random.random() < 0.8:
        return 'IN'
    opciones_sin_india = [pais for pais in opciones if pais != 'IN']
    return random.choice(opciones_sin_india or opciones)

def determinar_pais_hijo(pais_padre, pais_madre):
    """Calcula el país según los países parentales y las probabilidades establecidas."""
    progenitores = {pais_padre, pais_madre}
    if 'KP' in progenitores:
        if random.random() < 0.99:
            return 'KP'
        return elegir_otro_pais(progenitores)
    if pais_padre == pais_madre:
        pesos_regionales = [(obtener_region(pais_padre), 8)]
        pesos_progenitores = [(pais_padre, 90)]
    elif obtener_region(pais_padre) == obtener_region(pais_madre):
        pesos_regionales = [(obtener_region(pais_padre), 8)]
        pesos_progenitores = [(pais_padre, 45), (pais_madre, 45)]
    else:
        pesos_regionales = [(obtener_region(pais_padre), 4), (obtener_region(pais_madre), 4)]
        pesos_progenitores = [(pais_padre, 45), (pais_madre, 45)]
    regiones_excluidas = {region for region, _ in pesos_regionales}
    pesos = [(('parental', pais), peso) for pais, peso in pesos_progenitores]
    pesos.extend(((('regional', region), peso) for region, peso in pesos_regionales if PAISES_POR_REGION[region] - progenitores))
    pesos.append((('other', None), 2))
    otros_paises = TODOS_LOS_PAISES - progenitores
    for region in regiones_excluidas:
        otros_paises -= PAISES_POR_REGION[region]
    seleccion = random.choices([categoria for categoria, _ in pesos], weights=[peso for _, peso in pesos], k=1)[0]
    tipo, valor = seleccion
    if tipo == 'parental':
        return valor
    if tipo == 'regional':
        return elegir_pais_de_region(valor, progenitores)
    return elegir_otro_pais(progenitores | TODOS_LOS_PAISES - otros_paises)

def pedir_fecha_concepcion():
    """Lee la fecha en formato día/mes/año y vuelve a pedirla si no existe o no encaja."""
    while True:
        fecha_input = input('Introduce la fecha de concepción (DD/MM/AAAA): ').strip()
        try:
            return datetime.strptime(fecha_input, '%d/%m/%Y').date()
        except ValueError:
            print('Fecha inválida. Usa el formato DD/MM/AAAA y una fecha válida.')

def determinar_gestacion():
    """Selecciona la duración gestacional con las probabilidades indicadas."""
    etapas = [(7, 7), (8, 25), (9, 65), (10, 1.5), (11, 1), (12, 0.5)]
    mes_gestacion = random.choices([mes for mes, _ in etapas], weights=[probabilidad for _, probabilidad in etapas], k=1)[0]
    rangos_dias = {7: (210, 249), 8: (250, 269), 9: (260, 300), 10: (301, 330), 11: (331, 345), 12: (346, 360)}
    dias_gestacion = random.randint(*rangos_dias[mes_gestacion])
    return (mes_gestacion, dias_gestacion)

def tiene_enfermedad_genetica(mes_gestacion):
    """Aplica la regla ficticia: solo hay tirada adicional si la gestación no dura nueve meses."""
    return mes_gestacion != 9 and random.randint(1, 100) <= 5

def determinar_reconocimientos(genero, fecha_nacimiento, poderes_activos, genoma, tiene_autismo_y_tea=False):
    """Reúne reconocimientos especiales cuando se cumplen todas sus condiciones."""
    reconocimientos = []
    nace_18_abril = (fecha_nacimiento.month, fecha_nacimiento.day) == (4, 18)
    if nace_18_abril:
        reconocimientos.append('felicidades creador')
    poderes_requeridos = {3, 6, 9, 10, 13, 15, 16, 19}
    tiene_genoma_ab = all((genoma.get(cromosoma) == 'Ab' for cromosoma in range(1, 23)))
    if nace_18_abril and genero == 'M' and poderes_requeridos.issubset(poderes_activos) and tiene_genoma_ab and tiene_autismo_y_tea:
        reconocimientos.append('Poder ilimitado, Izan')
    return reconocimientos


# Prevalencias aproximadas de nacimiento o de población, según la condición.
# Referencias orientativas: MedlinePlus Genetics (albinismo, G6PD, acromatopsia,
# galactosemia y Wilson) y NEI (visión cromática). Las tasas regionales son
# aproximaciones gruesas: el país no identifica la ascendencia individual.
# Los poderes son fantasía, no efectos de las condiciones.
RASGOS_BIOLOGICOS = {
    'Acondroplasia': {
        'modo': 'AD', 'prevalencia': 1 / 25000, 'de_novo': 0.8,
        'poder': 'Reducir materia',
    },
    # El gigantismo suele deberse a exceso de hormona de crecimiento; no tiene
    # una prevalencia al nacimiento sólida y se modela como evento no hereditario.
    'Gigantismo hipofisario': {
        'modo': 'independiente', 'prevalencia': 1 / 1000000,
        'poder': 'Gravedad',
    },
    'Osteogénesis imperfecta': {
        'modo': 'AD', 'prevalencia': 1 / 17500, 'de_novo': 0.6,
        'poder': 'Arena ardiente',
    },
    'Síndrome de Marfan': {
        'modo': 'AD', 'prevalencia': 1 / 5000, 'de_novo': 0.25,
        'poder': 'Caucho',
    },
    'Fibrosis quística': {
        'modo': 'AR',
        'prevalencia_regional': {
            'Europe': 1 / 3000, 'Africa': 1 / 17000, 'Asia': 1 / 31000,
        },
        'prevalencia': 1 / 10000, 'poder': 'Excretar ácido',
    },
    'Enfermedad de células falciformes': {
        'modo': 'AR',
        'prevalencia_regional': {
            'Africa': 1 / 120, 'Asia': 1 / 1000, 'Europe': 1 / 10000,
            'North America': 1 / 2000, 'South America': 1 / 1000,
            'Oceania': 1 / 10000,
        },
        'prevalencia': 1 / 10000, 'poder': 'Separación celular',
    },
    'Beta-talasemia': {
        'modo': 'AR',
        'prevalencia_regional': {
            'Africa': 1 / 10000, 'Asia': 1 / 5000, 'Europe': 1 / 15000,
            'North America': 1 / 15000, 'South America': 1 / 15000,
            'Oceania': 1 / 10000,
        },
        'prevalencia': 1 / 10000, 'poder': 'Piel de acero',
    },
    'Hemofilia A': {
        'modo': 'XL', 'prevalencia': 1 / 5000, 'de_novo': 1 / 3,
        'poder': 'Radiación',
    },
    'Enfermedad de Tay-Sachs': {
        # La frecuencia puede ser mucho mayor en algunas poblaciones fundadoras;
        # el país no identifica con precisión esos grupos.
        'modo': 'AR', 'prevalencia': 1 / 320000,
        'poder': 'Polimetilmetacrilato',
    },
    'Enfermedad de Huntington': {
        'modo': 'AD',
        'prevalencia_regional': {
            'Europe': 1 / 25000, 'Asia': 1 / 100000, 'Africa': 1 / 100000,
            'North America': 1 / 25000, 'South America': 1 / 25000,
            'Oceania': 1 / 25000,
        },
        'prevalencia': 1 / 25000,
        'poder': 'Voz fuerte',
    },
    'Distrofia muscular de Duchenne': {
        'modo': 'XL', 'prevalencia': 1 / 5000, 'de_novo': 1 / 3,
        'poder': 'Regeneración',
    },
    'Fenilcetonuria': {
        'modo': 'AR',
        'prevalencia_regional': {
            'Africa': 1 / 50000, 'Asia': 1 / 15000, 'Europe': 1 / 10000,
            'North America': 1 / 25000, 'South America': 1 / 18000,
            'Oceania': 1 / 15000,
        },
        'prevalencia': 1 / 15000, 'poder': 'Almas',
    },
    'Hipercolesterolemia familiar': {
        'modo': 'AD', 'prevalencia': 1 / 250,
        'poder': 'Explotar',
    },
    'Albinismo oculocutáneo': {
        'modo': 'AR',
        'prevalencia_regional': {
            'Africa': 1 / 5500, 'Europe': 1 / 13500,
        },
        'prevalencia': 1 / 17000, 'poder': 'Fotocinesis',
    },
    'Deficiencia de G6PD': {
        'modo': 'XL',
        'prevalencia_regional': {
            'Africa': 1 / 10, 'Asia': 1 / 20, 'Europe': 1 / 50,
            'North America': 1 / 25, 'South America': 1 / 25,
            'Oceania': 1 / 20,
        },
        'prevalencia': 1 / 20, 'poder': 'Lectura de toxinas',
    },
    'Daltonismo rojo-verde': {
        'modo': 'XL',
        'prevalencia_regional': {
            'Africa': 1 / 30, 'Asia': 1 / 20, 'Europe': 1 / 12,
            'North America': 1 / 14, 'South America': 1 / 16,
            'Oceania': 1 / 12,
        },
        'prevalencia': 1 / 20, 'poder': 'Espectro ampliado',
    },
    'Acromatopsia': {
        'modo': 'AR', 'prevalencia': 1 / 30000,
        'poder': 'Visión de patrones',
    },
    'Polidactilia': {
        'modo': 'AD', 'prevalencia': 1 / 1000, 'de_novo': 0.2,
        'poder': 'Extremidad adicional',
    },
    'Galactosemia clásica': {
        'modo': 'AR',
        'prevalencia_regional': {
            'Africa': 1 / 50000, 'Asia': 1 / 50000, 'Europe': 1 / 30000,
            'North America': 1 / 30000, 'South America': 1 / 40000,
            'Oceania': 1 / 30000,
        },
        'prevalencia': 1 / 30000, 'poder': 'Transmutación de azúcares',
    },
    'Enfermedad de Wilson': {
        'modo': 'AR', 'prevalencia': 1 / 30000,
        'poder': 'Control del cobre',
    },
}

ADICCIONES_PROBABILIDADES = {
    # Valores de juego, no prevalencias clínicas. Las aficiones no son adicciones.
    'alcohol': 0.037,
    'tabaco/nicotina': 0.10,
    'cannabis': 0.007,
    'opioides/heroína': 0.003,
    'cocaína (incluye crack)': 0.001,
    'ketamina': 0.001,
    'MDMA/éxtasis': 0.0005,
    'anfetaminas': 0.002,
    'sedantes': 0.002,
    'inhalantes': 0.001,
    'videojuegos (uso problemático simulado)': 0.01,
    'juego de azar (uso problemático simulado)': 0.006,
    'cafeína (consumo problemático simulado)': 0.05,
    'trabajo': 1 / 200000,
    'conducta sexual compulsiva (simulada)': 0.01,
    'masturbación compulsiva (conducta simulada)': 0.003,
    'compras compulsivas': 0.01,
    'redes sociales': 0.02,
    'veneno de pez globo (ficción)': 1 / 6000000000,
    'búsqueda de dopamina (ficción)': 0.01,
    'azúcar (afición compulsiva ficticia)': 0.02,
    'café (afición, no adicción)': 0.025,
    'masoquismo consensuado (interés, no trastorno)': 0.005,
    'animales (afición, no trastorno)': 0.002,
    'Ubuntu (ficción)': 1 / 100000,
    'helado con kétchup (ficción)': 1 / 10000,
    'juguetes/coleccionismo (afición, no trastorno)': 0.004,
    'Pokémon (afición, no trastorno)': 0.01,
    'FNAF (afición, no trastorno)': 0.005,
    'agua (ingesta compulsiva ficticia)': 1 / 10000,
}

# Cada progenitor afectado duplica las odds del modelo (hasta x4 con ambos).
# Es una regla simplificada de riesgo familiar, no una tasa de heredabilidad.
MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR = 2

CONDICIONES_SALUD_PROBABILIDADES = {
    # Probabilidades de juego para predisposiciones; no son prevalencias clínicas.
    'Predisposición simulada a asma (inicio posible en infancia)': 0.08,
    'Predisposición simulada a obesidad (posible durante el crecimiento)': 0.10,
    'Predisposición simulada a insomnio (inicio posterior posible)': 0.06,
    'Predisposición simulada a depresión (inicio posterior posible)': 0.05,
    'Predisposición simulada a ansiedad (inicio posterior posible)': 0.08,
    'Predisposición simulada a migraña (inicio posterior posible)': 0.07,
    'Predisposición simulada a eccema (inicio posible en infancia)': 0.06,
    'Predisposición simulada a hipertensión (inicio posterior posible)': 0.04,
}


def generar_condiciones_salud(antecedentes=()):
    """Genera predisposiciones ficticias con un ajuste familiar simple de odds."""
    antecedentes_por_progenitor = tuple(
        set(antecedente) for antecedente in antecedentes
    )
    condiciones = []
    for nombre, probabilidad_base in CONDICIONES_SALUD_PROBABILIDADES.items():
        progenitores_afectados = sum(
            nombre in antecedentes for antecedentes in antecedentes_por_progenitor
        )
        odds = probabilidad_base / (1 - probabilidad_base)
        odds *= 2 ** min(progenitores_afectados, 2)
        probabilidad = odds / (1 + odds)
        if random.random() < probabilidad:
            condiciones.append(nombre)
    return condiciones


FORMAS_MARCAS_NACIMIENTO = (
    'circular', 'ovalada', 'elíptica', 'en gota', 'en media luna',
    'en anillo', 'en arco', 'en espiral', 'en línea recta', 'ondulada',
    'estrellada', 'en abanico', 'en hoja', 'en flor', 'en mariposa',
    'en corazón', 'en rombo', 'triangular', 'cuadrada', 'rectangular',
    'en polígono', 'en red', 'moteada', 'marmoleada', 'con borde dentado',
    'con borde difuso', 'alargada', 'en banda', 'en parche', 'ramificada',
    'en coma', 'en cruz', 'en nube', 'en media máscara', 'irregular',
)

UBICACIONES_CUTANEAS = (
    'frente', 'sien izquierda', 'sien derecha', 'párpado izquierdo',
    'párpado derecho', 'mejilla izquierda', 'mejilla derecha', 'nariz',
    'labio superior', 'labio inferior', 'mentón', 'oreja izquierda',
    'oreja derecha', 'cuello anterior', 'nuca', 'hombro izquierdo',
    'hombro derecho', 'clavícula izquierda', 'clavícula derecha',
    'pecho izquierdo', 'pecho derecho', 'espalda alta', 'espalda baja',
    'brazo izquierdo', 'brazo derecho', 'codo izquierdo', 'codo derecho',
    'antebrazo izquierdo', 'antebrazo derecho', 'muñeca izquierda',
    'muñeca derecha', 'mano izquierda', 'mano derecha', 'abdomen',
    'cadera izquierda', 'cadera derecha', 'muslo izquierdo', 'muslo derecho',
    'rodilla izquierda', 'rodilla derecha', 'pantorrilla izquierda',
    'pantorrilla derecha', 'tobillo izquierdo', 'tobillo derecho',
    'pie izquierdo', 'pie derecho',
)

COLORES_PELO = (
    'Castaño', 'Rubio', 'Negro', 'Blanco', 'Rojo', 'Naranja',
    'Cobrizo', 'Caoba', 'Ceniza', 'Plateado', 'Gris',
)
TONOS_PIEL = (
    'Blanco', 'Crema', 'Mestizo', 'Marron', 'Oscuro', 'Albino',
    'Marfil', 'Canela', 'Oliva', 'Bronce', 'Ébano',
)
COLORES_OJOS = (
    'Rojo', 'Marron oscuro', 'Miel', 'Azul', 'Verde', 'Pardo',
    'Blancos', 'Ámbar', 'Gris', 'Avellana', 'Negro',
)
TEXTURAS_PELO = ('liso', 'ondulado', 'rizado', 'muy rizado', 'crespo')
FORMAS_OJOS = (
    'almendrados', 'redondos', 'encapotados', 'caídos', 'rasgados',
    'monólidos', 'asimétricos',
)


def generar_detalles_fenotipo(padre=None, madre=None):
    """Genera rasgos cutáneos simulados, heredados o surgidos con probabilidad del 1%."""
    fenotipos_parentales = [
        progenitor.get('fenotipo', progenitor)
        for progenitor in (padre, madre)
        if progenitor is not None
    ]

    def heredar_valor(nombre, opciones):
        valores_parentales = [
            fenotipo[nombre] for fenotipo in fenotipos_parentales
            if nombre in fenotipo
        ]
        if valores_parentales and random.random() < 0.9:
            return random.choice(valores_parentales)
        return random.choice(opciones)

    def heredar_lista(nombre):
        heredados = []
        for fenotipo in fenotipos_parentales:
            for rasgo in fenotipo.get(nombre, ()):
                if random.random() < 0.5 and rasgo not in heredados:
                    heredados.append(rasgo)
        return heredados

    marcas = heredar_lista('marcas_nacimiento')
    pecas = heredar_lista('pecas')
    lunares = heredar_lista('lunares')
    if random.random() < 0.01:
        marcas.append(
            f"{random.choice(FORMAS_MARCAS_NACIMIENTO)} en "
            f"{random.choice(UBICACIONES_CUTANEAS)}"
        )
    if random.random() < 0.01:
        pecas.append(random.choice(UBICACIONES_CUTANEAS))
    if random.random() < 0.01:
        lunares.append(random.choice(UBICACIONES_CUTANEAS))
    tiene_heterocromia_parental = any(
        fenotipo.get('heterocromia', False)
        for fenotipo in fenotipos_parentales
    )
    return {
        'marcas_nacimiento': marcas,
        'pecas': pecas,
        'lunares': lunares,
        'textura_pelo': heredar_valor('textura_pelo', TEXTURAS_PELO),
        'forma_ojos': heredar_valor('forma_ojos', FORMAS_OJOS),
        'heterocromia': random.random() < (
            0.5 if tiene_heterocromia_parental else 0.01
        ),
    }


def aplicar_reglas_genero_simulado(genero, mutaciones):
    """Aplica las reglas ficticias de intersexualidad y cambio de género."""
    intersexual = genero == 'N' or any(
        'intersexual' in condicion.casefold() for condicion in mutaciones
    )
    if intersexual:
        return 'N', True, False
    if genero in {'M', 'F'} and random.random() < 1 / 1_000_000:
        return ('F' if genero == 'M' else 'M'), False, True
    return genero, False, False


def determinar_entidad_especial():
    """Genera una entidad extremadamente rara con probabilidades exactas."""
    if random.randrange(10 ** 666) == 0:
        return 'Anticristo'
    if random.randrange(10 ** 999) == 0:
        return 'DIOS'
    return None


def generar_adicciones(antecedentes=()):
    """Genera conductas del simulador con un riesgo familiar simplificado."""
    antecedentes_por_progenitor = tuple(
        set(antecedente) for antecedente in antecedentes
    )
    adicciones = []
    for nombre, probabilidad_base in ADICCIONES_PROBABILIDADES.items():
        numero_progenitores_afectados = sum(
            nombre in antecedentes for antecedentes in antecedentes_por_progenitor
        )
        multiplicador_odds = (
            MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR
            ** min(numero_progenitores_afectados, 2)
        )
        odds = probabilidad_base / (1 - probabilidad_base)
        odds *= multiplicador_odds
        probabilidad = odds / (1 + odds)
        if random.random() < probabilidad:
            adicciones.append(nombre)
    return adicciones


def asignar_roles_nacimiento_multiple(numero_hijos, entidades_parentales):
    """Asigna Singularidad, Arcángeles y el puesto especial del décimo bebé."""
    if numero_hijos < 1:
        raise ValueError('El nacimiento debe incluir al menos un bebé.')
    if not any(entidad for entidad in entidades_parentales):
        return [None] * numero_hijos

    limite_singularidad = numero_hijos - 1 if numero_hijos == 10 else numero_hijos
    indice_singularidad = random.randint(1, limite_singularidad)
    roles = ['Arcángel'] * numero_hijos
    roles[indice_singularidad - 1] = 'Singularidad'
    if numero_hijos == 10:
        roles[9] = 'Rey Divino Infernal'
    return roles


def obtener_ancestria_paises(persona):
    """Calcula la mezcla de países de origen de los fundadores del árbol conocido."""
    cache = {}

    def calcular(ancestro):
        if ancestro is None:
            return {}
        clave = id(ancestro)
        if clave in cache:
            return cache[clave]
        cacheado = getattr(ancestro, '_cache_ancestria_paises', None)
        if cacheado is not None:
            cache[clave] = cacheado
            return cacheado
        padre = getattr(ancestro, 'padre', None)
        madre = getattr(ancestro, 'madre', None)
        if padre is None and madre is None:
            pais = getattr(ancestro, 'pais', None)
            resultado = {pais: 1.0} if pais else {}
        else:
            origenes_padre = calcular(padre)
            origenes_madre = calcular(madre)
            if not origenes_padre or not origenes_madre:
                pais = getattr(ancestro, 'pais', None)
                resultado = {pais: 1.0} if pais else {}
            else:
                resultado = {}
                for origenes in (origenes_padre, origenes_madre):
                    for pais, peso in origenes.items():
                        resultado[pais] = resultado.get(pais, 0.0) + peso / 2
        cache[clave] = resultado
        if hasattr(ancestro, '_cache_ancestria_paises'):
            ancestro._cache_ancestria_paises = resultado
        return resultado

    return dict(calcular(persona))


def _prevalencia_rasgo(nombre, pais, ancestria_paises=None):
    rasgo = RASGOS_BIOLOGICOS[nombre]
    prevalencias_regionales = rasgo.get('prevalencia_regional')
    if prevalencias_regionales and ancestria_paises:
        peso_total = sum(peso for peso in ancestria_paises.values())
        if peso_total:
            return sum(
                peso * prevalencias_regionales.get(
                    REGION_POR_PAIS.get(origen), rasgo['prevalencia']
                )
                for origen, peso in ancestria_paises.items()
            ) / peso_total
    region = REGION_POR_PAIS.get(pais)
    return prevalencias_regionales.get(
        region, rasgo['prevalencia']
    ) if prevalencias_regionales else rasgo['prevalencia']


def crear_genotipo_biologico_fundador(genero, pais, diagnosticos=()):
    """Genera variantes de un fundador con tasas aproximadas por región de origen."""
    genotipo = {}
    diagnosticos = set(diagnosticos)
    for nombre, rasgo in RASGOS_BIOLOGICOS.items():
        modo = rasgo['modo']
        prevalencia = _prevalencia_rasgo(nombre, pais)
        if modo == 'independiente':
            genotipo[nombre] = (
                nombre in diagnosticos or random.random() < prevalencia
            )
            continue

        fraccion_de_novo = rasgo.get('de_novo', 0)
        if modo == 'AD':
            prevalencia_hereditaria = prevalencia * (1 - fraccion_de_novo)
            frecuencia_alelica = 1 - (1 - prevalencia_hereditaria) ** 0.5
            numero_alelos = 2
        elif modo == 'XL':
            frecuencia_alelica = prevalencia * (1 - fraccion_de_novo)
            numero_alelos = 1 if genero == 'M' else 2
        else:
            frecuencia_alelica = prevalencia ** 0.5
            numero_alelos = 2
        alelos = sum(
            random.random() < frecuencia_alelica
            for _ in range(numero_alelos)
        )
        probabilidad_de_novo = prevalencia * fraccion_de_novo
        if alelos == 0 and random.random() < probabilidad_de_novo:
            alelos = 1
        if nombre in diagnosticos:
            alelos = 2 if modo == 'AR' or (modo == 'XL' and genero == 'F') else 1
        genotipo[nombre] = alelos
    return genotipo


def heredar_genotipo_biologico(
    genero, genotipo_padre, genotipo_madre, pais, ancestria_paises=None
):
    """Hereda alelos de ambos progenitores y aplica mutaciones de novo conocidas."""
    genotipo = {}
    for nombre, rasgo in RASGOS_BIOLOGICOS.items():
        modo = rasgo['modo']
        if modo == 'independiente':
            genotipo[nombre] = random.random() < _prevalencia_rasgo(
                nombre, pais, ancestria_paises
            )
            continue

        alelos_padre = genotipo_padre.get(nombre, 0)
        alelos_madre = genotipo_madre.get(nombre, 0)
        if modo == 'XL':
            alelo_materno = random.randrange(2) < alelos_madre
            if genero == 'M':
                alelos = int(alelo_materno)
            else:
                alelo_paterno = bool(alelos_padre)
                alelos = int(alelo_materno) + int(alelo_paterno)
        else:
            alelo_paterno = random.randrange(2) < alelos_padre
            alelo_materno = random.randrange(2) < alelos_madre
            alelos = int(alelo_paterno) + int(alelo_materno)

        if alelos == 0:
            prevalencia = _prevalencia_rasgo(nombre, pais, ancestria_paises)
            probabilidad_de_novo = prevalencia * rasgo.get('de_novo', 0)
            if random.random() < probabilidad_de_novo:
                alelos = 1
        genotipo[nombre] = alelos
    return genotipo


def evaluar_rasgos_biologicos(genero, genotipo):
    """Devuelve diagnósticos y poderes según el modo de herencia de cada rasgo."""
    rasgos = []
    poderes = []
    for nombre, definicion in RASGOS_BIOLOGICOS.items():
        alelos = genotipo.get(nombre, 0)
        modo = definicion['modo']
        if modo == 'independiente':
            afectado = bool(alelos)
        elif modo == 'AD':
            afectado = alelos >= 1
        elif modo == 'XL':
            afectado = alelos >= (1 if genero == 'M' else 2)
        else:
            afectado = alelos >= 2
        if afectado:
            rasgos.append(nombre)
            poderes.append(definicion['poder'])
    return rasgos, poderes


def pedigree_espanol_completo(persona):
    """Comprueba que todos los fundadores conocidos del árbol tengan origen ES."""
    visitados = {}

    def comprobar(ancestro):
        if ancestro is None:
            return False
        clave = id(ancestro)
        if clave in visitados:
            return visitados[clave]
        cacheado = getattr(
            ancestro, '_cache_pedigree_espanol_completo', None
        )
        if cacheado is not None:
            visitados[clave] = cacheado
            return cacheado
        padre = getattr(ancestro, 'padre', None)
        madre = getattr(ancestro, 'madre', None)
        if padre is None and madre is None:
            resultado = getattr(ancestro, 'pais', None) == 'ES'
        else:
            resultado = (
                padre is not None and madre is not None
                and comprobar(padre) and comprobar(madre)
            )
        visitados[clave] = resultado
        if hasattr(ancestro, '_cache_pedigree_espanol_completo'):
            ancestro._cache_pedigree_espanol_completo = resultado
        return resultado

    return comprobar(persona)


# Tuplas inmutables hacen rápidas las consultas a la tabla de activación genética.
COMBINACIONES_POSITIVAS = frozenset((
    ('AB', 'AB'), ('Ab', 'AB'), ('aB', 'AB'), ('ab', 'AB'),
    ('AB', 'Ab'), ('aB', 'Ab'), ('AB', 'aB'), ('Ab', 'aB'),
))


def comprobar_tabla_activacion(p_gen, m_gen):
    """Verifica si la combinación Padre-Madre resulta en Positivo según tus reglas"""
    if m_gen == 'ab':
        return False
    return (p_gen, m_gen) in COMBINACIONES_POSITIVAS

def evaluar_poder_cromosomico(cromosoma, padre, madre, genoma_hijo):
    """Evalúa la herencia, el poder nuevo y una posible mutación positiva."""
    combinacion_positiva = comprobar_tabla_activacion(padre[cromosoma]['genes'], madre[cromosoma]['genes'])
    poder_heredado = combinacion_positiva and padre[cromosoma]['poder'] == 1 and (madre[cromosoma]['poder'] == 1)
    poder_nuevo = padre[cromosoma]['poder'] != 1 and madre[cromosoma]['poder'] != 1 and (random.random() < 0.03)
    mutacion_positiva = not combinacion_positiva and random.random() < 0.06
    if mutacion_positiva:
        genoma_hijo[cromosoma] = 'AB'
    return (poder_heredado or poder_nuevo, poder_nuevo, mutacion_positiva)

def tirar_con_bono_probabilidad(tirada_base, probabilidad_base, bono):
    """Aplica un bono en puntos porcentuales sin alterar la probabilidad base."""
    if tirada_base or bono <= 0:
        return tirada_base
    probabilidad_extra = min(1, bono / (1 - probabilidad_base))
    return random.random() < probabilidad_extra

def ajustar_probabilidades(probabilidades, indice_favorecido, bono):
    """Suma un bono a una opción y lo resta proporcionalmente a las demás."""
    if indice_favorecido is None or bono <= 0:
        return probabilidades
    probabilidades = list(probabilidades)
    bono = min(bono, 1 - probabilidades[indice_favorecido])
    resto_original = 1 - probabilidades[indice_favorecido]
    if resto_original <= 0:
        return probabilidades
    factor_resto = (resto_original - bono) / resto_original
    return [probabilidad + bono if indice == indice_favorecido else probabilidad * factor_resto for indice, probabilidad in enumerate(probabilidades)]

def determinar_variantes_especiales(genero, padre, madre):
    """Genera condiciones y poderes del universo ficticio según las variantes parentales."""
    mutaciones = []
    poderes = []
    variantes_padres = [padre['variantes'], madre['variantes']]
    variantes_presentes = [variante for datos in variantes_padres for variante in datos['neurovariantes']]
    tirada_autismo = random.randint(1, 150) == 35
    tiene_autismo = tirar_con_bono_probabilidad(tirada_autismo, 1 / 150, 0.15 if any(('TEA' in datos['neurovariantes'] for datos in variantes_padres)) else 0)
    subtipo_autismo = None
    if tiene_autismo:
        mutaciones.append('Autismo')
        poderes.append('Adaptarse')
        racha_repeticiones = 0
        while True:
            resultado_d5 = random.randint(1, 5)
            if resultado_d5 in (1, 2, 3):
                subtipo_autismo = {1: 'TEA', 2: 'TDA', 3: 'TDH'}[resultado_d5]
                break
            racha_repeticiones += 1
            if racha_repeticiones == 6:
                mutaciones.append('Ludopatía')
                poderes.append('ludopathy')
                break
        subtipos_parentales = sorted(set(variantes_presentes) & {'TEA', 'TDA', 'TDH'})
        if subtipo_autismo and subtipos_parentales:
            subtipo_favorecido = random.choice(subtipos_parentales)
            probabilidades_base = [1 / 3, 1 / 3, 1 / 3]
            indice_favorecido = ['TEA', 'TDA', 'TDH'].index(subtipo_favorecido)
            probabilidades_ajustadas = ajustar_probabilidades(probabilidades_base, indice_favorecido, 0.15)
            probabilidad_reasignacion = (probabilidades_ajustadas[indice_favorecido] - 1 / 3) / (1 - 1 / 3)
            if subtipo_autismo != subtipo_favorecido and random.random() < probabilidad_reasignacion:
                subtipo_autismo = subtipo_favorecido
        if subtipo_autismo:
            mutaciones.append(subtipo_autismo)
    if 'Ludopatía' not in mutaciones and any((datos['ludopathy'] for datos in variantes_padres)) and (random.random() < 0.15):
        mutaciones.append('Ludopatía')
        poderes.append('ludopathy')
    tiene_diabetes_padres = any((datos['diabetes'] is not None for datos in variantes_padres))
    tirada_diabetes = random.randint(1, 100) <= 5
    tiene_diabetes = tirar_con_bono_probabilidad(tirada_diabetes, 0.05, 0.15 if tiene_diabetes_padres else 0)
    if tiene_diabetes:
        tipos_diabetes = ['A', 'B', 'Otros tipos']
        probabilidades_diabetes = [0.6, 0.3, 0.1]
        tipos_parentales = sorted({datos['diabetes'] for datos in variantes_padres if datos['diabetes'] is not None})
        tipo_favorecido = random.choice(tipos_parentales) if tipos_parentales else None
        indice_favorecido = tipos_diabetes.index(tipo_favorecido) if tipo_favorecido in tipos_diabetes else None
        probabilidades_diabetes = ajustar_probabilidades(probabilidades_diabetes, indice_favorecido, 0.15)
        tipo_diabetes = random.choices(tipos_diabetes, weights=probabilidades_diabetes, k=1)[0]
        mutaciones.append(f'Diabetes tipo {tipo_diabetes}')
        poderes.append({'A': 'Sugarrush', 'B': 'Sugar power', 'Otros tipos': 'Sugar infinite'}[tipo_diabetes])
    tiene_omnisciencia = genero == 'M' and random.randint(1, 7 ** 77) == 777
    if tiene_omnisciencia:
        mutaciones.append('Omnisciencia')
        poderes.append('Omnisciencia')
    return (mutaciones, poderes, tiene_omnisciencia)

def determinar_dioptrias(padre, madre, ojos_hijo):
    """Genera dioptrías y necesidad de gafas para el personaje ficticio."""
    if ojos_hijo == 'Ceguera':
        return (None, False, 'No aplica (ceguera)')
    niveles_parentales = [datos['variantes']['dioptria'] for datos in (padre, madre) if datos['variantes']['dioptria'] is not None]
    probabilidad_gafas = 0.78 if niveles_parentales else 0.45
    necesita_gafas = random.random() < probabilidad_gafas
    if not necesita_gafas:
        return (None, False, 'Sin dioptrías; no necesita gafas')
    niveles = list(range(1, 11))
    pesos = [30 - 3 * indice for indice in range(len(niveles))]
    probabilidades = [peso / sum(pesos) for peso in pesos]
    nivel_favorecido = random.choice(niveles_parentales) if niveles_parentales else None
    indice_favorecido = niveles.index(nivel_favorecido) if nivel_favorecido else None
    probabilidades = ajustar_probabilidades(probabilidades, indice_favorecido, 0.12)
    dioptria = random.choices(niveles, weights=probabilidades, k=1)[0]
    descripcion = 'Casi ciego' if dioptria == 10 else str(dioptria)
    return (dioptria, True, f'{descripcion} dioptrías; necesita gafas')

def evaluar_mutaciones(genero, factor_sindrome, probabilidad_adicional=0.0):
    """Evalúa mutaciones con el bono hereditario y una probabilidad adicional opcional."""
    mutaciones_activas = []
    poderes_mutantes = []
    mult = 1.12 if factor_sindrome else 1.0
    if not 0 <= probabilidad_adicional <= 1:
        raise ValueError('La probabilidad adicional debe estar entre 0 y 1.')
    def ocurre(denominador):
        """Realiza una tirada de mutación y aplica el bono adicional si procede."""
        if probabilidad_adicional == 0:
            return random.randint(1, int(denominador / mult)) <= 1
        probabilidad_base = 1 / denominador
        return random.random() < min(
            probabilidad_base * mult + probabilidad_adicional, 1.0
        )
    if ocurre(1000):
        mutaciones_activas.append('Síndrome de Down (Cromosoma 21 duplicado)')
        if random.randint(1, 20) == 17:
            poderes_mutantes.append('Manipulación de materia')
    if genero == 'F' and ocurre(2500):
        mutaciones_activas.append('Síndrome de Turner (X único)')
        if random.randint(1, 20) == 12:
            poderes_mutantes.append('Las cosas se materializan lejos')
    if genero == 'M' and ocurre(600):
        numero_x_extra = 1
        while (
            numero_x_extra < 100
            and random.randint(1, 100) == 18
        ):
            numero_x_extra += 1
        mutaciones_activas.append(
            'Síndrome de Klinefelter '
            f'({numero_x_extra} X extra; máximo 100)'
        )
        if random.randint(1, 20) == 8:
            poderes_mutantes.append('Aumenta los poderes físicos')
        for _ in range(numero_x_extra):
            if random.randint(1, 100) == 34:
                poderes_mutantes.append('Aumenta los poderes físicos (X Extra)')
    if ocurre(5000):
        mutaciones_activas.append('Síndrome de Edwards (Cromosoma 18 duplicado)')
        if random.randint(1, 20) == 1:
            poderes_mutantes.append('Viento')
    if ocurre(20000):
        mutaciones_activas.append('Síndrome de Patau (Cromosoma 13 duplicado)')
        if random.randint(1, 100) == 29:
            poderes_mutantes.append('Mental')
    if ocurre(50000):
        mutaciones_activas.append('Síndrome del Maullido de Gato (Cromosoma 5 mal)')
        if random.randint(1, 1000) == 238:
            poderes_mutantes.append('Transformación')
    if genero == 'F' and ocurre(1000):
        mutaciones_activas.append('Síndrome Triple X (3 Cromosomas X)')
        if random.randint(1, 20) == 4:
            poderes_mutantes.append('Levitación')
    if ocurre(50000):
        mutaciones_activas.append('Síndrome de Wolf-Hirschhorn (Cromosoma 4 mal)')
        if random.randint(1, 666) == 249:
            poderes_mutantes.append('Roca')
    tiene_pw = False
    if ocurre(30000):
        mutaciones_activas.append('Síndrome de Prader-Willi (Región Cromosoma 15 mal)')
        tiene_pw = True
        if random.randint(1, 2048) == 1024:
            poderes_mutantes.append('Anti Neutrón')
    if not tiene_pw and ocurre(20000):
        mutaciones_activas.append('Síndrome de Angelman (Región Cromosoma 15 mal)')
        if random.randint(1, 20) == 10:
            poderes_mutantes.append('Anti Protón')
    if ocurre(7500):
        mutaciones_activas.append('Síndrome de Williams (Cromosoma 7 mal)')
        if random.randint(1, 240) == 210:
            poderes_mutantes.append('Anti Electrón')
    if ocurre(100000000):
        mutaciones_activas.append('Nulisomía (Falta de 1 par de cromosomas)')
        d_pander = random.randint(1, 100000)
        if d_pander == 93:
            poderes_mutantes.append('Muerte')
        if d_pander % 2 == 0:
            mutaciones_activas.append('EFECTO CRÍTICO: Muere antes del año')
    if ocurre(100000000):
        mutaciones_activas.append('Doble Monosomía (Falta de 2 cromosomas)')
        d_pander = random.randint(1, 100000)
        if d_pander == 94:
            poderes_mutantes.append('Vida')
        if d_pander % 2 != 0:
            mutaciones_activas.append('EFECTO CRÍTICO: Muere antes del año')
    if genero == 'M' and ocurre(4500):
        mutaciones_activas.append('Intersexual (H+M)')
        if random.randint(1, 9999) == 4938:
            poderes_mutantes.append('Suerte')
    if ocurre(500000):
        mutaciones_activas.append('EFECTO CRÍTICO: Condición de Paralítico')
    return (mutaciones_activas, poderes_mutantes)

# Catálogo de poderes asociado a cada cromosoma para las fichas del simulador.
PODERES_POR_CROMOSOMA = {
    1: 'Oxígeno', 2: 'Hidrógeno', 3: 'Nitrógeno', 4: 'Calcio',
    5: 'Carbono', 6: 'Clorofila', 7: 'Electrón', 8: 'Metales',
    9: 'Líquido', 10: 'Sólido', 11: 'Gaseoso', 12: 'Plasma',
    13: 'Psíquico', 14: 'Sodio', 15: 'Protón (Pelo)',
    16: 'Neutrón (Piel)', 17: 'Uranio', 18: 'Frío',
    19: 'Calor (Ojos)', 20: 'Corporal', 21: 'Materia',
    22: 'Anti materia',
}

PODERES_MUTANTES_CONOCIDOS = frozenset((
    'Manipulación de materia', 'Las cosas se materializan lejos',
    'Aumenta los poderes físicos', 'Aumenta los poderes físicos (X Extra)',
    'Viento', 'Mental', 'Transformación', 'Levitación', 'Roca',
    'Anti Neutrón', 'Anti Protón', 'Anti Electrón', 'Muerte', 'Vida',
    'Suerte', 'Adaptarse', 'ludopathy', 'Sugarrush', 'Sugar power',
    'Sugar infinite', 'Omnisciencia', 'Duplicarse', 'Otras mentes',
    'Steven', 'POSEIDÓN', 'Niño de oro', 'Golden baby',
    'Poder ilimitado, Izan',
    *(rasgo['poder'] for rasgo in RASGOS_BIOLOGICOS.values()),
    'Inmortalidad', 'Singularidad', 'Arcángel', 'Rey Divino Infernal',
    'Nulificación de cromosomas', 'Cristo', 'Convertir agua en vino',
))
TODOS_LOS_PODERES = frozenset(PODERES_POR_CROMOSOMA.values()) | PODERES_MUTANTES_CONOCIDOS


def obtener_nombre_poder(cromosoma, genero):
    """Traduce el número de cromosoma a su poder ficticio para mostrarlo en pantalla."""
    if cromosoma == 23:
        if genero == 'N':
            return 'Género: Neutro (simulación)'
        return 'Género: Físico (Masc 1)' if genero == 'M' else 'Género: Especial (Fem 0)'
    return PODERES_POR_CROMOSOMA.get(cromosoma, 'Desconocido')


def generar_personalidades_tid(poderes_activos, genero, numero=2):
    """Crea personalidades alternativas con variaciones ficticias de poderes."""
    personalidades = []
    for indice in range(1, numero + 1):
        poderes = []
        genero_personalidad = genero
        for cromosoma in (*sorted(poderes_activos), 23):
            nombre_poder = obtener_nombre_poder(cromosoma, genero)
            opuesto = random.randint(1, 100) in {1, 6, 7, 95, 99}
            if cromosoma == 23:
                if opuesto and genero in {'M', 'F'}:
                    genero_personalidad = 'F' if genero == 'M' else 'M'
                poderes.append(
                    'Género opuesto al original'
                    if opuesto else 'Género igual al original'
                )
            elif opuesto:
                poderes.append(f'Contrapoder de {nombre_poder}')
            else:
                poderes.append(nombre_poder)
        personalidades.append({
            'nombre': f'Personalidad alternativa {indice}',
            'genero_simulado': genero_personalidad,
            'poderes': poderes,
        })
    return personalidades


def pedir_grupo_sanguineo(nombre_progenitor):
    """Solicita un grupo de la lista admitida; upper() permite escribirlo en cualquier caso."""
    grupos_validos = {'A': 'A', 'B': 'B', 'O': 'O', 'AB': 'AB', 'DORADA': 'Dorada'}
    while True:
        grupo = input(f'Grupo sanguíneo de {nombre_progenitor} (A, B, O, AB, Dorada): ').strip().upper()
        if grupo in grupos_validos:
            return grupos_validos[grupo]
        print('Entrada inválida. Introduce A, B, O, AB o Dorada.')

def pedir_factor_rh(nombre_progenitor):
    """Normaliza el factor Rh y conserva 'neutro' como etiqueta legible."""
    while True:
        rh = input(f'Factor Rh de {nombre_progenitor} (+, -, neutro): ').strip().lower()
        if rh in {'+', '-', 'neutro'}:
            return 'Neutro' if rh == 'neutro' else rh
        print('Entrada inválida. Introduce +, - o neutro.')

# Resultados posibles de la herencia ABO para cada pareja de grupos parentales.
POSIBILIDADES_GRUPO_SANGUINEO = {
    frozenset(('O',)): ('O',),
    frozenset(('A', 'O')): ('A', 'O'),
    frozenset(('A',)): ('A', 'O'),
    frozenset(('B', 'O')): ('B', 'O'),
    frozenset(('B',)): ('B', 'O'),
    frozenset(('A', 'B')): ('A', 'B', 'AB', 'O'),
    frozenset(('AB', 'O')): ('A', 'B'),
    frozenset(('AB', 'A')): ('A', 'B', 'AB'),
    frozenset(('AB', 'B')): ('A', 'B', 'AB'),
    frozenset(('AB',)): ('A', 'B', 'AB'),
}


def determinar_grupo_sanguineo(grupo_padre, grupo_madre):
    """Calcula el grupo ABO posible y la probabilidad excepcional de sangre dorada."""
    if random.randint(1, 100000000) == 1:
        return 'Dorada'
    if 'Dorada' in (grupo_padre, grupo_madre):
        grupos_posibles = ('A', 'B', 'O', 'AB')
    else:
        grupos_posibles = POSIBILIDADES_GRUPO_SANGUINEO[
            frozenset((grupo_padre, grupo_madre))
        ]
    return random.choice(grupos_posibles)

def determinar_rh_hijo(rh_padre, rh_madre):
    """Combina los valores Rh codificados como 1, 0 y -1 y devuelve su signo."""
    valores_rh = {'+': 1, 'Neutro': 0, '-': -1}
    promedio = (valores_rh[rh_padre] + valores_rh[rh_madre]) / 2
    if promedio > 0:
        return '+'
    if promedio < 0:
        return '-'
    return 'Neutro'

def pedir_datos_progenitor(nombre_progenitor, genero_progenitor):
    """Recoge y valida los rasgos del progenitor para poder usarlos después en la simulación."""
    print(f'\n=== CONFIGURACIÓN DE GENES Y RASGOS DEL {nombre_progenitor.upper()} ===')
    cromosomas = {}
    cromosomas['sangre'] = {'grupo': pedir_grupo_sanguineo(nombre_progenitor), 'rh': pedir_factor_rh(nombre_progenitor)}
    poderes_guia = {1: 'Oxígeno', 2: 'Hidrógeno', 3: 'Nitrógeno', 4: 'Calcio', 5: 'Carbono', 6: 'Clorofila', 7: 'Electrón', 8: 'Metales', 9: 'Líquido', 10: 'Sólido', 11: 'Gaseoso', 12: 'Plasma', 13: 'Psíquico', 14: 'Sodio', 15: 'Protón (Pelo)', 16: 'Neutrón (Piel)', 17: 'Uranio', 18: 'Frío', 19: 'Calor (Ojos)', 20: 'Corporal', 21: 'Materia', 22: 'Anti materia'}
    for i in range(1, 23):
        nombre_poder = poderes_guia.get(i, 'Desconocido')
        print(f'\n--- Configurando Cromosoma {i} (Poder: {nombre_poder}) ---')
        while True:
            poder_input = input(f'¿Cromosoma {i} ({nombre_poder}) de {nombre_progenitor} negativo o positivo (0/1)?: ').strip()
            if poder_input in ['0', '1']:
                break
            print('Entrada inválida. Introduce solo 0 o 1.')
        while True:
            genes_input = input(f'¿Cromosoma {i} ({nombre_poder}) de {nombre_progenitor}? (AB, Ab, aB, ab): ').strip()
            if genes_input in ['AB', 'Ab', 'aB', 'ab']:
                break
            print('Entrada inválida. Introduce una combinación exacta (AB, Ab, aB o ab).')
        cromosomas[i] = {'genes': genes_input, 'poder': int(poder_input)}
    print(f'\n--- HISTORIAL DE SÍNDROMES Y TRASTORNOS DE {nombre_progenitor.upper()} ---')
    sindromes_progenitor = []
    def preguntar_sindrome(nombre_sindrome):
        """Reutiliza la misma entrada binaria para cada pregunta de historial."""
        while True:
            resp = input(f'¿Tiene {nombre_sindrome}? (0 = No, 1 = Sí): ').strip()
            if resp in ['0', '1']:
                return int(resp) == 1
            print('Entrada inválida. Introduce 0 o 1.')
    if preguntar_sindrome('Síndrome de Down'):
        sindromes_progenitor.append('Síndrome de Down')
    if preguntar_sindrome('Síndrome de Edwards'):
        sindromes_progenitor.append('Síndrome de Edwards')
    if preguntar_sindrome('Síndrome de Patau'):
        sindromes_progenitor.append('Síndrome de Patau')
    if preguntar_sindrome('Síndrome del Maullido de Gato (Cri du Chat)'):
        sindromes_progenitor.append('Cri du Chat')
    if preguntar_sindrome('Síndrome de Wolf-Hirschhorn'):
        sindromes_progenitor.append('Wolf-Hirschhorn')
    if preguntar_sindrome('Síndrome de Williams'):
        sindromes_progenitor.append('Williams')
    tiene_pw = preguntar_sindrome('Síndrome de Prader-Willi')
    if tiene_pw:
        sindromes_progenitor.append('Prader-Willi')
    elif preguntar_sindrome('Síndrome de Angelman'):
        sindromes_progenitor.append('Angelman')
    if preguntar_sindrome('Nulisomía'):
        sindromes_progenitor.append('Nulisomía')
    if preguntar_sindrome('Doble Monosomía'):
        sindromes_progenitor.append('Doble Monosomía')
    rasgos_biologicos = [
        nombre for nombre in RASGOS_BIOLOGICOS
        if preguntar_sindrome(nombre)
    ]
    if genero_progenitor == 'M':
        if preguntar_sindrome('Síndrome de Klinefelter'):
            sindromes_progenitor.append('Klinefelter')
        if preguntar_sindrome('Condición Intersexual'):
            sindromes_progenitor.append('Intersexual')
    else:
        if preguntar_sindrome('Síndrome de Turner'):
            sindromes_progenitor.append('Turner')
        if preguntar_sindrome('Síndrome Triple X'):
            sindromes_progenitor.append('Triple X')
    print(f'\n--- VARIANTES ADICIONALES DE {nombre_progenitor.upper()} ---')
    neurovariantes = [variante for variante in ('TEA', 'TDA', 'TDH') if preguntar_sindrome(variante)]
    tiene_ludopathy = preguntar_sindrome('ludopathy')
    while True:
        diabetes_input = input('¿Tiene diabetes? (0 = No, 1 = Tipo A, 2 = Tipo B, 3 = Otros tipos): ').strip()
        if diabetes_input in ('0', '1', '2', '3'):
            break
        print('Entrada inválida. Introduce 0, 1, 2 o 3.')
    tipo_diabetes = {'0': None, '1': 'A', '2': 'B', '3': 'Otros tipos'}[diabetes_input]
    while True:
        dioptria_input = input('Dioptrías del progenitor (0 = Ninguna, 1-10 = nivel; 10 = casi ciego): ').strip()
        if dioptria_input.isdigit() and 0 <= int(dioptria_input) <= 10:
            break
        print('Entrada inválida. Introduce un número del 0 al 10.')
    nivel_dioptria = int(dioptria_input) or None
    tiene_gafas = preguntar_sindrome('usa gafas')
    omnisciencia = preguntar_sindrome('omnisciencia') if genero_progenitor == 'M' else False
    adicciones = [
        nombre for nombre in ADICCIONES_PROBABILIDADES
        if preguntar_sindrome(f'antecedentes de {nombre}')
    ]
    opciones_entidad = {'0': None, '1': 'Anticristo', '2': 'DIOS'}
    while True:
        # Permite marcar al progenitor como entidad especial o dejarlo normal.
        entidad_input = input(
            f'¿{nombre_progenitor} es una entidad especial? '
            '(0 = No, 1 = Anticristo, 2 = DIOS): '
        ).strip()
        if entidad_input in opciones_entidad:
            break
        print('Entrada inválida. Introduce 0, 1 o 2.')
    entidad_especial = opciones_entidad[entidad_input]
    print(f'\n--- Rasgos Físicos del {nombre_progenitor} ---')
    colores_pelo_validos = list(COLORES_PELO)
    while True:
        pelo = input(f"Color de pelo de {nombre_progenitor} ({', '.join(colores_pelo_validos)}): ").strip().capitalize()
        if pelo in colores_pelo_validos:
            break
        print('Opción inválida. Elige uno de la lista.')
    colores_piel_validos = list(TONOS_PIEL)
    while True:
        piel = input(f"Color de piel de {nombre_progenitor} ({', '.join(colores_piel_validos)}): ").strip().capitalize()
        if piel in colores_piel_validos:
            break
        print('Opción inválida. Elige uno de la lista.')
    colores_ojos_validos = list(COLORES_OJOS)
    while True:
        ojos = input(
            f"Color de ojos de {nombre_progenitor} "
            f"({', '.join(colores_ojos_validos)}): "
        ).strip().capitalize()
        if ojos in colores_ojos_validos or ojos in ['Marron oscuro']:
            break
        print('Opción inválida. Elige uno de la lista.')
    cromosomas['fenotipo'] = {
        'pelo': pelo, 'piel': piel, 'ojos': ojos,
        **generar_detalles_fenotipo(),
    }
    cromosomas['sindromes'] = sindromes_progenitor
    cromosomas['rasgos_biologicos'] = rasgos_biologicos
    cromosomas['adicciones'] = adicciones
    cromosomas['condiciones_salud'] = [
        nombre for nombre in CONDICIONES_SALUD_PROBABILIDADES
        if preguntar_sindrome(f'{nombre} (mecánica ficticia)')
    ]
    cromosomas['entidad_especial'] = entidad_especial
    cromosomas['variantes'] = {'neurovariantes': neurovariantes, 'ludopathy': tiene_ludopathy, 'diabetes': tipo_diabetes, 'dioptria': nivel_dioptria, 'gafas': tiene_gafas, 'omnisciencia': omnisciencia}
    return cromosomas

def heredar_genoma(padre, madre, genero):
    """Mezcla alelos con reglas aleatorias simplificadas propias de este simulador."""
    genoma = {}
    origenes = {}
    # En los cromosomas 1-22 se toma un alelo de cada progenitor.
    for cromosoma in range(1, 23):
        genes_padre = padre[cromosoma]['genes']
        genes_madre = madre[cromosoma]['genes']
        if random.choice((True, False)):
            alelo_a, alelo_b = genes_padre[0], genes_madre[1]
        else:
            alelo_a, alelo_b = genes_madre[0], genes_padre[1]
        if alelo_a.lower() > alelo_b.lower():
            alelo_a, alelo_b = alelo_b, alelo_a
        genes_hijo = alelo_a + alelo_b
        genoma[cromosoma] = genes_hijo
        origenes[cromosoma] = 'Padre y Madre'
    # El cromosoma 23 sigue la regla de sexo definida por este simulador.
    genoma[23] = padre[23]['genes'] if genero == 'F' else madre[23]['genes']
    origenes[23] = 'Padre' if genero == 'F' else 'Madre'
    return (genoma, origenes)

def determinar_rasgos_hijo(padre, madre):
    """Calcula el pelo (Cr 15), la piel (Cr 16) y los ojos (Cr 19) según las reglas indicadas"""
    p_pelo = padre['fenotipo']['pelo']
    m_pelo = madre['fenotipo']['pelo']
    p_piel = padre['fenotipo']['piel']
    m_piel = madre['fenotipo']['piel']
    p_ojos = padre['fenotipo']['ojos']
    m_ojos = madre['fenotipo']['ojos']
    if p_piel == 'Albino' and m_piel == 'Albino':
        rand_val = random.randint(1, 100)
        if rand_val <= 40:
            piel_hijo = random.choice(['Blanco', 'Crema'])
        elif rand_val <= 65:
            piel_hijo = random.choice(['Marron', 'Oscuro'])
        elif rand_val <= 75:
            piel_hijo = 'Albino'
        else:
            piel_hijo = 'Mestizo'
    elif random.randint(1, 100000) == 1:
        piel_hijo = 'Albino'
    elif p_piel != m_piel and random.randint(1, 10) == 1:
        piel_hijo = 'Mestizo'
    else:
        piel_hijo = random.choice([p_piel, m_piel])
    if piel_hijo == 'Albino':
        pelo_hijo = 'Blanco'
        ojos_hijo = 'Rojo'
        return (pelo_hijo, piel_hijo, ojos_hijo)
    if p_pelo == 'Albino' and m_pelo == 'Albino':
        rand_val = random.randint(1, 100)
        if rand_val <= 25:
            pelo_hijo = 'Castaño'
        elif rand_val <= 50:
            pelo_hijo = 'Rubio'
        elif rand_val <= 60:
            pelo_hijo = 'Albino'
        else:
            pelo_hijo = random.choice(['Negro', 'Rojo', 'Naranja'])
    elif random.randint(1, 10000) == 1:
        pelo_hijo = 'Rojo'
    elif p_pelo == 'Castaño' and m_pelo == 'Castaño' and (random.randint(1, 5000) <= 1):
        pelo_hijo = 'Rubio'
    elif p_pelo == 'Rubio' and m_pelo == 'Rubio' and (random.randint(1, 4000) <= 1):
        pelo_hijo = 'Castaño'
    else:
        pelo_hijo = random.choice([p_pelo, m_pelo])
    if random.randint(1, 100) == 1:
        pelo_hijo = 'Naranja'
    restringidos = ['Verde', 'Pardo', 'Azul']
    if p_ojos in restringidos and m_ojos in restringidos:
        opciones_disponibles = ['Azul', 'Verde', 'Pardo', 'Rojo', 'Blancos']
        ojos_hijo = random.choice(opciones_disponibles)
    elif p_ojos == 'Pardo' and m_ojos == 'Pardo' and (random.randint(1, 5000) <= 1):
        ojos_hijo = 'Marron oscuro'
    elif p_ojos in ['Marron oscuro', 'Miel'] or m_ojos in ['Marron oscuro', 'Miel']:
        if random.randint(1, 100) <= 10:
            r_val = random.uniform(0, 10)
            if r_val <= 2:
                ojos_hijo = 'Azul'
            elif r_val <= 5:
                ojos_hijo = 'Verde'
            elif r_val <= 8:
                ojos_hijo = 'Pardo'
            elif r_val < 9.981:
                ojos_hijo = 'Rojo'
            elif r_val < 10:
                ojos_hijo = 'Blancos'
            else:
                ojos_hijo = 'Ceguera'
        else:
            ojos_hijo = random.choice([p_ojos, m_ojos])
    else:
        ojos_hijo = random.choice([p_ojos, m_ojos])
    return (pelo_hijo, piel_hijo, ojos_hijo)

def determinar_nacimiento():
    """Calcula el número de hijos y marca los eventos ficticios de gemelos o siameses."""
    gemelos_identicos = random.randint(1, 2000) in (290, 459)
    siameses = random.randint(1, 50000) == 19
    numero_hijos = 2 if gemelos_identicos or siameses else 1
    if gemelos_identicos:
        for siguiente_numero in range(3, 10):
            if random.randint(1, 2500) in (6, 9, 2041):
                numero_hijos = siguiente_numero
            else:
                break
        if numero_hijos == 9 and random.randint(1, 7) == 3:
            numero_hijos = 10
    return (numero_hijos, gemelos_identicos, siameses)

def determinar_dedos_extra():
    """Realiza una tirada independiente para cada mano y pie."""
    extremidades = ('mano izquierda', 'mano derecha', 'pie izquierdo', 'pie derecho')
    return [extremidad for extremidad in extremidades if random.randint(1, 700) == 1]

def determinar_evento_steven():
    """Comprueba el evento excepcional de Steven."""
    return random.randint(1, 4934993) == 1

def determinar_piel_al_reves():
    """Genera la mutación extremadamente rara y comprueba su supervivencia."""
    if random.randint(1, 249294992499) != 1:
        return (False, None, None)
    tirada_supervivencia = random.randint(1, 2000000)
    sobrevive = tirada_supervivencia == 18
    return (True, tirada_supervivencia, sobrevive)

def simular_hijo_interactivo():
    """Coordina las preguntas, tiradas aleatorias, cálculo de rasgos y creación del informe."""
    print('BIENVENIDO AL SIMULADOR GENÉTICO INTERACTIVO ')
    # Recopila calendario, progenitores y lugar para decidir identidad y nacionalidad.
    fecha_concepcion = pedir_fecha_concepcion()
    mes_gestacion, dias_gestacion = determinar_gestacion()
    fecha_nacimiento = fecha_concepcion + timedelta(days=dias_gestacion)
    minuto_nacimiento = random.randint(0, 23 * 60 + 59)
    hora_nacimiento = hora(minuto_nacimiento // 60, minuto_nacimiento % 60)
    signo_zodiacal = determinar_signo_zodiacal(fecha_nacimiento)
    pais_padre = pedir_pais('padre')
    pais_madre = pedir_pais('madre')
    while True:
        # La generación determina qué reglas de localidad pueden aplicarse.
        generacion_input = input(
            'Generación del bebé (1 = primera generación; golden baby desde la 4): '
        ).strip()
        if generacion_input.isdigit() and int(generacion_input) >= 1:
            break
        print('Entrada inválida. Introduce un número entero mayor o igual a 1.')
    generacion_bebe = int(generacion_input)
    nombre_padre = pedir_nombre_padre()
    nombre_madre = pedir_nombre_madre()
    apellido_padre = pedir_apellido('padre')
    apellido_madre = pedir_apellido('madre')
    pais_hijo = determinar_pais_hijo(pais_padre, pais_madre)
    localidad_nacimiento = determinar_localidad_nacimiento(
        pais_hijo,
        generacion=generacion_bebe - 1,
        es_primer_personaje=generacion_bebe == 1,
    )
    nace_en_atlantis = localidad_nacimiento == 'Atlantis'
    nacionalidad_hijo = 'ATL' if nace_en_atlantis else 'TER' if localidad_nacimiento == 'Espacio' else pais_hijo
    # Los datos parentales alimentan la herencia sanguínea, física y genética.
    padre_base = pedir_datos_progenitor('padre', 'M')
    madre_base = pedir_datos_progenitor('madre', 'F')
    genotipo_padre_biologico = crear_genotipo_biologico_fundador(
        'M', pais_padre, padre_base['rasgos_biologicos']
    )
    genotipo_madre_biologico = crear_genotipo_biologico_fundador(
        'F', pais_madre, madre_base['rasgos_biologicos']
    )
    grupo_sanguineo_hijo = determinar_grupo_sanguineo(padre_base['sangre']['grupo'], madre_base['sangre']['grupo'])
    rh_hijo = determinar_rh_hijo(padre_base['sangre']['rh'], madre_base['sangre']['rh'])
    tiene_sindrome_padres = len(padre_base['sindromes']) > 0 or len(madre_base['sindromes']) > 0
    genero_hijo = random.choice(['M', 'F'])
    sexo_cromosomico_hijo = genero_hijo
    c23_binario = 'Masc 1' if genero_hijo == 'M' else 'Fem 0'
    nombre_personaje, pais_origen_nombre, tiene_segundo_nombre = generar_nombre_hijo(genero_hijo, pais_padre, pais_madre, nombre_padre, apellido_padre, apellido_madre)
    es_steven = determinar_evento_steven()
    if es_steven:
        nombre_personaje = 'Steven Steven Steven'
    apodo_personaje = obtener_apodo(
        nombre_personaje, apellido_padre, f'{apellido_padre} {apellido_madre}'
    )
    if apodo_personaje:
        nombre_personaje = f'{nombre_personaje}, {apodo_personaje}'
    tiene_piel_al_reves, tirada_supervivencia_piel, sobrevive_piel_al_reves = determinar_piel_al_reves()
    numero_hijos, gemelos_identicos, siameses = determinar_nacimiento()
    entidad_especial_hijo = determinar_entidad_especial()
    entidades_parentales = (
        padre_base['entidad_especial'], madre_base['entidad_especial']
    )
    hay_progenitor_especial = any(entidades_parentales)
    roles_nacimiento = (
        asignar_roles_nacimiento_multiple(numero_hijos, entidades_parentales)
        if hay_progenitor_especial else [None] * numero_hijos
    )
    indice_hijo_representado = (
        random.randint(1, numero_hijos) if hay_progenitor_especial else 1
    )
    rol_nacimiento = roles_nacimiento[indice_hijo_representado - 1]
    entidad_progenitora = (
        'DIOS' if 'DIOS' in entidades_parentales
        else next((entidad for entidad in entidades_parentales if entidad), None)
    )
    rasgos_especiales = []
    es_inmortal = False
    adicciones = generar_adicciones((
        padre_base['adicciones'], madre_base['adicciones']
    ))
    extremidades_con_dedo_extra = determinar_dedos_extra()
    # Prepara los 23 cromosomas en el formato que requieren las reglas hereditarias.
    padre = {i: padre_base[i] for i in range(1, 23)}
    madre = {i: madre_base[i] for i in range(1, 23)}
    padre[23] = {'genes': 'AB' if genero_hijo == 'M' else 'ab', 'poder': 1 if genero_hijo == 'M' else 0}
    madre[23] = {'genes': 'AB' if genero_hijo == 'F' else 'ab', 'poder': 0 if genero_hijo == 'M' else 1}
    madre_tiene_poder_global = any((madre[i]['poder'] == 1 for i in range(1, 23)))
    genoma_hijo, origen_genoma = heredar_genoma(padre, madre, genero_hijo)
    pelo_hijo, piel_hijo, ojos_hijo = determinar_rasgos_hijo(padre_base, madre_base)
    if numero_hijos > 1 and random.randint(1, 100) <= 80:
        rasgo_a_cambiar = random.choice(['pelo', 'piel', 'ojos'])
        if rasgo_a_cambiar == 'pelo':
            pelo_hijo = random.choice(COLORES_PELO)
        elif rasgo_a_cambiar == 'piel':
            piel_hijo = random.choice(TONOS_PIEL)
        else:
            ojos_hijo = random.choice(COLORES_OJOS)
    tiene_segunda_cabeza_siamesa = es_steven
    if es_steven:
        pelo_hijo = 'Negro'
        piel_hijo = 'Negro'
        ojos_hijo = 'Blancos'
    if tiene_piel_al_reves:
        piel_hijo = 'Al revés'
    detalles_fenotipo = generar_detalles_fenotipo(padre_base, madre_base)
    poderes_naturales = []
    poderes_activos = set()
    cromosomas_mutados_positivos = set()
    for i in range(1, 24):
        if i == 23:
            poderes_naturales.append(f'Cromosoma 23: {obtener_nombre_poder(23, genero_hijo)}')
        else:
            tiene_poder, es_poder_nuevo, mutacion_positiva = evaluar_poder_cromosomico(i, padre, madre, genoma_hijo)
            if mutacion_positiva:
                cromosomas_mutados_positivos.add(i)
            if tiene_poder:
                detalle_poder = ' (poder nuevo, 3%)' if es_poder_nuevo else ''
                poderes_naturales.append(f'Cromosoma {i}: {obtener_nombre_poder(i, genero_hijo)}{detalle_poder}')
                poderes_activos.add(i)
    if nace_en_atlantis:
        poderes_naturales.append('Poder de nacimiento: POSEIDÓN')
    if rol_nacimiento in {'Singularidad', 'Arcángel', 'Rey Divino Infernal'}:
        poderes_activos = set(range(1, 23))
        poderes_naturales = [
            f'Cromosoma {numero}: {obtener_nombre_poder(numero, genero_hijo)}'
            for numero in range(1, 23)
        ]
    if rol_nacimiento == 'Singularidad':
        rasgos_especiales = ['Singularidad', 'Inmortalidad']
        es_inmortal = True
        tiene_segunda_cabeza_siamesa = False
        if tiene_piel_al_reves:
            piel_hijo = random.choice((
                padre_base['fenotipo']['piel'], madre_base['fenotipo']['piel']
            ))
            tiene_piel_al_reves = False
    elif rol_nacimiento == 'Arcángel':
        rasgos_especiales = ['Arcángel']
    elif rol_nacimiento == 'Rey Divino Infernal':
        rasgos_especiales = ['Rey Divino Infernal']
    mutaciones, poderes_mutantes = evaluar_mutaciones(
        genero_hijo, tiene_sindrome_padres
    )
    genero_hijo, es_intersexual, cambio_genero_simulado = (
        aplicar_reglas_genero_simulado(genero_hijo, mutaciones)
    )
    c23_binario = {
        'M': 'Masc 1',
        'F': 'Fem 0',
        'N': 'Neutro (simulación)',
    }[genero_hijo]
    poderes_naturales[-1] = (
        f'Cromosoma 23: {obtener_nombre_poder(23, genero_hijo)}'
    )
    genotipo_biologico_hijo = heredar_genotipo_biologico(
        sexo_cromosomico_hijo, genotipo_padre_biologico,
        genotipo_madre_biologico,
        pais_hijo, {pais_padre: 0.5, pais_madre: 0.5}
    )
    rasgos_biologicos, poderes_biologicos = evaluar_rasgos_biologicos(
        sexo_cromosomico_hijo, genotipo_biologico_hijo
    )
    mutaciones.extend(rasgos_biologicos)
    poderes_mutantes.extend(poderes_biologicos)
    while True:
        # Confirma si el árbol conocido de ambos progenitores es español.
        respuesta_pedigri = input(
            '¿Todo el árbol genealógico conocido de ambos progenitores es español? '
            '(0 = No/No se sabe, 1 = Sí): '
        ).strip()
        if respuesta_pedigri in {'0', '1'}:
            break
        print('Entrada inválida. Introduce 0 o 1.')
    tiene_pedigri_espanol = (
        respuesta_pedigri == '1' and generacion_bebe >= 4
    )
    if tiene_pedigri_espanol:
        poderes_mutantes.append('Golden baby')
    if es_steven:
        mutaciones.append('Evento excepcional de Steven')
        poderes_mutantes.append('Steven')
    if tiene_piel_al_reves:
        mutaciones.append('Piel al revés')
    mutaciones_especiales, poderes_especiales, tiene_omnisciencia = determinar_variantes_especiales(sexo_cromosomico_hijo, padre_base, madre_base)
    mutaciones.extend(mutaciones_especiales)
    poderes_mutantes.extend(poderes_especiales)
    tipo_cancer = determinar_tipo_cancer(genero_hijo)
    if tipo_cancer:
        mutaciones.append(tipo_cancer)
    trastorno_tid, poder_tid = determinar_tid()
    personalidades_tid = []
    if trastorno_tid:
        mutaciones.append(trastorno_tid)
        poderes_mutantes.append(poder_tid)
        personalidades_tid = generar_personalidades_tid(
            poderes_activos, genero_hijo
        )
    condiciones_salud = generar_condiciones_salud((
        padre_base['condiciones_salud'],
        madre_base['condiciones_salud'],
    ))
    _, _, resumen_vista = determinar_dioptrias(padre_base, madre_base, ojos_hijo)
    if tiene_enfermedad_genetica(mes_gestacion):
        mutaciones.append('Posible enfermedad genética (probabilidad adicional del 5% por gestación no novemesina)')
    if rol_nacimiento == 'Singularidad':
        mutaciones = []
        poderes_mutantes = sorted(
            PODERES_MUTANTES_CONOCIDOS | {'Singularidad', 'Inmortalidad'}
        )
        genoma_hijo.update({numero: 'AB' for numero in range(1, 23)})
        cromosomas_mutados_positivos.clear()
        rasgos_biologicos = []
        adicciones = []
        tipo_cancer = None
        resumen_vista = 'Vista perfecta'
    elif rol_nacimiento == 'Arcángel':
        poderes_mutantes.append('Arcángel')
    elif rol_nacimiento == 'Rey Divino Infernal':
        poderes_mutantes = sorted(
            TODOS_LOS_PODERES
            | {'Rey Divino Infernal', 'Nulificación de cromosomas'}
        )
        if entidad_progenitora == 'DIOS':
            poderes_mutantes.extend(('Cristo', 'Convertir agua en vino'))
            adicciones = sorted({*adicciones, 'alcohol'})
    reconocimientos = determinar_reconocimientos(genero_hijo, fecha_nacimiento, poderes_activos, genoma_hijo, tiene_autismo_y_tea='Autismo' in mutaciones_especiales and 'TEA' in mutaciones_especiales)
    # Genera el documento de identidad según la nacionalidad ya resuelta.
    tipo_documento, numero_documento = generar_documento(nacionalidad_hijo)
    if tiene_omnisciencia:
        reconocimientos.append('Vegetta GOD: omnisciencia')
    texto_guardar = []
    texto_guardar.append(f'FICHA GENÉTICA: {nombre_personaje}')
    genero_texto = {
        'M': 'Masculino',
        'F': 'Femenino',
        'N': 'Neutro (intersexual)',
    }[genero_hijo]
    texto_guardar.append(f'Género obtenido: {genero_texto}')
    texto_guardar.append(
        'Capacidad reproductiva en esta simulación: '
        + ('No' if es_intersexual or cambio_genero_simulado else 'Sí')
    )
    if cambio_genero_simulado:
        texto_guardar.append(
            'Cambio de género simulado (1 entre 1.000.000; sin reproducción)'
        )
    if es_intersexual:
        texto_guardar.append(
            'Género neutro por condición intersexual simulada; '
            'sin reproducción en el motor.'
        )
    texto_guardar.append(f'Configuración Cromosoma 23: {c23_binario}')
    texto_guardar.append(
        f"Rasgos físicos -> Pelo: {pelo_hijo} "
        f"({detalles_fenotipo['textura_pelo']}) | Piel: {piel_hijo} | "
        f"Ojos: {ojos_hijo} ({detalles_fenotipo['forma_ojos']}) | "
        f"Heterocromía: {'Sí' if detalles_fenotipo['heterocromia'] else 'No'}"
    )
    texto_guardar.append(
        'Pecas: ' + (', '.join(detalles_fenotipo['pecas']) or 'Ninguna')
    )
    texto_guardar.append(
        'Lunares: ' + (', '.join(detalles_fenotipo['lunares']) or 'Ninguno')
    )
    texto_guardar.append(
        'Marcas de nacimiento: '
        + (', '.join(detalles_fenotipo['marcas_nacimiento']) or 'Ninguna')
    )
    if tiene_piel_al_reves:
        texto_guardar.append(f"Evento de piel al revés: dado de 2.000.000 caras = {tirada_supervivencia_piel}; {('sobrevive' if sobrevive_piel_al_reves else 'no sobrevive')}")
    texto_guardar.append('Dedos extra: ' + (', '.join(extremidades_con_dedo_extra) if extremidades_con_dedo_extra else 'ninguno'))
    if tiene_segunda_cabeza_siamesa:
        texto_guardar.append('Rasgo especial: segunda cabeza siamesa')
    if es_steven:
        texto_guardar.append('Evento especial: Steven (probabilidad 1 entre 4.934.993)')
    texto_guardar.append(f'Vista: {resumen_vista}')
    texto_guardar.append(f"Fecha de concepción: {fecha_concepcion.strftime('%d/%m/%Y')}")
    texto_guardar.append(f'Gestación: {mes_gestacion} meses ({dias_gestacion} días)')
    texto_guardar.append(f"Fecha estimada de nacimiento: {fecha_nacimiento.strftime('%d/%m/%Y')}")
    texto_guardar.append(f"Hora de nacimiento: {hora_nacimiento.strftime('%H:%M')}")
    texto_guardar.append(f'Signo zodiacal: {signo_zodiacal}')
    lugar_nacimiento = (
        localidad_nacimiento
        if localidad_nacimiento in {'Atlantis', 'Espacio', 'EDEN'}
        else f'{localidad_nacimiento}, {formatear_pais(pais_hijo)}'
    )
    texto_guardar.append(f'Lugar de nacimiento: {lugar_nacimiento}')
    texto_guardar.append(f'País del padre: {formatear_pais(pais_padre)}')
    texto_guardar.append(f'País de la madre: {formatear_pais(pais_madre)}')
    texto_guardar.append(f'Nacionalidad del hijo/a: {formatear_pais(nacionalidad_hijo)}')
    texto_guardar.append(f'Región de nacimiento: {obtener_region(pais_hijo)}')
    texto_guardar.append(f'Documento: {tipo_documento} | Número: {numero_documento}')
    texto_guardar.append(f"Origen del nombre: {formatear_pais(pais_origen_nombre)} ({('segundo nombre incluido' if tiene_segundo_nombre else 'sin segundo nombre')})")
    texto_guardar.append(f'Grupo sanguíneo y Rh: {grupo_sanguineo_hijo} ({rh_hijo})')
    nombres_nacimiento = {1: 'hijo/a único/a', 2: 'gemelos', 3: 'trillizos idénticos', 4: 'cuatrillizos idénticos', 5: 'quintillizos idénticos', 6: 'sextillizos idénticos', 7: 'septillizos idénticos', 8: 'octillizos idénticos', 9: 'nonellizos idénticos', 10: 'decillizos idénticos'}
    texto_guardar.append(f"Número de hijos: {numero_hijos} ({(nombres_nacimiento[numero_hijos] if numero_hijos in nombres_nacimiento else 'múltiples')})")
    if hay_progenitor_especial:
        texto_guardar.append(
            f'Bebé representado: {indice_hijo_representado} de {numero_hijos}'
        )
        texto_guardar.append(
            'Roles de la camada: '
            + '; '.join(
                f'{indice}: {rol}'
                for indice, rol in enumerate(roles_nacimiento, 1)
            )
        )
    if entidad_especial_hijo:
        texto_guardar.append(f'Entidad especial: {entidad_especial_hijo}')
    if rasgos_especiales:
        texto_guardar.append(f'Rasgo especial: {", ".join(rasgos_especiales)}')
    if es_inmortal:
        texto_guardar.append('Inmortal: Sí')
    if adicciones:
        texto_guardar.append(
            f'Conductas/adicciones simuladas (no diagnóstico): {", ".join(adicciones)}'
        )
    if gemelos_identicos:
        texto_guardar.append('Nacimiento: gemelos idénticos')
    if siameses:
        texto_guardar.append('Nacimiento: siameses')
    texto_guardar.append(f"¿Algún padre aportó historial de síndromes?: {('Sí (+12% mutación)' if tiene_sindrome_padres else 'No')}")
    texto_guardar.append(
        'Rasgos biológicos heredados: '
        + (', '.join(rasgos_biologicos) or 'Ninguno')
    )
    if tiene_pedigri_espanol:
        texto_guardar.append(
            f'Poder especial por ascendencia: Golden baby '
            f'(generación {generacion_bebe})'
        )
    texto_guardar.append(
        'Condiciones de salud simuladas (no diagnóstico): '
        + (', '.join(condiciones_salud) or 'Ninguna')
    )
    texto_guardar.append(f"¿La madre tenía poder base activo?: {('Sí' if madre_tiene_poder_global else 'No')}")
    texto_guardar.append('\n[DATOS DEL PADRE]')
    texto_guardar.append(f"  Rasgos: Pelo={padre_base['fenotipo']['pelo']}, Piel={padre_base['fenotipo']['piel']}, Ojos={padre_base['fenotipo']['ojos']}")
    texto_guardar.append(f'  Nombre: {nombre_padre}')
    texto_guardar.append(f'  Apellido: {apellido_padre}')
    texto_guardar.append(f"  Síndromes del Padre: {(', '.join(padre_base['sindromes']) if padre_base['sindromes'] else 'Ninguno')}")
    if padre_base['entidad_especial']:
        texto_guardar.append(
            f"  Entidad especial del Padre: {padre_base['entidad_especial']}"
        )
    if padre_base['adicciones']:
        texto_guardar.append(
            f"  Conductas/adicciones simuladas (no diagnóstico): "
            f"{', '.join(padre_base['adicciones'])}"
        )
    texto_guardar.append(f"  Variantes del Padre: {', '.join(padre_base['variantes']['neurovariantes']) or 'Ninguna'}; ludopathy={('Sí' if padre_base['variantes']['ludopathy'] else 'No')}; diabetes={padre_base['variantes']['diabetes'] or 'No'}; dioptrías={padre_base['variantes']['dioptria'] or 'Ninguna'}; gafas={('Sí' if padre_base['variantes']['gafas'] else 'No')}; omnisciencia={('Sí' if padre_base['variantes']['omnisciencia'] else 'No')}")
    texto_guardar.append(f"  Grupo sanguíneo y Rh: {padre_base['sangre']['grupo']} ({padre_base['sangre']['rh']})")
    for i in range(1, 24):
        texto_guardar.append(f"  Cr {i:02d}: Genes=[{padre[i]['genes']}] Poder=[{padre[i]['poder']}]")
    texto_guardar.append('\n[DATOS DE LA MADRE]')
    texto_guardar.append(f"  Rasgos: Pelo={madre_base['fenotipo']['pelo']}, Piel={madre_base['fenotipo']['piel']}, Ojos={madre_base['fenotipo']['ojos']}")
    texto_guardar.append(f'  Nombre: {nombre_madre}')
    texto_guardar.append(f'  Apellido: {apellido_madre}')
    texto_guardar.append(f"  Síndromes de la Madre: {(', '.join(madre_base['sindromes']) if madre_base['sindromes'] else 'Ninguna')}")
    if madre_base['entidad_especial']:
        texto_guardar.append(
            f"  Entidad especial de la Madre: {madre_base['entidad_especial']}"
        )
    if madre_base['adicciones']:
        texto_guardar.append(
            f"  Conductas/adicciones simuladas (no diagnóstico): "
            f"{', '.join(madre_base['adicciones'])}"
        )
    texto_guardar.append(f"  Variantes de la Madre: {', '.join(madre_base['variantes']['neurovariantes']) or 'Ninguna'}; ludopathy={('Sí' if madre_base['variantes']['ludopathy'] else 'No')}; diabetes={madre_base['variantes']['diabetes'] or 'No'}; dioptrías={madre_base['variantes']['dioptria'] or 'Ninguna'}; gafas={('Sí' if madre_base['variantes']['gafas'] else 'No')}")
    texto_guardar.append(f"  Grupo sanguíneo y Rh: {madre_base['sangre']['grupo']} ({madre_base['sangre']['rh']})")
    for i in range(1, 24):
        texto_guardar.append(f"  Cr {i:02d}: Genes=[{madre[i]['genes']}] Poder=[{madre[i]['poder']}]")
    texto_guardar.append('\n[GENOMA FINAL DEL HIJO (Mezcla de Alelos)]')
    for i in range(1, 24):
        detalle_mutacion = ' (+ por mutación, 6%)' if i in cromosomas_mutados_positivos else ''
        texto_guardar.append(f'  Cr {i:02d}: [{genoma_hijo[i]}] (Alelo cruzado, origen parental: {origen_genoma[i]}){detalle_mutacion}')
    texto_guardar.append('\n[PODERES Y AFINIDADES NATURALES]')
    if poderes_naturales:
        for poder in poderes_naturales:
            texto_guardar.append(f'  - [ACTIVO] {poder}')
    else:
        texto_guardar.append("  - [NINGUNO] No se cumplieron requisitos binarios o la madre es 'ab'.")
    texto_guardar.append('\n[MUTACIONES Y SÍNDROMES]')
    if mutaciones:
        for mut in mutaciones:
            texto_guardar.append(f'  - {mut}')
        if poderes_mutantes:
            texto_guardar.append('  - PODERES MUTANTES DESPERTADOS:')
            for pm in poderes_mutantes:
                texto_guardar.append(f'    * [DESPIERTO] {pm}')
    else:
        texto_guardar.append('  - Genoma estable sin mutaciones.')
    if personalidades_tid:
        texto_guardar.append(
            '\n[PERSONALIDADES ALTERNATIVAS — MECÁNICA FICTICIA]'
        )
        texto_guardar.append(
            'Cada poder cromosómico se invierte si el D100 da 1, 6, 7, 95 o 99.'
        )
        for personalidad in personalidades_tid:
            texto_guardar.append(
                f"  {personalidad['nombre']} "
                f"(género simulado: {personalidad['genero_simulado']})"
            )
            texto_guardar.append(
                f"    Poderes: {', '.join(personalidad['poderes']) or 'Ninguno'}"
            )
    texto_guardar.append('__________')
    texto_guardar.extend(reconocimientos)
    if fecha_nacimiento == date.today():
        texto_guardar.append('¡Feliz cumpleaños!')
    if tipo_cancer:
        texto_guardar.append('tienes cáncer Andy...')
    texto_guardar.append('')
    texto_guardar.extend(MENSAJE_CIERRE_FICHA)
    informe = '\n'.join(texto_guardar)
    print(informe)
    return informe


def exportar_informe_excel(informe):
    """Distribuye los campos de la ficha en hojas temáticas filtrables."""
    hojas = {
        'Identificación': [],
        'Cuerpo': [],
        'Poderes': [],
        'Cromosomas': [],
        'Deficiencias': [],
        'Familia': [],
        'Otros': [],
    }
    seccion = 'Ficha'
    encabezado_familiar = None

    for linea in informe.splitlines():
        texto = linea.strip()
        if not texto or set(texto) <= {'=', '-', '_'}:
            continue
        if texto.startswith('[') and texto.endswith(']'):
            seccion = texto[1:-1].strip()
            encabezado_familiar = (
                'Padre' if seccion == 'DATOS DEL PADRE'
                else 'Madre' if seccion == 'DATOS DE LA MADRE'
                else None
            )
            continue

        campo, separador, valor = texto.partition(':')
        if not separador:
            campo, valor = 'Detalle', texto
        campo = campo.strip()
        valor = valor.strip()
        campo_normalizado = campo.casefold()
        seccion_normalizada = seccion.casefold()

        if encabezado_familiar:
            categoria = 'Familia'
            campo = f'{encabezado_familiar} - {campo}'
        elif 'genoma final' in seccion_normalizada:
            categoria = 'Cromosomas'
        elif 'poderes y afinidades' in seccion_normalizada:
            categoria = 'Poderes'
        elif 'personalidades alternativas' in seccion_normalizada:
            categoria = 'Poderes'
        elif 'mutaciones y síndromes' in seccion_normalizada:
            categoria = (
                'Poderes'
                if 'poder' in campo_normalizado or 'poder' in valor.casefold()
                else 'Deficiencias'
            )
        elif any(
            termino in campo_normalizado
            for termino in ('cromosoma', 'genoma', 'genotipo', 'alelo')
        ) or campo_normalizado.startswith('cr '):
            categoria = 'Cromosomas'
        elif any(
            termino in campo_normalizado
            for termino in ('poder', 'afinidad', 'omnisciencia')
        ):
            categoria = 'Poderes'
        elif any(
            termino in campo_normalizado
            for termino in (
                'síndrome', 'mutación', 'condición', 'salud',
                'deficiencia', 'adicción', 'discapacidad',
            )
        ):
            categoria = 'Deficiencias'
        elif any(
            termino in campo_normalizado
            for termino in (
                'piel', 'ojos', 'pelo', 'pecas', 'lunares',
                'marca de nacimiento', 'rasgos físicos', 'dedos',
                'vista', 'heterocromía', 'textura', 'sanguíneo',
            )
        ):
            categoria = 'Cuerpo'
        elif any(
            termino in campo_normalizado
            for termino in ('padre', 'madre', 'pareja', 'hijo', 'familia')
        ):
            categoria = 'Familia'
        else:
            categoria = 'Identificación'

        hojas[categoria].append((seccion, campo, valor))

    libro = Workbook()
    for indice, (nombre, filas) in enumerate(hojas.items()):
        agregar_hoja_tabla(
            libro,
            nombre,
            ('Sección', 'Campo', 'Valor'),
            filas,
            f'Datos_{indice + 1}',
        )
    return guardar_libro_unico(libro, 'EdenInfinity')


if __name__ == '__main__':
    informe_generado = simular_hijo_interactivo()
    ruta_excel = exportar_informe_excel(informe_generado)
    print(f'\nLa ficha se guardó en un libro Excel nuevo: {ruta_excel}')
