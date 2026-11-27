"""Reglas, catálogos y flujo interactivo de la simulación Eden Infinity."""

# Cabrón, no me copies el código original de ©IzanDragoMorato
# Importa `random` para usar ese módulo en este archivo.
import random
# Importa `string` para usar ese módulo en este archivo.
import string
# Importa `unicodedata` para usar ese módulo en este archivo.
import unicodedata
# Importa `os` para usar ese módulo en este archivo.
import os
# Importa los nombres de `lru_cache` desde `functools`.
from functools import lru_cache
# Importa los nombres de `date, datetime, timedelta` desde `datetime`.
from datetime import date, datetime, timedelta
# Importa los nombres de `time as hora` desde `datetime`.
from datetime import time as hora

# Tablas de control para los identificadores sintéticos con dígito de verificación.
# Define la constante `_LETRAS_DNI` con el valor fijo `'TRWAGMYFPDXBNJZSQVHLCKE'`.
_LETRAS_DNI = "TRWAGMYFPDXBNJZSQVHLCKE"
# Define `_VERHOEFF_D`, la tabla que usa el algoritmo Verhoeff para validar dígitos.
_VERHOEFF_D = (
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (1, 2, 3, 4, 0, 6, 7, 8, 9, 5),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (2, 3, 4, 0, 1, 7, 8, 9, 5, 6),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (3, 4, 0, 1, 2, 8, 9, 5, 6, 7),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (4, 0, 1, 2, 3, 9, 5, 6, 7, 8),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (5, 9, 8, 7, 6, 0, 4, 3, 2, 1),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (6, 5, 9, 8, 7, 1, 0, 4, 3, 2),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (7, 6, 5, 9, 8, 2, 1, 0, 4, 3),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (8, 7, 6, 5, 9, 3, 2, 1, 0, 4),
    # Define una fila de la tabla `_VERHOEFF_D` que usa el algoritmo Verhoeff.
    (9, 8, 7, 6, 5, 4, 3, 2, 1, 0),
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)
# Define `_VERHOEFF_P`, la tabla que usa el algoritmo Verhoeff para validar dígitos.
_VERHOEFF_P = (
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (1, 5, 7, 6, 2, 8, 3, 0, 9, 4),
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (5, 8, 0, 3, 7, 9, 6, 1, 4, 2),
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (8, 9, 1, 6, 0, 4, 3, 5, 2, 7),
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (9, 4, 5, 3, 1, 2, 6, 8, 7, 0),
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (4, 2, 8, 6, 5, 7, 3, 9, 0, 1),
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (2, 7, 9, 3, 8, 0, 6, 4, 1, 5),
    # Define una fila de la tabla `_VERHOEFF_P` que usa el algoritmo Verhoeff.
    (7, 0, 4, 6, 9, 1, 3, 2, 5, 8),
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)

# Catálogo de países y regiones con documentos genéricos, siempre ficticios.
# Define la constante `_PAISES_DOCUMENTO_NACIONAL` con el resultado de llamar a `set`.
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
# Define la constante `_TIPO_DOCUMENTO_POR_PAIS` con una colección construida a partir de los elementos que cumplen su condición.
_TIPO_DOCUMENTO_POR_PAIS = {
    # Define el dato `pais` y su valor o anotación `: "Documento nacional de identidad sintético"`.
    # Completa la expresión con `pais: "Documento nacional de identidad sintético"` para calcular el valor que necesita la instrucción.
    pais: "Documento nacional de identidad sintético"
    # Recorre `_PAISES_DOCUMENTO_NACIONAL` y asigna cada elemento a `pais`.
    for pais in _PAISES_DOCUMENTO_NACIONAL
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}
# Llama a `_TIPO_DOCUMENTO_POR_PAIS.update` para actualizar las entradas de una estructura.
_TIPO_DOCUMENTO_POR_PAIS.update({
    # Registra `"US"` junto con el valor asociado a esa clave en `el catálogo`.
    "US": "Documento estatal de identidad estadounidense sintético",
    # Registra `"GB"` junto con el valor asociado a esa clave en `el catálogo`.
    "GB": "Pasaporte británico sintético",
    # Registra `"AU"` junto con el valor asociado a esa clave en `el catálogo`.
    "AU": "Pasaporte australiano sintético",
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `"AD"` junto con el valor asociado a esa clave en `el catálogo`.
    "AD": "DNI andorrano sintético",
    # Registra `"FI"` junto con el valor asociado a esa clave en `el catálogo`.
    "FI": "Documento de identidad finlandés sintético",
    # Registra `"MA"` junto con el valor asociado a esa clave en `el catálogo`.
    "MA": "Tarjeta nacional de identidad marroquí sintética",
    # Registra `"CN"` junto con el valor asociado a esa clave en `el catálogo`.
    "CN": "Documento de identidad de residente chino sintético",
    # Registra `"KP"` junto con el valor asociado a esa clave en `el catálogo`.
    "KP": "Documento de identidad norcoreano sintético",
    # Registra `"RU"` junto con el valor asociado a esa clave en `el catálogo`.
    "RU": "Pasaporte interno ruso sintético",
# Completa los argumentos de la llamada a `_TIPO_DOCUMENTO_POR_PAIS.update`.
})

# Cierre reutilizado en cada ficha antes de imprimirla o guardarla.
# Define la constante `MENSAJE_CIERRE_FICHA` con una tupla con los elementos indicados.
MENSAJE_CIERRE_FICHA = (
    # Añade este elemento a la estructura de datos `MENSAJE_CIERRE_FICHA`.
    "🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬",
    # Añade este elemento a la estructura de datos `MENSAJE_CIERRE_FICHA`.
    "Has creado una aberración genética: saco de cromosomas a medio cocer.",
    # Añade este elemento a la estructura de datos `MENSAJE_CIERRE_FICHA`.
    "🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬🧬",
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)


# Declara la función `_generar_dni_espanol` y comienza su definición.
def _generar_dni_espanol(rng):
    # Guarda en `numero` el resultado de llamar a `rng.randrange`.
    numero = rng.randrange(100_000_000)
    # Guarda en `digitos` el resultado de `f'{numero:08d}'`.
    digitos = f"{numero:08d}"
    # Devuelve `"DNI español sintético", f"{digitos}{_LETRAS_DNI[numero % 23]}"` como resultado de la función.
    return "DNI español sintético", f"{digitos}{_LETRAS_DNI[numero % 23]}"


# Declara la función `_es_verhoeff_valido` y comienza su definición.
def _es_verhoeff_valido(numero):
    # Guarda en `estado` el valor fijo `0`.
    estado = 0
    # Recorre `enumerate(reversed(numero))` y asigna cada elemento a `indice, digito`.
    for indice, digito in enumerate(reversed(numero)):
        # Guarda en `estado` el resultado de `_VERHOEFF_D[estado][_VERHOEFF_P[indice % 8][int(digito)]]`.
        estado = _VERHOEFF_D[estado][_VERHOEFF_P[indice % 8][int(digito)]]
    # Devuelve `estado == 0` como resultado de la función.
    return estado == 0
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"


# Declara la función `_generar_aadhaar_indio` y comienza su definición.
def _generar_aadhaar_indio(rng):
    # Guarda en `primeros` el resultado de llamar a `str`.
    primeros = str(rng.randrange(20_000_000_000, 100_000_000_000))
    # Recorre `range(10)` y asigna cada elemento a `verificador`.
    for verificador in range(10):
        # Guarda en `candidato` el resultado de `f'{primeros}{verificador}'`.
        candidato = f"{primeros}{verificador}"
        # Evalúa `_es_verhoeff_valido(candidato)` y ejecuta el bloque si resulta verdadero.
        if _es_verhoeff_valido(candidato):
            # Devuelve `"Aadhaar indio sintético", candidato` como resultado de la función.
            return "Aadhaar indio sintético", candidato
    # Lanza `RuntimeError("No se pudo calcular el dígito de control Verhoeff.")` para comunicar el error.
    raise RuntimeError("No se pudo calcular el dígito de control Verhoeff.")


# Declara la función `_generar_cpf_brasileno` y comienza su definición.
def _generar_cpf_brasileno(rng):
    # Guarda en `digitos` una colección construida a partir de los elementos que cumplen su condición.
    digitos = [rng.randrange(10) for _ in range(9)]
    # Repite el bloque mientras se cumpla la condición `len(set(digitos)) == 1`.
    # Repite el bloque mientras `len(set(digitos)) == 1` siga siendo verdadera.
    # Repite el bloque mientras `len(set(digitos)) == 1` siga siendo verdadera.
    # Repite el bloque mientras `len(set(digitos)) == 1` sea verdadero.
    # Repite el bloque mientras `len(set(digitos)) == 1` sea verdadero.
    # Repite el bloque mientras `len(set(digitos)) == 1` sea verdadero.
    # Repite el bloque mientras `len(set(digitos)) == 1` sea verdadero.
    # Repite el bloque mientras `len(set(digitos)) == 1` sea verdadero.
    while len(set(digitos)) == 1:
        # Guarda en `digitos` una colección construida a partir de los elementos que cumplen su condición.
        digitos = [rng.randrange(10) for _ in range(9)]

    # Recorre `(9, 10)` y asigna cada elemento a `cantidad`.
    for cantidad in (9, 10):
        # Guarda en `suma` el resultado de llamar a `sum`.
        suma = sum(
            # Completa los argumentos de la llamada a `sum`.
            digito * peso
            # Recorre `zip(digitos, range(cantidad + 1, 1, -1))` y asigna cada elemento a `digito, peso`.
            for digito, peso in zip(digitos, range(cantidad + 1, 1, -1))
        # Cierra la llamada a `sum`.
        # Cierra la llamada a `sum`.
        )
        # Guarda en `resto` el resultado de la operación `suma % 11`.
        resto = suma % 11
        # Llama a `digitos.append` para añadir un elemento a una lista.
        digitos.append(0 if resto < 2 else 11 - resto)
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"

    # Guarda en `valor` el resultado de llamar a `''.join`.
    valor = "".join(map(str, digitos))
    # Devuelve `"CPF brasileño sintético", f"{valor[:3]}.{valor[3:6]}.{valor[6:9]}-{valor[9:]}"` como resultado de la función.
    return "CPF brasileño sintético", f"{valor[:3]}.{valor[3:6]}.{valor[6:9]}-{valor[9:]}"


# Declara la función `_generar_rut_chileno` y comienza su definición.
def _generar_rut_chileno(rng):
    # Guarda en `numero` el resultado de llamar a `rng.randrange`.
    numero = rng.randrange(1_000_000, 100_000_000)
    # Guarda en `suma` el resultado de llamar a `sum`.
    suma = sum(
        # Ejecuta `int` con los valores indicados y obtiene su resultado.
        int(digito) * peso
        # Recorre `zip(str(numero)[::-1], (2, 3, 4, 5, 6, 7) * 2)` y asigna cada elemento a `digito, peso`.
        for digito, peso in zip(str(numero)[::-1], (2, 3, 4, 5, 6, 7) * 2)
    # Cierra la llamada a `sum`.
    # Cierra la llamada a `sum`.
    )
    # Guarda en `verificador` el resultado de la operación `11 - suma % 11`.
    verificador = 11 - suma % 11
    # Guarda en `letra` el resultado de `'0' if verificador == 11 else 'K' if verificador == 10 else str(verificador)`.
    letra = "0" if verificador == 11 else "K" if verificador == 10 else str(verificador)
    # Devuelve `"RUT chileno sintético", f"{numero}-{letra}"` como resultado de la función.
    return "RUT chileno sintético", f"{numero}-{letra}"


# Declara la función `_generar_nif_portugues` y comienza su definición.
def _generar_nif_portugues(rng):
    # Guarda en `primeros` una colección construida a partir de los elementos que cumplen su condición.
    primeros = [rng.randrange(10) for _ in range(8)]
    # Guarda en `suma` el resultado de llamar a `sum`.
    suma = sum(digito * peso for digito, peso in zip(primeros, range(9, 1, -1)))
    # Guarda en `verificador` el resultado de la operación `(11 - suma % 11) % 11`.
    verificador = (11 - suma % 11) % 11
    # Guarda en `digitos` el resultado de llamar a `''.join`.
    digitos = "".join(map(str, (*primeros, verificador if verificador < 10 else 0)))
    # Devuelve `"NIF portugués sintético", digitos` como resultado de la función.
    return "NIF portugués sintético", digitos


# Declara la función `_generar_bsn_neerlandes` y comienza su definición.
def _generar_bsn_neerlandes(rng):
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `primeros` una colección construida a partir de los elementos que cumplen su condición.
        primeros = [rng.randrange(10) for _ in range(8)]
        # Evalúa `primeros[0] == 0` y ejecuta el bloque si resulta verdadero.
        if primeros[0] == 0:
            # Salta al siguiente ciclo del bucle actual.
            continue
        # Guarda en `suma` el resultado de llamar a `sum`.
        suma = sum(digito * peso for digito, peso in zip(primeros, range(9, 1, -1)))
        # Guarda en `verificador` el resultado de la operación `-suma % 11`.
        verificador = (-suma) % 11
        # Evalúa `verificador < 10` y ejecuta el bloque si resulta verdadero.
        if verificador < 10:
            # Guarda en `digitos` el resultado de llamar a `''.join`.
            digitos = "".join(map(str, (*primeros, verificador)))
            # Devuelve `"BSN neerlandés sintético", digitos` como resultado de la función.
            return "BSN neerlandés sintético", digitos


# Declara la función `_generar_sin_canadiense` y comienza su definición.
def _generar_sin_canadiense(rng):
    # Guarda en `primeros` una colección construida a partir de los elementos que cumplen su condición.
    primeros = [rng.randrange(10) for _ in range(8)]
    # Guarda en `suma` el valor fijo `0`.
    suma = 0
    # Recorre `enumerate(primeros)` y asigna cada elemento a `indice, digito`.
    for indice, digito in enumerate(primeros):
        # Guarda en `valor` el resultado de `digito * 2 if indice % 2 == 1 else digito`.
        valor = digito * 2 if indice % 2 == 1 else digito
        # Actualiza `suma` aplicándole `` y el valor indicado.
        suma += valor - 9 if valor > 9 else valor
    # Guarda en `verificador` el resultado de la operación `-suma % 10`.
    verificador = (-suma) % 10
    # Guarda en `digitos` el resultado de llamar a `''.join`.
    digitos = "".join(map(str, (*primeros, verificador)))
    # Devuelve `"SIN canadiense sintético", digitos` como resultado de la función.
    return "SIN canadiense sintético", digitos


# Declara la función `_generar_my_number_japones` y comienza su definición.
def _generar_my_number_japones(rng):
    # Guarda en `primeros` una colección construida a partir de los elementos que cumplen su condición.
    primeros = [rng.randrange(10) for _ in range(11)]
    # Guarda en `suma` el resultado de llamar a `sum`.
    suma = sum(
        # Completa los argumentos de la llamada a `sum`.
        digito * peso
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Recorre `zip(reversed(primeros), (2, 3, 4, 5, 6, 7) * 2)` y asigna cada elemento a `digito, peso`.
        for digito, peso in zip(reversed(primeros), (2, 3, 4, 5, 6, 7) * 2)
    # Cierra la llamada a `sum`.
    # Cierra la llamada a `sum`.
    )
    # Guarda en `resto` el resultado de la operación `suma % 11`.
    resto = suma % 11
    # Guarda en `verificador` el resultado de `0 if resto < 2 else 11 - resto`.
    verificador = 0 if resto < 2 else 11 - resto
    # Guarda en `digitos` el resultado de llamar a `''.join`.
    digitos = "".join(map(str, (*primeros, verificador)))
    # Devuelve `"My Number japonés sintético", digitos` como resultado de la función.
    return "My Number japonés sintético", digitos


# Declara la función `_generar_tckn_turco` y comienza su definición.
def _generar_tckn_turco(rng):
    # Guarda en `digitos` una lista con los elementos indicados.
    digitos = [rng.randrange(1, 10), *(rng.randrange(10) for _ in range(8))]
    # Guarda en `decimo` el resultado de la operación `(sum(digitos[::2]) * 7 - sum(digitos[1::2])) % 10`.
    decimo = (sum(digitos[::2]) * 7 - sum(digitos[1::2])) % 10
    # Llama a `digitos.append` para añadir un elemento a una lista.
    digitos.append(decimo)
    # Llama a `digitos.append` para añadir un elemento a una lista.
    digitos.append(sum(digitos) % 10)
    # Devuelve `"TCKN turco sintético", "".join(map(str, digitos))` como resultado de la función.
    return "TCKN turco sintético", "".join(map(str, digitos))


# Declara la función `_generar_identificador_sintetico` y comienza su definición.
def _generar_identificador_sintetico(rng, tipo):
    # Guarda en `hexadecimal` el resultado de `f'{rng.getrandbits(24):06X}'`.
    hexadecimal = f"{rng.getrandbits(24):06X}"
    # Guarda en `valor` el resultado de llamar a `int`.
    valor = int(hexadecimal, 16)
    # Guarda en `orden_letras` el resultado de llamar a `list`.
    orden_letras = list(string.ascii_uppercase)
    # Ejecuta `rng.shuffle` con los valores indicados y obtiene su resultado.
    rng.shuffle(orden_letras)
    # Guarda en `letra_1` el resultado de `orden_letras[valor % 26]`.
    letra_1 = orden_letras[valor % 26]
    # Guarda en `letra_2` el resultado de `orden_letras[(valor // 26 + valor % 26) % 26]`.
    letra_2 = orden_letras[(valor // 26 + valor % 26) % 26]
    # Devuelve `tipo, f"{hexadecimal}{letra_1}{letra_2}"` como resultado de la función.
    return tipo, f"{hexadecimal}{letra_1}{letra_2}"


# Declara la función `_generar_documento_sintetico` y comienza su definición.
def _generar_documento_sintetico(rng, pais, tipo):
# "Cabrón, no me copies el código original de ©IzanDragoMorato"
    """Genera un marcador de prueba que no sigue el formato oficial del país."""
    # Devuelve `tipo, f"SIM-{pais}-{rng.getrandbits(32):08X}"` como resultado de la función.
    return tipo, f"SIM-{pais}-{rng.getrandbits(32):08X}"


# Declara la función `generar_documento` y comienza su definición.
def generar_documento(pais, semilla=None):
    """Genera un identificador sintético; nunca representa una identidad real."""
    # Guarda en `pais` el resultado de llamar a `pais.upper`.
    pais = pais.upper()
    # Evalúa `pais == "UK"` y ejecuta el bloque si resulta verdadero.
    if pais == "UK":
        # Guarda en `pais` el valor fijo `'GB'`.
        pais = "GB"
    # Guarda en `rng` el resultado de llamar a `random.Random`.
    rng = random.Random(semilla)
    # Guarda en `generadores` un diccionario con las entradas indicadas.
    generadores = {
        # Registra `"ES"` junto con el valor asociado a esa clave en `generadores`.
        "ES": _generar_dni_espanol,
        # Registra `"BR"` junto con el valor asociado a esa clave en `generadores`.
        "BR": _generar_cpf_brasileno,
        # Registra `"CL"` junto con el valor asociado a esa clave en `generadores`.
        "CL": _generar_rut_chileno,
        # Registra `"PT"` junto con el valor asociado a esa clave en `generadores`.
        "PT": _generar_nif_portugues,
        # Registra `"NL"` junto con el valor asociado a esa clave en `generadores`.
        "NL": _generar_bsn_neerlandes,
        # Registra `"CA"` junto con el valor asociado a esa clave en `generadores`.
        "CA": _generar_sin_canadiense,
        # Registra `"IN"` junto con el valor asociado a esa clave en `generadores`.
        "IN": _generar_aadhaar_indio,
        # Registra `"JP"` junto con el valor asociado a esa clave en `generadores`.
        "JP": _generar_my_number_japones,
        # Registra `"TR"` junto con el valor asociado a esa clave en `generadores`.
        "TR": _generar_tckn_turco,
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    }

    # Evalúa `pais in {"ATL", "TER"}` y ejecuta el bloque si resulta verdadero.
    if pais in {"ATL", "TER"}:
        # Devuelve `_generar_identificador_sintetico(` como resultado de la función.
        return _generar_identificador_sintetico(
            # Completa los argumentos de la llamada a `_generar_identificador_sintetico`.
            rng, "Documento ficticio (hexadecimal)"
        # Cierra la llamada a `_generar_identificador_sintetico`.
        # Cierra la llamada a `_generar_identificador_sintetico`.
        )
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"

    # Guarda en `generar` el resultado de llamar a `generadores.get`.
    generar = generadores.get(pais)
    # Evalúa `generar` y ejecuta el bloque si resulta verdadero.
    if generar:
        # Devuelve `generar(rng)` como resultado de la función.
        return generar(rng)
    # Guarda en `tipo_documento` el resultado de llamar a `_TIPO_DOCUMENTO_POR_PAIS.get`.
    tipo_documento = _TIPO_DOCUMENTO_POR_PAIS.get(pais)
    # Evalúa `tipo_documento` y ejecuta el bloque si resulta verdadero.
    if tipo_documento:
        # Devuelve `_generar_documento_sintetico(rng, pais, tipo_documento)` como resultado de la función.
        return _generar_documento_sintetico(rng, pais, tipo_documento)
    # Devuelve `_generar_identificador_sintetico(` como resultado de la función.
    return _generar_identificador_sintetico(
        # Completa los argumentos de la llamada a `_generar_identificador_sintetico`.
        rng, "Identificador sintético (formato no oficial)"
    # Cierra la llamada a `_generar_identificador_sintetico`.
    # Cierra la llamada a `_generar_identificador_sintetico`.
    )


# Los códigos regionales son el catálogo central para validar y localizar países.
# Define la constante `PAISES_POR_REGION` con un diccionario con las entradas indicadas.
PAISES_POR_REGION = {'Africa': set('AO BF BI BJ BW CD CF CG CI CM CV DJ DZ EG EH ER ET GA GH GM GN GQ GW KE KM LR LS LY MA MG ML MR MU MW MZ NA NE NG RW SC SD SL SN SO SS ST SZ TD TG TN TZ UG ZA ZM ZW'.split()), 'Asia': set('AE AF AM AZ BD BH BN CN GE ID IL IN IQ IR JO JP KG KH KP KR KW KZ LA LB LK MM MN MV MY NP OM PH PK PS QA SA SG SY TH TJ TL TM TR TW UZ VN YE'.split()), 'Europe': set('AD AL AT AX BA BE BG BY CH CY CZ DE DK EE ES FI FO FR GB GG GI GR HR HU IE IM IS IT JE LI LT LU LV MC MD ME MK MT NL NO PL PT RO RS RU SE SI SJ SK SM UA VA'.split()), 'North America': set('BM BQ CA GL PM US'.split()), 'South America': set('AG AI AN AR AW BB BL BO BR BS BZ CL CO CR CU CW DM DO EC FK GD GF GP GT GY HN HT JM KN KY LC MF MQ MS MX NI PA PE PR PY SR SV SX TC TT UY VC VE VG VI'.split()), 'Oceania': set('AS AU CK FJ FM GU KI MH MP NC NF NR NU NZ PF PG PW SB TK TO TV VU WF WS'.split()), 'Fictional': {'ATL', 'TER'}}
# Define la constante `TODOS_LOS_PAISES` con el resultado de llamar a `set().union`.
TODOS_LOS_PAISES = set().union(*PAISES_POR_REGION.values())
# Este mapa evita recorrer todos los grupos cada vez que se consulta una región.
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
# Etiquetas legibles para mostrar los códigos de país en fichas e informes.
# Define la constante `NOMBRES_PAISES` con un diccionario con las entradas indicadas.
NOMBRES_PAISES = {
    # Registra `'AD'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'AD': 'Andorra', 'AE': 'Emiratos Árabes Unidos', 'AF': 'Afganistán',
    # Registra `'AG'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'AG': 'Antigua y Barbuda', 'AI': 'Anguila', 'AL': 'Albania',
    # Registra `'AM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'AM': 'Armenia', 'AN': 'Antillas Neerlandesas', 'AO': 'Angola',
    # Registra `'AR'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'AR': 'Argentina', 'AS': 'Samoa Americana', 'AT': 'Austria',
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'AU'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'AU': 'Australia', 'AW': 'Aruba', 'AX': 'Islas Åland',
    # Registra `'AZ'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'AZ': 'Azerbaiyán', 'BA': 'Bosnia y Herzegovina', 'BB': 'Barbados',
    # Registra `'BD'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'BD': 'Bangladés', 'BE': 'Bélgica', 'BF': 'Burkina Faso',
    # Registra `'BG'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'BG': 'Bulgaria', 'BH': 'Baréin', 'BI': 'Burundi', 'BJ': 'Benín',
    # Registra `'BL'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'BL': 'San Bartolomé', 'BM': 'Bermudas', 'BN': 'Brunéi',
    # Registra `'BO'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'BO': 'Bolivia', 'BQ': 'Caribe neerlandés', 'BR': 'Brasil',
    # Registra `'BS'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'BS': 'Bahamas', 'BW': 'Botsuana', 'BY': 'Bielorrusia',
    # Registra `'BZ'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'BZ': 'Belice', 'CA': 'Canadá',
    # Registra `'CD'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'CD': 'República Democrática del Congo',
    # Registra `'CF'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'CF': 'República Centroafricana', 'CG': 'Congo', 'CH': 'Suiza',
    # Registra `'CI'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'CI': 'Costa de Marfil', 'CK': 'Islas Cook', 'CL': 'Chile',
    # Registra `'CM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'CM': 'Camerún', 'CN': 'China', 'CO': 'Colombia',
    # Registra `'CR'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'CR': 'Costa Rica', 'CU': 'Cuba', 'CV': 'Cabo Verde',
    # Registra `'CW'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'CW': 'Curazao', 'CY': 'Chipre', 'CZ': 'Chequia',
    # Registra `'DE'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'DE': 'Alemania', 'DJ': 'Yibuti', 'DK': 'Dinamarca',
    # Registra `'DM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'DM': 'Dominica', 'DO': 'República Dominicana', 'DZ': 'Argelia',
    # Registra `'EC'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'EC': 'Ecuador', 'EE': 'Estonia', 'EG': 'Egipto',
    # Registra `'EH'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'EH': 'Sáhara Occidental', 'ER': 'Eritrea', 'ES': 'España',
    # Registra `'ET'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'ET': 'Etiopía', 'FI': 'Finlandia', 'FJ': 'Fiyi',
    # Registra `'FK'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'FK': 'Islas Malvinas', 'FM': 'Micronesia', 'FO': 'Islas Feroe',
    # Registra `'FR'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'FR': 'Francia', 'GA': 'Gabón', 'GB': 'Reino Unido',
    # Registra `'GD'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'GD': 'Granada', 'GE': 'Georgia', 'GF': 'Guayana Francesa',
    # Registra `'GG'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'GG': 'Guernesey', 'GH': 'Ghana', 'GI': 'Gibraltar',
    # Registra `'GL'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'GL': 'Groenlandia', 'GM': 'Gambia', 'GN': 'Guinea',
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'GP'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'GP': 'Guadalupe', 'GQ': 'Guinea Ecuatorial', 'GR': 'Grecia',
    # Registra `'GT'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'GT': 'Guatemala', 'GU': 'Guam', 'GW': 'Guinea-Bisáu',
    # Registra `'GY'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'GY': 'Guyana', 'HN': 'Honduras', 'HR': 'Croacia',
    # Registra `'HT'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'HT': 'Haití', 'HU': 'Hungría', 'ID': 'Indonesia',
    # Registra `'IE'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'IE': 'Irlanda', 'IL': 'Israel', 'IM': 'Isla de Man',
    # Registra `'IN'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'IN': 'India', 'IQ': 'Irak', 'IR': 'Irán', 'IS': 'Islandia',
    # Registra `'IT'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'IT': 'Italia', 'JE': 'Jersey', 'JM': 'Jamaica',
    # Registra `'JO'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'JO': 'Jordania', 'JP': 'Japón', 'KE': 'Kenia',
    # Registra `'KG'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'KG': 'Kirguistán', 'KH': 'Camboya', 'KI': 'Kiribati',
    # Registra `'KM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'KM': 'Comoras', 'KN': 'San Cristóbal y Nieves',
    # Registra `'KP'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'KP': 'Corea del Norte', 'KR': 'Corea del Sur', 'KW': 'Kuwait',
    # Registra `'KY'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'KY': 'Islas Caimán', 'KZ': 'Kazajistán', 'LA': 'Laos',
    # Registra `'LB'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'LB': 'Líbano', 'LC': 'Santa Lucía', 'LI': 'Liechtenstein',
    # Registra `'LK'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'LK': 'Sri Lanka', 'LR': 'Liberia', 'LS': 'Lesoto',
    # Registra `'LT'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'LT': 'Lituania', 'LU': 'Luxemburgo', 'LV': 'Letonia',
    # Registra `'LY'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'LY': 'Libia', 'MA': 'Marruecos', 'MC': 'Mónaco',
    # Registra `'MD'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MD': 'Moldavia', 'ME': 'Montenegro', 'MF': 'San Martín',
    # Registra `'MG'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MG': 'Madagascar', 'MH': 'Islas Marshall',
    # Registra `'MK'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MK': 'Macedonia del Norte', 'ML': 'Malí',
    # Registra `'MM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MM': 'Myanmar (Birmania)', 'MN': 'Mongolia',
    # Registra `'MP'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MP': 'Islas Marianas del Norte', 'MQ': 'Martinica',
    # Registra `'MR'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MR': 'Mauritania', 'MS': 'Montserrat', 'MT': 'Malta',
    # Registra `'MU'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MU': 'Mauricio', 'MV': 'Maldivas', 'MW': 'Malaui',
    # Registra `'MX'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'MX': 'México', 'MY': 'Malasia', 'MZ': 'Mozambique',
    # Registra `'NA'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'NA': 'Namibia', 'NC': 'Nueva Caledonia', 'NE': 'Níger',
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'NF'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'NF': 'Isla Norfolk', 'NG': 'Nigeria', 'NI': 'Nicaragua',
    # Registra `'NL'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'NL': 'Países Bajos', 'NO': 'Noruega', 'NP': 'Nepal',
    # Registra `'NR'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'NR': 'Nauru', 'NU': 'Niue', 'NZ': 'Nueva Zelanda',
    # Registra `'OM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'OM': 'Omán', 'PA': 'Panamá', 'PE': 'Perú',
    # Registra `'PF'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'PF': 'Polinesia Francesa', 'PG': 'Papúa Nueva Guinea',
    # Registra `'PH'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'PH': 'Filipinas', 'PK': 'Pakistán', 'PL': 'Polonia',
    # Registra `'PM'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'PM': 'San Pedro y Miquelón', 'PR': 'Puerto Rico',
    # Registra `'PS'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'PS': 'Territorios Palestinos', 'PT': 'Portugal',
    # Registra `'PW'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'PW': 'Palaos', 'PY': 'Paraguay', 'QA': 'Catar',
    # Registra `'RO'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'RO': 'Rumanía', 'RS': 'Serbia', 'RU': 'Rusia', 'RW': 'Ruanda',
    # Registra `'SA'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SA': 'Arabia Saudí', 'SB': 'Islas Salomón', 'SC': 'Seychelles',
    # Registra `'SD'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SD': 'Sudán', 'SE': 'Suecia', 'SG': 'Singapur',
    # Registra `'SI'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SI': 'Eslovenia', 'SJ': 'Svalbard y Jan Mayen',
    # Registra `'SK'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SK': 'Eslovaquia', 'SL': 'Sierra Leona', 'SM': 'San Marino',
    # Registra `'SN'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SN': 'Senegal', 'SO': 'Somalia', 'SR': 'Surinam',
    # Registra `'SS'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SS': 'Sudán del Sur', 'ST': 'Santo Tomé y Príncipe',
    # Registra `'SV'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SV': 'El Salvador', 'SX': 'Sint Maarten', 'SY': 'Siria',
    # Registra `'SZ'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'SZ': 'Esuatini', 'TC': 'Islas Turcas y Caicos', 'TD': 'Chad',
    # Registra `'TG'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'TG': 'Togo', 'TH': 'Tailandia', 'TJ': 'Tayikistán',
    # Registra `'TK'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'TK': 'Tokelau', 'TL': 'Timor-Leste', 'TM': 'Turkmenistán',
    # Registra `'TN'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'TN': 'Túnez', 'TO': 'Tonga', 'TR': 'Turquía',
    # Registra `'TT'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'TT': 'Trinidad y Tobago', 'TV': 'Tuvalu', 'TW': 'Taiwán',
    # Registra `'TZ'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'TZ': 'Tanzania', 'UA': 'Ucrania', 'UG': 'Uganda',
    # Registra `'US'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'US': 'Estados Unidos', 'UY': 'Uruguay', 'UZ': 'Uzbekistán',
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'VA'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'VA': 'Ciudad del Vaticano', 'VC': 'San Vicente y las Granadinas',
    # Registra `'VE'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'VE': 'Venezuela', 'VG': 'Islas Vírgenes Británicas',
    # Registra `'VI'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'VI': 'Islas Vírgenes de EE. UU.', 'VN': 'Vietnam',
    # Registra `'VU'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'VU': 'Vanuatu', 'WF': 'Wallis y Futuna', 'WS': 'Samoa',
    # Registra `'YE'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'YE': 'Yemen', 'ZA': 'Sudáfrica', 'ZM': 'Zambia',
    # Registra `'ZW'` junto con los apellidos asociados a ese país en `NOMBRES_PAISES`.
    'ZW': 'Zimbabue', 'ATL': 'Atlantis', 'TER': 'Terrícola',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}
# Define la constante `NOMBRES_PAISES_ESPECIALES` con un diccionario con las entradas indicadas.
NOMBRES_PAISES_ESPECIALES = {'ATL': 'Atlantis', 'TER': 'Terrícola'}
# Define la constante `BANCO_NOMBRES_POR_REGION` con un diccionario con las entradas indicadas.
BANCO_NOMBRES_POR_REGION = {'Africa': {'M': 'Omgombo Ayo Kwame Amadou Kofi Moussa Chidi Olu Tendai Thabo Sipho Bongani Mandela Sefu Jelani Zuberi Abasi Bakari Baraka Dakarai Faraji Hasani Idris Jabari Kato Lekan Mandla Nnamdi Obi Rashidi Said Tau Udo Yared Zola Abebe Ade Alemayehu Bamidele Cheikh Demba Femi Gamba Ikenna Kagiso Luthando Mosi Olumide Sadio Taye Mohamed'.split(), 'F': 'Amara Amina Zuri Fatou Nia Adanna Aaliyah Abena Adaeze Aisha Akosua Alaba Anuli Ayana Bolanle Binta Chiamaka Dayo Ebele Efua Eshe Folami Hadiya Imani Jamila Khadija Lulu Makena Malaika Mirembe Nala Ngozi Nkechi Ona Safiya Sade Thandiwe Yewande Zalika Zawadi Abeni Deka Esinam Ifunanya Kesia Lerato Mbali Nandi Sibongile'.split(), 'N': 'Ayo Imani Lesedi Sasha Kaya Kehinde Leke Mosa Neo Tendai Tumi Zola'.split()}, 'Asia': {'M': 'Murasakibara Haruto Yuto Sota Ren Yuki Daiki Akira Hiroshi Takeshi Kenji Riku Kaito Minato Jin Haru Takumi Arjun Aarav Vihaan Ishaan Rohan Dev Kabir Aditya Rahul Sanjay Ananda Budi Dimas Eko Fajar Hendra Indra Joko Surya Wei Ming Jun Tao Chen Liang Jian Seojun Jiho Hyun Minho Taeyang Sang Francisco Paco Ace Donald Mickey Sergio José'.split(), 'F': 'Damai Mei Aiko Yuna Sakura Ananya Hana Sora Aoi Emi Keiko Yui Rin Mio Ayaka Nari Hyejin Minji Soyeon Jiwoo Seoyeon Priya Diya Anika Kavya Isha Aditi Saanvi Meera Lakshmi Nisha Ayu Citra Dewi Intan Kartika Lestari Putri Ratna Sari Thao Linh Mai Ngoc Ying Xia Lan Hui Ning Amaya Mina'.split(), 'N': 'Kai Ren Akira Noa Haruka Hikaru Jun Makoto Min Sora Yuki Yu'.split()}, 'Europe': {'M': 'Antonio Izan Daniel Peter Ethan Santiago Luca Matteo Giovanni Alessandro Enzo Nikolai Milan Lukas Felix Leon Oscar Hugo Gabriel Adrian Mateo Pablo Javier Diego Andres Rafael Tiago Joao Dimitri Andrei Stefan Marek Tomas Jan Kacper Bjorn Soren Magnus Oliver Arthur Louis Theo Hendrik Emil Rasmus Ivo Mihai Viktor Boris Aleksandar Kristian Marcos Marco Cristian'.split(), 'F': 'Sofia Mia Elena Lucia Freya Ines Giulia Francesca Alessia Chiara Isabella Valentina Martina Camila Carmen Irene Clara Alba Marina Laia Ainhoa Catalina Beatriz Leonor Matilde Anais Amelie Celine Margot Louise Chloe Astrid Greta Ingrid Linnea Katarina Zuzana Klara Anja Milena Nadia Tatiana Eliska Dagmar Ewa Maja Zofia Daphne Iris Theodora'.split(), 'N': 'Alex Noa Dani Andrea Ari Cleo Dominique Eden Luca Mika Sasha Teo'.split()}, 'North America': {'M': 'Anthony Noah James Liam Mason Logan Benjamin Elijah Lucas Maverick Jackson Aiden Carter Wyatt Grayson Owen Levi Caleb Isaac Ezra Miles Dylan Hunter Cooper Easton Asher Jaxon Connor Parker Austin Chase Derek Malik Xavier Andre Joaquin Emilio Rafael Tomas Diego Luis Mateo Thiago Ramon Carlos José Cruz Orion Phoenix River'.split(), 'F': 'Olivia Emma Maya Ava Harper Evelyn Abigail Emily Ella Scarlett Grace Chloe Zoey Riley Nora Lily Hannah Layla Ellie Paisley Violet Aurora Savannah Brooklyn Kennedy Skylar Madison Addison Aubrey Claire Naomi Gabriella Aaliyah Jade Amara Mackenzie Sierra Brianna Kiara Mckenna Dakota Sage Peyton Morgan Taylor Avery Quinn Reese Rowan Wren'.split(), 'N': 'Alex Jordan Taylor Noa Avery Cameron Casey Drew Jamie Morgan Parker Quinn'.split()}, 'South America': {'M': 'Santiago Mateo Thiago Joao Pedro Gabriel Davi Heitor Bernardo Lorenzo Enzo Miguel Arthur Theo Benicio Gael Ravi Nicolas Benjamin Samuel Lucas Martin Tomas Felipe Joaquin Agustin Facundo Lautaro Franco Bruno Emiliano Maximo Benjamim Caio Murilo Ruan Leandro Ronaldo Eder Cauã Yago Iker Cristobal Esteban Renato Jorge Manuel Luciano Dante Alonso'.split(), 'F': 'Valentina Camila Isabella Antonella Manuela Isabel Helena Alice Laura Luiza Heloisa Cecilia Luna Aurora Maite Martina Emilia Julieta Renata Bianca Agustina Florencia Catalina Josefina Abril Alma Pilar Milagros Aitana Mariana Daniela Gabriela Fernanda Bruna Leticia Yasmin Larissa Beatriz Vitória Eloá Isadora Manuella Rafaela Talita Noemi Paloma Clarice Catarina Iara Luz'.split(), 'N': 'Alex Dani Noa Ariel Cris Dara Gael Guadalupe Jaci Jules Ren Sol'.split()}, 'Oceania': {'M': 'Kai Manaia Tane Ariki Ari Wiremu Tama Rangi Tawhiri Nikau Koa Ihaia Matiu Rawiri Tui Hemi Tamauri Anaru Hoani Pita Niko Jone Sione Tevita Leka Semisi Manu Iosefa Fetu Malakai Afa Peni Viliami Solomon Lachlan Hamish Angus Callum Rhys Flynn Bodhi Jai Arlo Coen Dane Kieran Marlow Taj Zac'.split(), 'F': 'Moana Anahera Aroha Mere Maia Marama Hine Kiri Ataahua Ria Awhina Hinemoa Kaia Mele Litia Salote Malia Luisa Sina Fia Talia Leilani Alani Kalani Mahana Aulani Mauri Siale Teuila Mereana Kiriana Aniva Isla Matilda Charlotte Harriet Poppy Evie Ruby Mila Willow Indi Tahlia Imogen Freya Zara Elodie Sienna Pippa Clementine'.split(), 'N': 'Ari Kai Noa Riley Aroha Haru Kauri Koa Manu Mika Tui Wai'.split()}, 'Fictional': {'M': ('Izan', 'Ethan', 'Daniel', 'Murasakibara', 'Omgombo'), 'F': ('Amara', 'Mia', 'Sofia', 'Aiko', 'Zuri', 'Noa', 'Damai'), 'N': ('Alex', 'Ari', 'Kai', 'Noa')}}
# Define la constante `NOMBRES_ADICIONALES_POR_REGION` con un diccionario con las entradas indicadas.
NOMBRES_ADICIONALES_POR_REGION = {'Africa': {'M': 'Abdou Abiola Abiodun Abioye Adewale Afolabi Agyei Akintunde Amare Ashenafi Ayodele Babatunde Bhekizizwe Chike Chisom Dayo Ekon Enoch Fikru Ganiu Gebre Hakeem Kelechi Khamisi Lamine Madu Nkosana Oladipo Olufemi Onyeka Sekou Tafari Ubong Useni Yaw', 'F': 'Abosede Aderonke Afolake Akachi Alaba Alemitu Almaz Anaya Ashanti Bimpe Chidinma Chinwe Dalia Dalmar Eniola Faduma Foluke Gbemisola Halima Ifeoma Kadija Kaltuma Kanyinsola Kikelomo Masego Mojisola Nkiruka Oluchi Omolara Simisola Temitope Uchenna Wanjiku Yaa', 'N': 'Desta Fisayo Kalu Kwezi Nuru Rehema Sanyu Tinashe Zikomo'.split()}, 'Asia': {'M': 'Abdul Akio Akiro Anwar Bao Bảo Byung Chan Chang Daisuke Eiji Faisal Farhan Goku Hakim Hitoshi Isamu Jae Joon Kazuki Kenta Le Minh Nam Naveen Nikhil Pranav Qiang Ramesh Rizwan Ryota San Satoshi Shota Tariq Tenzin Usman Vinh Xiaobo Yao Yash Zain', 'F': 'Aaradhya Akari Amrita Anushka Asma Bảo Bich Chiyo Dawa Eri Farah Fatima Hikari Hoa Indira Jaya Jyoti Kanya Khushi Kyoko Laila Malini Mariam Nandini Noor Parvati Qian Rina Roshni Samira Shreya Sonam Tenzin Usha Vanna Xiu Yasmin Zahra', 'N': 'Ashwin Baek Dae Huan Kiran Lian Nima Pema Qori Sen Umang'.split()}, 'Europe': {'M': 'Alvaro Ander Borja Bruno Carles Caspar Cesc Dario Elio Esteban Ferran Francisco Gorka Guillem Iago Ismael Jacobo Jesús Jon Marc Marcos Mikel Nacho Pau Paco Quim Raul Sergio Unai Xabier Yago Agustin Alistair Alphonse Anselm Bastian Cillian', 'F': 'Adela Aina Alicia Amalia Ana Angela Arantxa Ariadna Blanca Bruna Carlota Covadonga Daniela Elia Elisa Estrella Eva Fiona Gabriela Ines Jimena Joana Leire Lola Mar Marionna Maria Marisol Nuria Olalla Raquel Rocio Salome Teresa Ursula Vega Ximena Yaiza Adriana Almudena Candela', 'N': 'Aimar Aitzol Andrea Eneko Izar Jules Kim Noa Pau Tristan'.split()}, 'North America': {'M': 'Ace Adam Adrian Alan Albert Amos Andy Antonio Archie Arlo August Beau Beckett Bowie Brooks Camden Clark Cody Colt Damian Dean Donald Dustin Edgar Edward Elliot Felix Finn Forrest Frank Frankie George Graham Henry Mickey Nico Oscar Otto Percy Reid Remy Salvador Simon Spencer Victor Wesley', 'F': 'Adeline Alice Amara Amelia Angelica Annabelle Annie Beatrice Bella Bonnie Callie Caroline Cecilia Daisy Delilah Eden Eleanor Eliza Esther Francesca Georgia Hazel Iris Josephine Juliet Katherine Leah Maeve Margot Maria Marionna Matilda Molly Nina Opal Rose Ruby Sadie Stella Thea Vera Winnie', 'N': 'Angel Billie Blair Charlie Darcy Emerson Hollis Indigo Kit Lennon Marlowe'.split()}, 'South America': {'M': 'Alejandro Alexis Alfonso Alvaro Anibal Antonio Armando Bastian Batman Bautista Ciro Claudio Dario Eduardo Ezequiel Fabio Fabricio Francisco Gael Gonzalo Ignacio Ivan Jacinto Javier Jeremias Jesús Leonel Lorenzo Luciano Marcelo Mariano Mario Nicolas Paco Patricio Piero Ramiro Sergio Vicente', 'F': 'Agustina Amparo Ana Antonella Ariadna Aurora Belen Brisa Carolina Constanza Delfina Dolores Emilia Esmeralda Estefania Guadalupe Ines Josefina Juana Juliana Malena Maria Marionna Milena Mora Olivia Paloma Pilar Rocio Rosario Salome Trinidad Violeta Xiomara Zaira Zoe', 'N': 'Amaru Azul Beltran Cruz Inti Jani Lujan Mar Sol Thiago'.split()}, 'Oceania': {'M': 'Aidan Albie Archie Ariki Blake Cooper Darcy Eli Finn George Hamish Harrison Hunter Jack Lachie Lewis Liam Mason Mitchell Ned Oliver Oscar Patrick Quinn Reuben Sam Samuel Sonny Spencer Stanley Thomas Toby Tom Vincent Xavier', 'F': 'Aisha Alice Annabelle Arabella Bonnie Chelsea Ella Elsie Frankie Georgia Grace Harlow Hazel Isla Jemima Jessica Kate Layla Lily Lucy Mackenzie Maisie Matilda Millie Olive Paige Phoebe Piper Quinn Rose Ruby Sadie Sophie Summer Violet Zoe', 'N': 'Ash Billie Charlie Darcy Frankie Jules Kelly Lake Mackenzie Robin'.split()}, 'Fictional': {'M': 'Ace Donald Mickey Paco Francisco José Sergio'.split(), 'F': 'Damai Maria Marionna Pilar'.split(), 'N': 'Alex Ari Kai Noa'.split()}}
# Define la constante `NOMBRES_EXTRA_POR_REGION` con un diccionario con las entradas indicadas.
NOMBRES_EXTRA_POR_REGION = {'Africa': {'M': 'Abanoub Abayomi Abdi Abiola Abubakar Adisa Akin Akinyi Amadou Amari Amadouba Anas Anwar Babacar Boubacar Cheikh Daouda Diarra El Hadji Fodé Habib Ibrahima Ismail Koffi Mamadou Modibo Oumar Samba Sékou Souleymane Youssouf Abdullahi Biko Chibuzo Dlamini Fikile Gamba Juma Khamisi Lethabo Makhaya Mlungisi Nkosinathi Obinna Olumide Paki Themba Thulani Uche Wekesa', 'F': 'Aïssatou Awa Binta Coumba Diarra Fatoumata Fanta Hawa Khady Kumba Mariama Mame Mounia Ndeye Rokhaya Salimata Sira Sokhna Tenin Yacine Yasmin Zainab Abimbola Abla Adia Afiya Aisha Amondi Asha Bontle Chiamaka Eshe Fikile Gugu Ijeoma Kendi Lindiwe Mpho Nia Nomsa Onika Palesa Rehema', 'N': 'Amari Bayo Kande Sadio Sira Yacine Amani Banele Khotso Lindi'.split()}, 'Asia': {'M': 'Akihiko Akira Arata Asahi Daichi Eren Hiro Hoshi Issei Kiyoshi Kouki Kuro Lee Masaru Naoki Noboru Osamu Ryo Shiro Takashi Taro Tomoya Yoshi Yoshiro Yuma Kintaro Rentarou Akash Amrit Aravind Bharat Chandra Deven Gaurav Harish Jatin Kalyan Manish Om Prakash Suresh Vikas Enrique Coque Josemari Nishio Michael Toñete Isaias Isaac Adolf Izuku Shoto Ywatch Nathan Goku Teseo Mario Rayman Raimond Raimundo Rick Morty Homer Sócrates Leónidas Sukuna Naruto Ali Steve Miguel Morato Benito', 'F': 'Aimi Akane Amaya Asami Chika Etsuko Fumiko Harumi Hitomi Izumi Kaede Koharu Kumi Madoka Nanami Natsuki Nozomi Rei Riko Sayuri Shizuka Sumire Yoko Yukiko Damai Mai Mei Anjali Bhavna Charu Deepa Gauri Indu Kalpana Lalita Neha Pooja Rani Sita Tanvi Uma Mina Laura Ochako Alba Summer Mia Rosa Amparo Nona', 'N': 'Aki Chihiro Honekushi Itsuki Kaoru Kazumi Nao Puppet Aoi Fumi Nori Kyubutsu Sura Tenko Zewhui Pikachu Capi Toad Po Angra Spenta Bobi'.split()}, 'Europe': {'M': 'Alcides Alistair Ambrose Ansel Arthur Bael Belial Basil Benedict Casimir Cedric Jesús Zeus Leviatán Clement Conrad Dorian Edmund Elias Fabian Florian Hugo Ignatius Leopold Lucian Matthias Maximilian Octavian Percival Quentin Raphael Sebastian Tristan Ulysses Valentin Xavier Alaric Ambrosius Arvid Balthazar Cassian Cosmo Evander Hadrian Isidore Lysander Peregrine Stellan Thaddeus Valerian Wolfgang', 'F': 'Adelaide Agnes Antonia Beatrix Celeste Cordelia Delphine Elodie Estelle Evangeline Florence Genevieve Helena Isadora Josephine Lavinia Marguerite Octavia Ophelia Penelope Philippa Seraphina Sylvia Theodora Vivienne Adelina Agatha Anastasia Annika Aurelia Cecily Eleanora Eulalia Gwendolyn Henrietta Isolde Leonora Lucinda Magnolia Mirabel Ottilie Rosalind', 'N': 'Aubrey Camille Dominique Ellis Hollis Jules Noa Remy Robin Arden Bellamy'.split()}, 'North America': {'M': 'Alcides Amos Arthur Atticus Axel Beckett Bennett Brooks Calvin Caspian Cyrus Declan Everett Felix Finn Gideon Jasper Jonah Julian Milo Nathaniel Nolan Percy Quentin Ronan Silas Theodore Wesley Wyatt Zachary Freddy Eduardo Alistair Anderson August Banks Bowen Colson Desmond Everett Franklin Garrett Holden Israel Jett Keaton Lawson Maddox Preston Sterling Thayer', 'F': 'Adeline Annika Aurora Brielle Callista Celeste Delaney Elowen Ember Esme Fiona Freya Gemma Hazel Isla Juniper Liana Maeve Nadia Ophelia Phoebe Quinn Rowan Sloane Tessa Willa Alana Aspen Cassidy Colette Daphne Elodie Felicity Heidi Jocelyn Laurel Mallory Noelle Priscilla Ramona Sabrina Teagan', 'N': 'Auden Bellamy Briar Chus Hollis Indigo Kit Lane Lyric Onyx Scout Shiloh Sidney'.split()}, 'South America': {'M': 'Alcides Baltazar Camilo Dante Elias Facundo Gaspar Isandro Leandro Lorenzo Matias Octavio Ramiro Salvador Teodoro Valentín Xavier Zacarías Ademar Alvaro Amadeo Anselmo Apolo Ciro Damián Elian Estanislao Fabricio Hernan Lisandro Nahuel Rafael Santino Tadeo', 'F': 'Alondra Amalia Anahi Ayelen Bruna Candelaria Delfina Eliana Fiorella Isidora Josefina Luciana Malena Micaela Rocio Selena Tamara Uxia Valeria Ysabel Ailén Anabella Antonina Carmela Delfina Elvira Guillermina Irupé Jimena Luján Maribel Nuria Perla Romina Soledad', 'N': 'Ariel Cielo Irupe Luan Maru Paz Belén Cris Eluney Jasy'.split()}, 'Oceania': {'M': 'Arihi Atarangi Hemi Kahu Kauri Māui Nikau Pounamu Rāwiri Rongo Tāne Tūmatauenga Whakaari Awanui Eruera Haami Kahurangi Makarini Paora Pita Ropata Tame Tāmati', 'F': 'Aroha Atarangi Hinewai Kahurangi Marama Matariki Pounamu Raukura Rongomai Tiare Waiora Anahera Hinerangi Kiriwai Maata Ngaio Parehuia Rereata Te Aroha', 'N': 'Ahi Hoku Kiri Mahi Nalu Awhi Huriwai'.split()}, 'Fictional': {'M': 'Bael Belial Eduardo Freddy Jesús Kintaro Leviatán Zeus Chus Rentarou Honekushi Alcides Elmo', 'F': 'Mai Mei Shizuka Damai'.split(), 'N': 'Alex Chus Puppet'.split()}}
# Define la constante `NOMBRES_ESPECIALES_POR_GENERO` con un diccionario con las entradas indicadas.
NOMBRES_ESPECIALES_POR_GENERO = {'M': 'Alcides Zeus Jesús Bael Belial Leviatán Kintaro Rentarou Freddy Eduardo Gabriel Sergio', 'F': 'Damai Shizuka Mai Mei Marionna Maria Pilar', 'N': 'Chus Alex Puppet Honekushi'}
# Recorre `NOMBRES_ADICIONALES_POR_REGION.items()` y asigna cada elemento a `region, nombres_por_genero`.
for region, nombres_por_genero in NOMBRES_ADICIONALES_POR_REGION.items():
    # Recorre `nombres_por_genero.items()` y asigna cada elemento a `genero_nombre, nombres_adicionales`.
    for genero_nombre, nombres_adicionales in nombres_por_genero.items():
        # Guarda en `BANCO_NOMBRES_POR_REGION[region][genero_nombre]` el resultado de la operación `tuple(BANCO_NOMBRES_POR_REGION[region][genero_nombre]) + tuple(nombres_adicionales.split() if isinstance(nombres_adicionales, str) else nombres_adicionales)`.
        BANCO_NOMBRES_POR_REGION[region][genero_nombre] = tuple(BANCO_NOMBRES_POR_REGION[region][genero_nombre]) + tuple(nombres_adicionales.split() if isinstance(nombres_adicionales, str) else nombres_adicionales)
# Recorre `NOMBRES_EXTRA_POR_REGION.items()` y asigna cada elemento a `region, nombres_por_genero`.
for region, nombres_por_genero in NOMBRES_EXTRA_POR_REGION.items():
    # Recorre `nombres_por_genero.items()` y asigna cada elemento a `genero_nombre, nombres_adicionales`.
    for genero_nombre, nombres_adicionales in nombres_por_genero.items():
        # Guarda en `BANCO_NOMBRES_POR_REGION[region][genero_nombre]` el resultado de la operación `tuple(BANCO_NOMBRES_POR_REGION[region][genero_nombre]) + tuple(nombres_adicionales.split() if isinstance(nombres_adicionales, str) else nombres_adicionales)`.
        BANCO_NOMBRES_POR_REGION[region][genero_nombre] = tuple(BANCO_NOMBRES_POR_REGION[region][genero_nombre]) + tuple(nombres_adicionales.split() if isinstance(nombres_adicionales, str) else nombres_adicionales)
# Recorre `NOMBRES_ESPECIALES_POR_GENERO.items()` y asigna cada elemento a `genero_nombre, nombres_especiales`.
for genero_nombre, nombres_especiales in NOMBRES_ESPECIALES_POR_GENERO.items():
    # Guarda en `BANCO_NOMBRES_POR_REGION['Fictional'][genero_nombre]` el resultado de la operación `tuple(BANCO_NOMBRES_POR_REGION['Fictional'][genero_nombre]) + tuple(nombres_especiales.split())`.
    BANCO_NOMBRES_POR_REGION['Fictional'][genero_nombre] = tuple(BANCO_NOMBRES_POR_REGION['Fictional'][genero_nombre]) + tuple(nombres_especiales.split())

# Aplica `@lru_cache` a la definición que aparece a continuación.
@lru_cache(maxsize=1024)
# Declara la función `clave_normalizada_nombre` y comienza su definición.
def clave_normalizada_nombre(nombre):
    """Normaliza un nombre para detectar duplicados ignorando acentos y mayúsculas."""
    # Guarda en `nombre_sin_acentos` el resultado de llamar a `''.join`.
    nombre_sin_acentos = ''.join((caracter for caracter in unicodedata.normalize('NFKD', nombre) if not unicodedata.combining(caracter)))
    # Devuelve `nombre_sin_acentos.casefold()` como resultado de la función.
    return nombre_sin_acentos.casefold()
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"


# Define la constante `APODOS_PERSONALIZADOS` con un diccionario con las entradas indicadas.
APODOS_PERSONALIZADOS = {
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('izan',), 'drago'): ('el creador',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('santiago',), 'morato'): ('Weby Wabo',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('carlos',), 'mejias'): ('Skater',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('sergio',), 'morato'): ('Sigi',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('juan', 'manuel'), 'delhoyo'): ('Juanma',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('pedro',), 'sanchez'): ('dimisión',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('antonio',), 'morato'): ('Morato', 'Toñete'),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('goizargi',), 'marcos'): ('Goy',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('juan',), 'cuesta'): ('Presidente',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('antonio',), 'recio'): ('Soy un mayorista',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('cid',), 'matamoros'): ('El CID',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('quijote',), 'de la mancha'): ('Molino',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('victoria'), 'suarez'):('La Puta'),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('sinosuke',), 'nohara'): ('Trompa...',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('donald',), 'trump'): ('golfo de america',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('jesus',), 'vazquez'): ('Chus',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('timmy',), 'burch'): ('TIMMY!',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('honekushi',), 'bonestone'): ('Fushoku',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('edmund',), 'mcmillen'): ('MEWGENICS!',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('steven',), 'steven'): ('STEVENEVETS',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('emilio',), 'delgado'): ('CONSERJE',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('jorge',), 'calatrava'): ('Koke',),
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('loreto',), 'gomez'): ('yaya Lore',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('nadia',), 'krysiuk'): ('NDK',),
    # Añade este elemento a la estructura de datos `APODOS_PERSONALIZADOS`.
    (('enma',), 'daio'): ('postrensen',),
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}


# Declara la función `obtener_apodo` y comienza su definición.
def obtener_apodo(nombre, apellido_paterno, apellidos):
    """Busca un apodo por nombre(s) de pila y primer apellido, ignorando acentos."""
    # Guarda en `nombre_normalizado` el resultado de llamar a `tuple`.
    nombre_normalizado = tuple(
        # Ejecuta `clave_normalizada_nombre` con los valores indicados y obtiene su resultado.
        clave_normalizada_nombre(token) for token in nombre.split()
    # Cierra la llamada a `tuple`.
    # Cierra la llamada a `tuple`.
    )
    # Guarda en `apellidos_normalizados` el resultado de llamar a `tuple`.
    apellidos_normalizados = tuple(
        # Ejecuta `clave_normalizada_nombre` con los valores indicados y obtiene su resultado.
        clave_normalizada_nombre(token) for token in apellidos.split()
    # Cierra la llamada a `tuple`.
    # Cierra la llamada a `tuple`.
    )
    # Inicia una condición que continúa en las líneas siguientes.
    # Inicia una condición que continúa en las líneas siguientes.
    if (
        # Comprueba este criterio de la condición de control: `apellidos_normalizados`.
        apellidos_normalizados
        # Completa la condición de control con `and len(nombre_normalizado) > len(apellidos_normalizados)`.
        # Añade este criterio a la condición de control: `and len(nombre_normalizado) > len(apellidos_normalizados)`.
        and len(nombre_normalizado) > len(apellidos_normalizados)
        # Completa la condición de control con `and nombre_normalizado[-len(apellidos_normalizados):] == apellidos_normalizados`.
        # Añade este criterio a la condición de control: `and nombre_normalizado[-len(apellidos_normalizados):] == apellidos_normalizados`.
        and nombre_normalizado[-len(apellidos_normalizados):] == apellidos_normalizados
    # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
    ):
        # Guarda en `nombre_normalizado` el resultado de `nombre_normalizado[:-len(apellidos_normalizados)]`.
        nombre_normalizado = nombre_normalizado[:-len(apellidos_normalizados)]
    # Guarda en `apellido_normalizado` el resultado de llamar a `clave_normalizada_nombre`.
    apellido_normalizado = clave_normalizada_nombre(apellido_paterno)
    # Guarda en `coincidencias` una colección construida a partir de los elementos que cumplen su condición.
    coincidencias = [
        # Ejecuta `len` con los valores indicados y obtiene su resultado.
        (len(nombres), apodos)
        # Recorre `APODOS_PERSONALIZADOS.items()` y asigna cada elemento a `(nombres, apellido), apodos`.
        for (nombres, apellido), apodos in APODOS_PERSONALIZADOS.items()
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `apellido == apellido_normalizado` y ejecuta el bloque si resulta verdadero.
        if apellido == apellido_normalizado
        # Ejecuta `len` con los valores indicados y obtiene su resultado.
        and nombre_normalizado[:len(nombres)] == nombres
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    ]
    # Evalúa `not coincidencias` y ejecuta el bloque si resulta verdadero.
    if not coincidencias:
        # Devuelve `None` como resultado de la función.
        return None
    # Guarda en `longitud_maxima` el resultado de llamar a `max`.
    longitud_maxima = max(longitud for longitud, _ in coincidencias)
    # Guarda en `apodos` el resultado de llamar a `next`.
    apodos = next(
        # Completa los argumentos de la llamada a `next`.
        apodos for longitud, apodos in coincidencias
        # Evalúa `longitud == longitud_maxima` y ejecuta el bloque si resulta verdadero.
        if longitud == longitud_maxima
    # Cierra la llamada a `next`.
    # Cierra la llamada a `next`.
    )
    # Devuelve `random.choice(apodos)` como resultado de la función.
    return random.choice(apodos)


# Declara la función `quitar_nombres_duplicados` y comienza su definición.
def quitar_nombres_duplicados(nombres):
    """Conserva el primer nombre y elimina repeticiones por grafía normalizada."""
    # Guarda en `unicos` una lista vacía.
    unicos = []
    # Guarda en `vistos` el resultado de llamar a `set`.
    vistos = set()
    # Recorre `nombres` y asigna cada elemento a `nombre`.
    for nombre in nombres:
        # Guarda en `clave` el resultado de llamar a `clave_normalizada_nombre`.
        clave = clave_normalizada_nombre(nombre)
        # Evalúa `clave and clave not in vistos` y ejecuta el bloque si resulta verdadero.
        if clave and clave not in vistos:
            # Llama a `vistos.add` para incorporar un elemento a un conjunto.
            vistos.add(clave)
            # Llama a `unicos.append` para añadir un elemento a una lista.
            unicos.append(nombre)
    # Devuelve `tuple(unicos)` como resultado de la función.
    return tuple(unicos)
# Recorre `BANCO_NOMBRES_POR_REGION.values()` y asigna cada elemento a `banco_region`.
for banco_region in BANCO_NOMBRES_POR_REGION.values():
    # Recorre `banco_region.items()` y asigna cada elemento a `genero_nombre, nombres`.
    for genero_nombre, nombres in banco_region.items():
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `banco_region[genero_nombre]` el resultado de llamar a `quitar_nombres_duplicados`.
        banco_region[genero_nombre] = quitar_nombres_duplicados(nombres)
    # Guarda en `claves_por_genero` una colección construida a partir de los elementos que cumplen su condición.
    claves_por_genero = {genero_nombre: {clave_normalizada_nombre(nombre) for nombre in nombres} for genero_nombre, nombres in banco_region.items()}
    # Guarda en `claves_compartidas` el resultado de la operación `claves_por_genero['M'] & claves_por_genero['F'] | claves_por_genero['M'] & claves_por_genero['N'] | claves_por_genero['F'] & claves_por_genero['N']`.
    claves_compartidas = claves_por_genero['M'] & claves_por_genero['F'] | claves_por_genero['M'] & claves_por_genero['N'] | claves_por_genero['F'] & claves_por_genero['N']
    # Guarda en `nombres_neutros` el resultado de llamar a `list`.
    nombres_neutros = list(banco_region['N'])
    # Guarda en `claves_neutras` el resultado de llamar a `set`.
    claves_neutras = set(claves_por_genero['N'])
    # Recorre `('M', 'F')` y asigna cada elemento a `genero_nombre`.
    for genero_nombre in ('M', 'F'):
        # Guarda en `nombres_exclusivos` una lista vacía.
        nombres_exclusivos = []
        # Recorre `banco_region[genero_nombre]` y asigna cada elemento a `nombre`.
        for nombre in banco_region[genero_nombre]:
            # Guarda en `clave` el resultado de llamar a `clave_normalizada_nombre`.
            clave = clave_normalizada_nombre(nombre)
            # Evalúa `clave in claves_compartidas` y ejecuta el bloque si resulta verdadero.
            if clave in claves_compartidas:
                # Evalúa `clave not in claves_neutras` y ejecuta el bloque si resulta verdadero.
                if clave not in claves_neutras:
                    # Llama a `nombres_neutros.append` para añadir un elemento a una lista.
                    nombres_neutros.append(nombre)
                    # Llama a `claves_neutras.add` para incorporar un elemento a un conjunto.
                    claves_neutras.add(clave)
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Llama a `nombres_exclusivos.append` para añadir un elemento a una lista.
                nombres_exclusivos.append(nombre)
        # Guarda en `banco_region[genero_nombre]` el resultado de llamar a `tuple`.
        banco_region[genero_nombre] = tuple(nombres_exclusivos)
    # Guarda en `banco_region['N']` el resultado de llamar a `quitar_nombres_duplicados`.
    banco_region['N'] = quitar_nombres_duplicados(nombres_neutros)
# Guarda en `nombres_vistos_globalmente` el resultado de llamar a `set`.
nombres_vistos_globalmente = set()
# Recorre `BANCO_NOMBRES_POR_REGION.values()` y asigna cada elemento a `banco_region`.
for banco_region in BANCO_NOMBRES_POR_REGION.values():
    # Recorre `('M', 'F', 'N')` y asigna cada elemento a `genero_nombre`.
    for genero_nombre in ('M', 'F', 'N'):
        # Guarda en `nombres_unicos` una lista vacía.
        nombres_unicos = []
        # Recorre `banco_region[genero_nombre]` y asigna cada elemento a `nombre`.
        for nombre in banco_region[genero_nombre]:
            # Guarda en `clave` el resultado de llamar a `clave_normalizada_nombre`.
            clave = clave_normalizada_nombre(nombre)
            # Evalúa `clave not in nombres_vistos_globalmente` y ejecuta el bloque si resulta verdadero.
            if clave not in nombres_vistos_globalmente:
                # Llama a `nombres_vistos_globalmente.add` para incorporar un elemento a un conjunto.
                nombres_vistos_globalmente.add(clave)
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Llama a `nombres_unicos.append` para añadir un elemento a una lista.
                nombres_unicos.append(nombre)
        # Guarda en `banco_region[genero_nombre]` el resultado de llamar a `tuple`.
        banco_region[genero_nombre] = tuple(nombres_unicos)
# Define la constante `PROVINCIAS_ESPANA` con un diccionario con las entradas indicadas.
PROVINCIAS_ESPANA = {'A Coruña': ['A Coruña', 'Santiago de Compostela'], 'Albacete': ['Albacete'], 'Alicante': ['Alicante', 'Elche'], 'Almería': ['Almería'], 'Araba/Álava': ['Vitoria-Gasteiz'], 'Asturias': ['Oviedo', 'Gijón'], 'Ávila': ['Ávila'], 'Badajoz': ['Badajoz', 'Mérida'], 'Barcelona': ['Barcelona', 'Montcada i Reixac'], 'Burgos': ['Burgos'], 'Cáceres': ['Cáceres'], 'Cádiz': ['Cádiz', 'San Roque'], 'Cantabria': ['Santander'], 'Castellón': ['Castellón de la Plana'], 'Ciudad Real': ['Ciudad Real'], 'Córdoba': ['Córdoba'], 'Cuenca': ['Cuenca'], 'Girona': ['Girona', 'La Junquera'], 'Granada': ['Granada'], 'Guadalajara': ['Guadalajara'], 'Gipuzkoa': ['San Sebastián'], 'Huelva': ['Huelva'], 'Huesca': ['Huesca'], 'Illes Balears': ['Palma'], 'Jaén': ['Jaén'], 'León': ['León', 'Ponferrada'], 'Lleida': ['Lleida'], 'Lugo': ['Lugo'], 'Madrid': ['Madrid', 'Alcalá de Henares'], 'Málaga': ['Málaga', 'Marbella'], 'Murcia': ['Murcia', 'Cartagena'], 'Navarra': ['Pamplona'], 'Ourense': ['Ourense'], 'Palencia': ['Palencia'], 'Las Palmas': ['Las Palmas de Gran Canaria'], 'Pontevedra': ['Pontevedra', 'Vigo'], 'La Rioja': ['Logroño'], 'Salamanca': ['Salamanca'], 'Santa Cruz de Tenerife': ['Santa Cruz de Tenerife'], 'Segovia': ['Segovia'], 'Sevilla': ['Sevilla'], 'Soria': ['Soria'], 'Tarragona': ['Tarragona'], 'Teruel': ['Teruel'], 'Toledo': ['Toledo'], 'Valencia': ['Valencia'], 'Valladolid': ['Valladolid'], 'Bizkaia': ['Bilbao'], 'Zamora': ['Zamora'], 'Zaragoza': ['Zaragoza'], 'Ceuta': ['Ceuta'], 'Melilla': ['Melilla']}
# Define la constante `ESTADOS_UNIDOS` con una lista con los elementos indicados.
ESTADOS_UNIDOS = ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Carolina del Norte', 'Carolina del Sur', 'Colorado', 'Connecticut', 'Dakota del Norte', 'Dakota del Sur', 'Delaware', 'Florida', 'Georgia', 'Hawái', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Luisiana', 'Maine', 'Maryland', 'Massachusetts', 'Míchigan', 'Minnesota', 'Misisipi', 'Misuri', 'Montana', 'Nebraska', 'Nevada', 'Nueva Jersey', 'Nueva York', 'Nuevo Hampshire', 'Nuevo México', 'Ohio', 'Oklahoma', 'Oregón', 'Pensilvania', 'Rhode Island', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Virginia Occidental', 'Washington', 'Wisconsin', 'Wyoming']
# Define la constante `LOCALIDADES_POR_PAIS` con un diccionario con las entradas indicadas.
LOCALIDADES_POR_PAIS = {'ATL': ['Atlantis'], 'AD': ['Andorra la Vella', 'Escaldes-Engordany'], 'AR': ['Buenos Aires', 'Córdoba', 'Rosario'], 'AU': ['Canberra', 'Sídney', 'Melbourne'], 'AT': ['Viena', 'Graz', 'Salzburgo'], 'BE': ['Bruselas', 'Amberes', 'Gante'], 'BO': ['Sucre', 'La Paz', 'Santa Cruz de la Sierra'], 'BR': ['Brasilia', 'São Paulo', 'Río de Janeiro'], 'CA': ['Ottawa', 'Toronto', 'Vancouver'], 'CL': ['Santiago', 'Valparaíso', 'Concepción'], 'CN': ['Pekín', 'Shanghái', 'Cantón'], 'CO': ['Bogotá', 'Medellín', 'Cali'], 'CU': ['La Habana', 'Santiago de Cuba'], 'CZ': ['Praga', 'Brno', 'Ostrava'], 'DE': ['Berlín', 'Hamburgo', 'Múnich'], 'DK': ['Copenhague', 'Aarhus'], 'EG': ['El Cairo', 'Alejandría'], 'ES': [ciudad for ciudades in PROVINCIAS_ESPANA.values() for ciudad in ciudades], 'FI': ['Helsinki', 'Tampere', 'Turku'], 'FR': ['París', 'Lyon', 'Marsella'], 'GB': ['Londres', 'Manchester', 'Edimburgo'], 'GR': ['Atenas', 'Salónica'], 'HU': ['Budapest', 'Debrecen'], 'ID': ['Yakarta', 'Surabaya', 'Bandung'], 'IE': ['Dublín', 'Cork', 'Galway'], 'IL': ['Jerusalén', 'Tel Aviv'], 'IN': ['Nueva Delhi', 'Bombay', 'Bangalore'], 'IS': ['Reikiavik', 'Akureyri'], 'IT': ['Roma', 'Milán', 'Nápoles'], 'JP': ['Tokio', 'Osaka', 'Kioto'], 'KR': ['Seúl', 'Busan', 'Incheon'], 'MA': ['Rabat', 'Casablanca', 'Marrakech'], 'MX': ['Ciudad de México', 'Guadalajara', 'Monterrey'], 'NG': ['Abuya', 'Lagos', 'Kano'], 'NL': ['Ámsterdam', 'Róterdam', 'La Haya'], 'NO': ['Oslo', 'Bergen', 'Trondheim'], 'NZ': ['Wellington', 'Auckland', 'Christchurch'], 'PE': ['Lima', 'Cusco', 'Arequipa'], 'PH': ['Manila', 'Cebú', 'Dávao'], 'PL': ['Varsovia', 'Cracovia', 'Gdansk'], 'PT': ['Lisboa', 'Oporto', 'Coímbra'], 'RU': ['Moscú', 'San Petersburgo', 'Novosibirsk'], 'SA': ['Riad', 'Yeda', 'La Meca'], 'SE': ['Estocolmo', 'Gotemburgo', 'Malmö'], 'SG': ['Singapur'], 'TH': ['Bangkok', 'Chiang Mai', 'Phuket'], 'TR': ['Ankara', 'Estambul', 'Esmirna'], 'TW': ['Taipéi', 'Kaohsiung'], 'TER': ['Terrícola'], 'UA': ['Kyiv', 'Járkiv', 'Odesa'], 'US': ESTADOS_UNIDOS + ['Washington D. C.', 'Nueva York', 'Los Ángeles'], 'VE': ['Caracas', 'Maracaibo', 'Valencia'], 'VN': ['Hanói', 'Ciudad Ho Chi Minh', 'Da Nang'], 'ZA': ['Pretoria', 'Ciudad del Cabo', 'Johannesburgo']}
# Define la constante `CAPITALES_POR_PAIS` con un diccionario con las entradas indicadas.
CAPITALES_POR_PAIS = {'ATL': 'Atlantis', 'AD': 'Andorra la Vella', 'AE': 'Abu Dhabi', 'AF': 'Kabul', 'AG': "St. John's", 'AI': 'The Valley', 'AL': 'Tirana', 'AM': 'Yerevan', 'AN': 'Willemstad', 'AO': 'Luanda', 'AR': 'Buenos Aires', 'AS': 'Pago Pago', 'AT': 'Viena', 'AU': 'Canberra', 'AW': 'Oranjestad', 'AX': 'Mariehamn', 'AZ': 'Baku', 'BA': 'Sarajevo', 'BB': 'Bridgetown', 'BD': 'Dhaka', 'BE': 'Bruselas', 'BF': 'Ouagadougou', 'BG': 'Sofía', 'BH': 'Manama', 'BI': 'Gitega', 'BJ': 'Porto-Novo', 'BL': 'Gustavia', 'BM': 'Hamilton', 'BN': 'Bandar Seri Begawan', 'BO': 'Sucre', 'BQ': 'Willemstad', 'BR': 'Brasilia', 'BS': 'Nassau', 'BW': 'Gaborone', 'BY': 'Minsk', 'BZ': 'Belmopan', 'CA': 'Ottawa', 'CD': 'Kinshasa', 'CF': 'Bangui', 'CG': 'Brazzaville', 'CH': 'Berna', 'CI': 'Yamoussoukro', 'CK': 'Avarua', 'CL': 'Santiago', 'CM': 'Yaoundé', 'CN': 'Pekín', 'CO': 'Bogotá', 'CR': 'San José', 'CU': 'La Habana', 'CV': 'Praia', 'CW': 'Willemstad', 'CY': 'Nicosia', 'CZ': 'Praga', 'DE': 'Berlín', 'DJ': 'Yibuti', 'DK': 'Copenhague', 'DM': 'Roseau', 'DO': 'Santo Domingo', 'DZ': 'Argel', 'EC': 'Quito', 'EE': 'Tallin', 'EG': 'El Cairo', 'EH': 'El Aaiún', 'ER': 'Asmara', 'ES': 'Madrid', 'ET': 'Adís Abeba', 'FI': 'Helsinki', 'FJ': 'Suva', 'FK': 'Stanley', 'FM': 'Palikir', 'FO': 'Tórshavn', 'FR': 'París', 'GA': 'Libreville', 'GB': 'Londres', 'GD': "St. George's", 'GE': 'Tiflis', 'GF': 'Cayena', 'GG': 'St Peter Port', 'GH': 'Acra', 'GI': 'Gibraltar', 'GL': 'Nuuk', 'GM': 'Banjul', 'GN': 'Conakri', 'GP': 'Basse-Terre', 'GQ': 'Ciudad de la Paz', 'GR': 'Atenas', 'GT': 'Ciudad de Guatemala', 'GU': 'Hagåtña', 'GW': 'Bisáu', 'GY': 'Georgetown', 'HN': 'Tegucigalpa', 'HR': 'Zagreb', 'HT': 'Puerto Príncipe', 'HU': 'Budapest', 'ID': 'Yakarta', 'IE': 'Dublín', 'IL': 'Jerusalén', 'IM': 'Douglas', 'IN': 'Nueva Delhi', 'IQ': 'Bagdad', 'IR': 'Teherán', 'IS': 'Reikiavik', 'IT': 'Roma', 'JE': 'Saint Helier', 'JM': 'Kingston', 'JO': 'Amán', 'JP': 'Tokio', 'KE': 'Nairobi', 'KG': 'Biskek', 'KH': 'Nom Pen', 'KI': 'Tarawa', 'KM': 'Moroni', 'KN': 'Basseterre', 'KP': 'Pionyang', 'KR': 'Seúl', 'KW': 'Kuwait', 'KY': 'George Town', 'KZ': 'Astaná', 'LA': 'Vientián', 'LB': 'Beirut', 'LC': 'Castries', 'LI': 'Vaduz', 'LK': 'Colombo', 'LR': 'Monrovia', 'LS': 'Maseru', 'LT': 'Vilna', 'LU': 'Luxemburgo', 'LV': 'Riga', 'LY': 'Trípoli', 'MA': 'Rabat', 'MC': 'Mónaco', 'MD': 'Chisináu', 'ME': 'Podgorica', 'MF': 'Marigot', 'MG': 'Antananarivo', 'MH': 'Majuro', 'MK': 'Skopie', 'ML': 'Bamako', 'MM': 'Naipyidó', 'MN': 'Ulán Bator', 'MP': 'Saipán', 'MQ': 'Fort-de-France', 'MR': 'Nuakchot', 'MS': 'Plymouth', 'MT': 'La Valeta', 'MU': 'Port Louis', 'MV': 'Malé', 'MW': 'Lilongüe', 'MX': 'Ciudad de México', 'MY': 'Kuala Lumpur', 'MZ': 'Maputo', 'NA': 'Windhoek', 'NC': 'Numea', 'NE': 'Niamey', 'NF': 'Kingston', 'NG': 'Abuya', 'NI': 'Managua', 'NL': 'Ámsterdam', 'NO': 'Oslo', 'NP': 'Katmandú', 'NR': 'Yaren', 'NU': 'Alofi', 'NZ': 'Wellington', 'OM': 'Mascate', 'PA': 'Ciudad de Panamá', 'PE': 'Lima', 'PF': 'Papeete', 'PG': 'Port Moresby', 'PH': 'Manila', 'PK': 'Islamabad', 'PL': 'Varsovia', 'PM': 'Saint-Pierre', 'PR': 'San Juan', 'PS': 'Jerusalén Este', 'PT': 'Lisboa', 'PW': 'Melekeok', 'PY': 'Asunción', 'QA': 'Doha', 'RO': 'Bucarest', 'RS': 'Belgrado', 'RU': 'Moscú', 'RW': 'Kigali', 'SA': 'Riad', 'SB': 'Honiara', 'SC': 'Victoria', 'SD': 'Jartum', 'SS': 'Yuba', 'SE': 'Estocolmo', 'SG': 'Singapur', 'SI': 'Liubliana', 'SJ': 'Longyearbyen', 'SK': 'Bratislava', 'SL': 'Freetown', 'SM': 'San Marino', 'SN': 'Dakar', 'SO': 'Mogadiscio', 'SR': 'Paramaribo', 'ST': 'Santo Tomé', 'SV': 'San Salvador', 'SX': 'Philipsburg', 'SY': 'Damasco', 'SZ': 'Mbabane', 'TC': 'Cockburn Town', 'TD': 'Yamena', 'TG': 'Lomé', 'TH': 'Bangkok', 'TJ': 'Dusambé', 'TK': 'Atafu', 'TL': 'Dili', 'TM': 'Asjabad', 'TN': 'Túnez', 'TO': 'Nukualofa', 'TR': 'Ankara', 'TT': 'Puerto España', 'TV': 'Funafuti', 'TW': 'Taipéi', 'TER': 'Terrícola', 'TZ': 'Dodoma', 'UA': 'Kyiv', 'UG': 'Kampala', 'US': 'Washington D. C.', 'UY': 'Montevideo', 'UZ': 'Taskent', 'VA': 'Ciudad del Vaticano', 'VC': 'Kingstown', 'VE': 'Caracas', 'VG': 'Road Town', 'VI': 'Charlotte Amalie', 'VN': 'Hanói', 'VU': 'Port Vila', 'WF': 'Mata Utu', 'WS': 'Apia', 'YE': 'Saná', 'ZA': 'Pretoria', 'ZM': 'Lusaka', 'ZW': 'Harare'}
# Define la constante `CIUDADES_JAPON` con el resultado de llamar a `"\nAbashiri\nAbiko, Chiba\nAgano, Niigata\nAgeo\nAioi, Hyōgo\nAira, Kagoshima\nAisai\nAizuwakamatsu\nAkabira\nAkaiwa\nAkashi, Hyōgo\nAki, Kōchi\nAkiruno, Tokyo\nAkishima, Tokyo\nAkita (city)\nAkitakata\nAkune, Kagoshima\nAkō, Hyōgo\nAma, Aichi\nAmagasaki\nAmakusa, Kumamoto\nAmami, Kagoshima\nAnan, Tokushima\nAnjō\nAnnaka, Gunma\nAomori\nArao, Kumamoto\nArida, Wakayama\nAsago, Hyōgo\nAsahi, Chiba\nAsahikawa\nAsaka, Saitama\nAsakuchi\nAsakura, Fukuoka\nAshibetsu\nAshikaga, Tochigi\nAshiya, Hyōgo\nAso, Kumamoto\nAtami\nAtsugi\nAwa, Tokushima\nAwaji, Hyōgo\nAwara, Fukui\nAyabe, Kyoto\nAyase, Kanagawa\nAzumino\nBandō, Ibaraki\nBeppu\nBibai\nBizen, Okayama\nBungo-Ōno\nBungotakada, Ōita\nBuzen, Fukuoka\nChiba (city)\nChichibu, Saitama\nChigasaki, Kanagawa\nChikugo, Fukuoka\nChikuma, Nagano\nChikusei\nChikushino, Fukuoka\nChino, Nagano\nChiryū\nChita, Aichi\nChitose, Hokkaido\nChōfu\nChōshi\nChūō, Yamanashi\nDaisen, Akita\nDaitō, Osaka\nDate, Fukushima\nDate, Hokkaido\nDazaifu, Fukuoka\nEbetsu\nEbina, Kanagawa\nEbino, Miyazaki\nEchizen, Fukui\nEna, Gifu\nEniwa, Hokkaido\nEtajima, Hiroshima\nFuchū, Hiroshima\nFuchū, Tokyo\nFuefuki\nFuji, Shizuoka\nFujieda, Shizuoka\nFujiidera\nFujimi, Saitama\nFujimino, Saitama\nFujinomiya, Shizuoka\nFujioka, Gunma\nFujisawa, Kanagawa\nFujiyoshida\nFukagawa, Hokkaido\nFukaya, Saitama\nFukuchiyama, Kyoto\nFukui (city)\nFukuoka\nFukuroi, Shizuoka\nFukushima (city)\nFukutsu, Fukuoka\nFukuyama, Hiroshima\nFunabashi\nFurano, Hokkaido\nFussa, Tokyo\nFuttsu\nGamagōri\nGero, Gifu\nGifu\nGinowan, Okinawa\nGobō, Wakayama\nGojō, Nara\nGose, Nara\nGosen, Niigata\nGoshogawara\nGotemba, Shizuoka\nGotō, Nagasaki\nGujō, Gifu\nGyōda\nGōtsu, Shimane\nHabikino\nHachimantai, Iwate\nHachinohe\nHachiōji\nHadano, Kanagawa\nHagi, Yamaguchi\nHakodate\nHakui, Ishikawa\nHakusan, Ishikawa\nHamada, Shimane\nHamamatsu\nHamura, Tokyo\nHanamaki, Iwate\nHanda, Aichi\nHannan, Osaka\nHannō\nHanyū, Saitama\nHashima, Gifu\nHashimoto, Wakayama\nHasuda, Saitama\nHatsukaichi\nHekinan\nHida, Gifu\nHidaka, Saitama\nHigashihiroshima\nHigashikagawa, Kagawa\nHigashikurume, Tokyo\nHigashimatsushima\nHigashimatsuyama, Saitama\nHigashimurayama, Tokyo\nHigashine\nHigashiyamato, Tokyo\nHigashiōmi\nHigashiōsaka\nHikari, Yamaguchi\nHikone, Shiga\nHimeji\nHimi, Toyama\nHino, Tokyo\nHioki, Kagoshima\nHirado, Nagasaki\nHirakata\nHirakawa, Aomori\nHiratsuka\nHirosaki\nHiroshima\nHita, Ōita\nHitachi, Ibaraki\nHitachinaka, Ibaraki\nHitachiōmiya\nHitachiōta, Ibaraki\nHitoyoshi, Kumamoto\nHokota, Ibaraki\nHokuto, Hokkaido\nHokuto, Yamanashi\nHonjō, Saitama\nHyūga, Miyazaki\nHōfu\nIbara\nIbaraki, Osaka\nIbusuki\nIchihara, Chiba\nIchikawa, Chiba\nIchikikushikino\nIchinomiya, Aichi\nIchinoseki, Iwate\nIga, Mie\nIida, Nagano\nIiyama, Nagano\nIizuka, Fukuoka\nIkeda, Osaka\nIki, Nagasaki\nIkoma, Nara\nImabari, Ehime\nImari, Saga\nImizu\nIna, Nagano\nInabe\nInagi\nInashiki\nInazawa\nInuyama, Aichi\nInzai\nIruma, Saitama\nIsa, Kagoshima\nIsahaya, Nagasaki\nIse, Mie\nIsehara, Kanagawa\nIsesaki\nIshigaki, Okinawa\nIshikari, Hokkaido\nIshinomaki\nIshioka, Ibaraki\nIsumi\nItako, Ibaraki\nItami\nItoigawa\nItoman, Okinawa\nItoshima, Fukuoka\nItō, Shizuoka\nIwade, Wakayama\nIwaki, Fukushima\nIwakuni\nIwakura, Aichi\nIwamizawa\nIwanuma\nIwata, Shizuoka\nIyo, Ehime\nIzu, Shizuoka\nIzumi, Kagoshima\nIzumi, Osaka\nIzumisano\nIzumiōtsu\nIzumo, Shimane\nIzunokuni\nJōetsu, Niigata\nJōsō\nJōyō, Kyoto\nKadoma, Osaka\nKaga, Ishikawa\nKagoshima\nKahoku, Ishikawa\nKai, Yamanashi\nKainan, Wakayama\nKaizu\nKaizuka, Osaka\nKakamigahara\nKakegawa, Shizuoka\nKakogawa, Hyōgo\nKakuda, Miyagi\nKama, Fukuoka\nKamagaya\nKamaishi, Iwate\nKamakura\nKameoka, Kyoto\nKameyama, Mie\nKami, Kōchi\nKami-Amakusa\nKaminoyama\nKamisu\nKamo, Niigata\nKamogawa, Chiba\nKan'onji, Kagawa\nKanazawa\nKani, Gifu\nKanoya, Kagoshima\nKanuma, Tochigi\nKanzaki, Saga\nKaratsu, Saga\nKariya, Aichi\nKasai, Hyōgo\nKasama, Ibaraki\nKasaoka\nKashiba, Nara\nKashihara, Nara\nKashima, Ibaraki\nKashima, Saga\nKashiwa\nKashiwara\nKashiwazaki, Niigata\nKasuga, Fukuoka\nKasugai, Aichi\nKasukabe, Saitama\nKasumigaura, Ibaraki\nKatagami, Akita\nKatano\nKatori, Chiba\nKatsuragi, Nara\nKatsuura, Chiba\nKatsuyama, Fukui\nKatō, Hyōgo\nKawachinagano\nKawagoe, Saitama\nKawaguchi, Saitama\nKawanishi, Hyōgo\nKawasaki, Kanagawa\nKazo, Saitama\nKazuno, Akita\nKesennuma\nKikuchi, Kumamoto\nKikugawa\nKimitsu\nKinokawa, Wakayama\nKirishima, Kagoshima\nKiryū, Gunma\nKisarazu\nKishiwada, Osaka\nKitaakita\nKitahiroshima, Hokkaido\nKitaibaraki, Ibaraki\nKitakami, Iwate\nKitakata, Fukushima\nKitakyushu\nKitami\nKitamoto, Saitama\nKitanagoya\nKitsuki, Ōita\nKiyose, Tokyo\nKiyosu\nKizugawa, Kyoto\nKobayashi, Miyazaki\nKobe\nKodaira, Tokyo\nKoga, Fukuoka\nKoga, Ibaraki\nKoganei, Tokyo\nKokubunji, Tokyo\nKomae, Tokyo\nKomagane, Nagano\nKomaki\nKomatsu, Ishikawa\nKomatsushima, Tokushima\nKomoro, Nagano\nKonan, Shiga\nKosai, Shizuoka\nKoshigaya\nKudamatsu\nKuji, Iwate\nKuki, Saitama\nKumagaya\nKumamoto\nKumano, Mie\nKunisaki\nKunitachi, Tokyo\nKurashiki\nKurayoshi, Tottori\nKure, Hiroshima\nKurihara, Miyagi\nKurobe, Toyama\nKuroishi, Aomori\nKurume\nKusatsu, Shiga\nKushima, Miyazaki\nKushiro\nKuwana, Mie\nKyoto\nKyōtanabe, Kyoto\nKyōtango\nKōchi, Kōchi\nKōfu\nKōka, Shiga\nKōnan, Aichi\nKōnan, Kōchi\nKōnosu\nKōriyama\nKōshi, Kumamoto\nKōshū, Yamanashi\nMachida, Tokyo\nMaebashi\nMaibara, Shiga\nMaizuru\nMakinohara\nMakurazaki, Kagoshima\nManiwa\nMarugame, Kagawa\nMasuda, Shimane\nMatsubara\nMatsudo\nMatsue\nMatsumoto, Nagano\nMatsusaka\nMatsuura, Nagasaki\nMatsuyama\nMidori, Gunma\nMihara, Hiroshima\nMikasa, Hokkaido\nMiki, Hyōgo\nMima, Tokushima\nMimasaka, Okayama\nMinamata, Kumamoto\nMinami-Alps, Yamanashi\nMinamiashigara, Kanagawa\nMinamiawaji\nMinamibōsō\nMinamikyūshū\nMinamisatsuma\nMinamishimabara\nMinamisōma\nMinamiuonuma\nMine, Yamaguchi\nMino, Gifu\nMinoh\nMinokamo, Gifu\nMisato, Saitama (city)\nMisawa, Aomori\nMishima, Shizuoka\nMitaka, Tokyo\nMito, Ibaraki\nMitoyo, Kagawa\nMitsuke\nMiura, Kanagawa\nMiyako, Iwate\nMiyakojima, Okinawa\nMiyakonojō\nMiyama, Fukuoka\nMiyawaka\nMiyazaki (city)\nMiyazu, Kyoto\nMiyoshi, Aichi\nMiyoshi, Hiroshima\nMiyoshi, Tokushima\nMizuho, Gifu\nMizunami, Gifu\nMobara\nMonbetsu, Hokkaido\nMooka, Tochigi\nMoriguchi, Osaka\nMorioka\nMoriya, Ibaraki\nMoriyama, Shiga\nMotomiya, Fukushima\nMotosu, Gifu\nMukō\nMunakata, Fukuoka\nMurakami, Niigata\nMurayama, Yamagata\nMuroran\nMuroto, Kōchi\nMusashimurayama, Tokyo\nMusashino, Tokyo\nMutsu, Aomori\nMyōkō, Niigata\nNabari, Mie\nNagahama, Shiga\nNagai, Yamagata\nNagakute\nNagano (city)\nNagaoka, Niigata\nNagaokakyō, Kyoto\nNagareyama\nNagasaki\nNagato, Yamaguchi\nNago\nNagoya\nNaha\nNaka, Ibaraki\nNakagawa, Fukuoka\nNakama, Fukuoka\nNakano, Nagano\nNakatsu, Ōita\nNakatsugawa\nNamegata\nNamerikawa, Toyama\nNan'yō, Yamagata\nNanao, Ishikawa\nNanjō\nNankoku, Kōchi\nNantan, Kyoto\nNanto, Toyama\nNara (city)\nNarashino\nNarita, Chiba\nNaruto, Tokushima\nNasukarasuyama\nNasushiobara\nNatori, Miyagi\nNayoro\nNemuro, Hokkaido\nNeyagawa, Osaka\nNichinan, Miyazaki\nNihonmatsu, Fukushima\nNiigata (city)\nNiihama\nNiimi\nNiiza, Saitama\nNikaho, Akita\nNikkō\nNinohe, Iwate\nNirasaki, Yamanashi\nNishinomiya\nNishinoomote, Kagoshima\nNishio\nNishitokyo\nNishiwaki, Hyōgo\nNisshin, Aichi\nNobeoka\nNoboribetsu\nNoda, Chiba\nNomi, Ishikawa\nNonoichi, Ishikawa\nNoshiro, Akita\nNumata, Gunma\nNumazu\nNōgata, Fukuoka\nObama, Fukui\nObanazawa\nObihiro\nOdawara\nOga, Akita\nOgi, Saga\nOgōri, Fukuoka\nOjiya, Niigata\nOkaya, Nagano\nOkayama\nOkazaki, Aichi\nOkegawa, Saitama\nOkinawa (city)\nOmaezaki\nOmitama\nOno, Hyōgo\nOnomichi\nOsaka\nOtaru\nOwariasahi\nOwase\nOyabe, Toyama\nOyama, Tochigi\nRikuzentakata, Iwate\nRittō, Shiga\nRumoi, Hokkaido\nRyūgasaki, Ibaraki\nSabae, Fukui\nSado, Niigata\nSaga (city)\nSagae\nSagamihara\nSaijō, Ehime\nSaikai, Nagasaki\nSaiki, Ōita\nSaitama (city)\nSaito, Miyazaki\nSakado, Saitama\nSakai\nSakai, Fukui\nSakaide, Kagawa\nSakaiminato, Tottori\nSakata, Yamagata\nSaku, Nagano\nSakura, Chiba\nSakura, Tochigi\nSakuragawa, Ibaraki\nSakurai, Nara\nSan'yō-Onoda\nSanda, Hyōgo\nSanjō, Niigata\nSanmu\nSano, Tochigi\nSanuki, Kagawa\nSapporo\nSasebo\nSatsumasendai, Kagoshima\nSatte, Saitama\nSayama\nSeiyo, Ehime\nSeki, Gifu\nSemboku, Akita\nSendai\nSennan, Osaka\nSeto, Aichi\nSetouchi, Okayama\nSettsu, Osaka\nShibata, Niigata\nShibetsu, Hokkaido\nShibukawa, Gunma\nShibushi, Kagoshima\nShijōnawate\nShiki, Saitama\nShikokuchūō\nShima, Mie\nShimabara, Nagasaki\nShimada, Shizuoka\nShimanto, Kōchi (city)\nShimoda, Shizuoka\nShimonoseki\nShimotsuke, Tochigi\nShimotsuma, Ibaraki\nShingū, Wakayama\nShinjō, Yamagata\nShinshiro\nShiogama\nShiojiri, Nagano\nShirakawa, Fukushima\nShiraoka, Saitama\nShiroi\nShiroishi, Miyagi\nShisō, Hyōgo\nShizuoka (city)\nShōbara\nShūnan\nSodegaura\nSoo, Kagoshima\nSuita\nSukagawa, Fukushima\nSukumo, Kōchi\nSumoto, Hyōgo\nSunagawa, Hokkaido\nSusaki, Kōchi\nSusono\nSuwa, Nagano\nSuzaka, Nagano\nSuzu, Ishikawa\nSuzuka, Mie\nSōja\nSōka\nSōma, Fukushima\nSōsa\nTachikawa, Tokyo\nTagajō\nTagawa, Fukuoka\nTahara, Aichi\nTainai\nTajimi\nTakahagi, Ibaraki\nTakahama, Aichi\nTakahashi, Okayama\nTakaishi, Osaka\nTakamatsu\nTakaoka, Toyama\nTakarazuka, Hyōgo\nTakasago, Hyōgo\nTakasaki\nTakashima, Shiga\nTakatsuki\nTakayama, Gifu\nTakehara, Hiroshima\nTakeo, Saga\nTaketa, Ōita\nTakikawa, Hokkaido\nTakizawa, Iwate\nTaku, Saga\nTama, Tokyo\nTamana, Kumamoto\nTamano\nTamba, Hyōgo\nTamba-Sasayama\nTamura, Fukushima\nTanabe, Wakayama\nTarumizu, Kagoshima\nTatebayashi, Gunma\nTateyama, Chiba\nTatsuno, Hyōgo\nTendō, Yamagata\nTenri, Nara\nToba, Mie\nTochigi (city)\nToda, Saitama\nToki, Gifu\nTokoname\nTokorozawa, Saitama\nTokushima (city)\nTokyo\nTomakomai\nTome, Miyagi\nTomigusuku, Okinawa\nTomioka, Gunma\nTomisato\nTomiya, Miyagi\nTonami, Toyama\nTondabayashi\nToride, Ibaraki\nTosa, Kōchi\nTosashimizu, Kōchi\nTosu, Saga\nTottori (city)\nTowada\nToyama (city)\nToyoake\nToyohashi\nToyokawa, Aichi\nToyonaka\nToyooka, Hyōgo\nToyota, Aichi\nTsu, Mie\nTsubame, Niigata\nTsuchiura\nTsugaru, Aomori\nTsukuba\nTsukubamirai, Ibaraki\nTsukumi, Ōita\nTsuru, Yamanashi\nTsuruga, Fukui\nTsurugashima, Saitama\nTsuruoka\nTsushima, Aichi\nTsushima, Nagasaki\nTsuyama\nTōgane\nTōkai, Aichi\nTōkamachi\nTōmi, Nagano\nTōno, Iwate\nTōon, Ehime\nUbe, Yamaguchi\nUda, Nara\nUeda, Nagano\nUenohara\nUji\nUki, Kumamoto\nUkiha, Fukuoka\nUnnan\nUnzen, Nagasaki\nUonuma\nUozu, Toyama\nUrasoe, Okinawa\nUrayasu\nUreshino, Saga\nUruma\nUsa, Ōita\nUshiku, Ibaraki\nUsuki, Ōita\nUtashinai\nUto, Kumamoto\nUtsunomiya\nUwajima, Ehime\nWajima, Ishikawa\nWakayama (city)\nWakkanai\nWakō, Saitama\nWarabi, Saitama\nYabu, Hyōgo\nYachimata\nYachiyo, Chiba\nYaita\nYaizu\nYamaga, Kumamoto\nYamagata (city)\nYamagata, Gifu\nYamaguchi (city)\nYamanashi (city)\nYamato, Kanagawa\nYamatokōriyama\nYamatotakada, Nara\nYame\nYanagawa, Fukuoka\nYanai, Yamaguchi\nYao, Osaka\nYashio, Saitama\nYasu, Shiga\nYasugi, Shimane\nYatomi\nYatsushiro\nYawata\nYawatahama\nYokkaichi\nYokohama\nYokosuka\nYokote, Akita\nYonago\nYonezawa, Yamagata\nYoshikawa, Saitama\nYoshinogawa, Tokushima\nYotsukaidō\nYufu\nYukuhashi, Fukuoka\nYurihonjō\nYuzawa, Akita\nYūbari, Hokkaido\nYūki, Ibaraki\nZama, Kanagawa\nZentsūji, Kagawa\nZushi, Kanagawa\nŌamishirasato\nŌbu\nŌda, Shimane\nŌdate\nŌfunato\nŌgaki\nŌita (city)\nŌkawa, Fukuoka\nŌmachi, Nagano\nŌme, Tokyo\nŌmihachiman\nŌmura, Nagasaki\nŌmuta, Fukuoka\nŌno, Fukui\nŌnojō\nŌsakasayama\nŌsaki, Miyagi\nŌshū, Iwate\nŌta, Gunma\nŌtake, Hiroshima\nŌtawara\nŌtsu\nŌtsuki, Yamanashi\nŌzu, Ehime\n".strip().splitlines`.
CIUDADES_JAPON = "\nAbashiri\nAbiko, Chiba\nAgano, Niigata\nAgeo\nAioi, Hyōgo\nAira, Kagoshima\nAisai\nAizuwakamatsu\nAkabira\nAkaiwa\nAkashi, Hyōgo\nAki, Kōchi\nAkiruno, Tokyo\nAkishima, Tokyo\nAkita (city)\nAkitakata\nAkune, Kagoshima\nAkō, Hyōgo\nAma, Aichi\nAmagasaki\nAmakusa, Kumamoto\nAmami, Kagoshima\nAnan, Tokushima\nAnjō\nAnnaka, Gunma\nAomori\nArao, Kumamoto\nArida, Wakayama\nAsago, Hyōgo\nAsahi, Chiba\nAsahikawa\nAsaka, Saitama\nAsakuchi\nAsakura, Fukuoka\nAshibetsu\nAshikaga, Tochigi\nAshiya, Hyōgo\nAso, Kumamoto\nAtami\nAtsugi\nAwa, Tokushima\nAwaji, Hyōgo\nAwara, Fukui\nAyabe, Kyoto\nAyase, Kanagawa\nAzumino\nBandō, Ibaraki\nBeppu\nBibai\nBizen, Okayama\nBungo-Ōno\nBungotakada, Ōita\nBuzen, Fukuoka\nChiba (city)\nChichibu, Saitama\nChigasaki, Kanagawa\nChikugo, Fukuoka\nChikuma, Nagano\nChikusei\nChikushino, Fukuoka\nChino, Nagano\nChiryū\nChita, Aichi\nChitose, Hokkaido\nChōfu\nChōshi\nChūō, Yamanashi\nDaisen, Akita\nDaitō, Osaka\nDate, Fukushima\nDate, Hokkaido\nDazaifu, Fukuoka\nEbetsu\nEbina, Kanagawa\nEbino, Miyazaki\nEchizen, Fukui\nEna, Gifu\nEniwa, Hokkaido\nEtajima, Hiroshima\nFuchū, Hiroshima\nFuchū, Tokyo\nFuefuki\nFuji, Shizuoka\nFujieda, Shizuoka\nFujiidera\nFujimi, Saitama\nFujimino, Saitama\nFujinomiya, Shizuoka\nFujioka, Gunma\nFujisawa, Kanagawa\nFujiyoshida\nFukagawa, Hokkaido\nFukaya, Saitama\nFukuchiyama, Kyoto\nFukui (city)\nFukuoka\nFukuroi, Shizuoka\nFukushima (city)\nFukutsu, Fukuoka\nFukuyama, Hiroshima\nFunabashi\nFurano, Hokkaido\nFussa, Tokyo\nFuttsu\nGamagōri\nGero, Gifu\nGifu\nGinowan, Okinawa\nGobō, Wakayama\nGojō, Nara\nGose, Nara\nGosen, Niigata\nGoshogawara\nGotemba, Shizuoka\nGotō, Nagasaki\nGujō, Gifu\nGyōda\nGōtsu, Shimane\nHabikino\nHachimantai, Iwate\nHachinohe\nHachiōji\nHadano, Kanagawa\nHagi, Yamaguchi\nHakodate\nHakui, Ishikawa\nHakusan, Ishikawa\nHamada, Shimane\nHamamatsu\nHamura, Tokyo\nHanamaki, Iwate\nHanda, Aichi\nHannan, Osaka\nHannō\nHanyū, Saitama\nHashima, Gifu\nHashimoto, Wakayama\nHasuda, Saitama\nHatsukaichi\nHekinan\nHida, Gifu\nHidaka, Saitama\nHigashihiroshima\nHigashikagawa, Kagawa\nHigashikurume, Tokyo\nHigashimatsushima\nHigashimatsuyama, Saitama\nHigashimurayama, Tokyo\nHigashine\nHigashiyamato, Tokyo\nHigashiōmi\nHigashiōsaka\nHikari, Yamaguchi\nHikone, Shiga\nHimeji\nHimi, Toyama\nHino, Tokyo\nHioki, Kagoshima\nHirado, Nagasaki\nHirakata\nHirakawa, Aomori\nHiratsuka\nHirosaki\nHiroshima\nHita, Ōita\nHitachi, Ibaraki\nHitachinaka, Ibaraki\nHitachiōmiya\nHitachiōta, Ibaraki\nHitoyoshi, Kumamoto\nHokota, Ibaraki\nHokuto, Hokkaido\nHokuto, Yamanashi\nHonjō, Saitama\nHyūga, Miyazaki\nHōfu\nIbara\nIbaraki, Osaka\nIbusuki\nIchihara, Chiba\nIchikawa, Chiba\nIchikikushikino\nIchinomiya, Aichi\nIchinoseki, Iwate\nIga, Mie\nIida, Nagano\nIiyama, Nagano\nIizuka, Fukuoka\nIkeda, Osaka\nIki, Nagasaki\nIkoma, Nara\nImabari, Ehime\nImari, Saga\nImizu\nIna, Nagano\nInabe\nInagi\nInashiki\nInazawa\nInuyama, Aichi\nInzai\nIruma, Saitama\nIsa, Kagoshima\nIsahaya, Nagasaki\nIse, Mie\nIsehara, Kanagawa\nIsesaki\nIshigaki, Okinawa\nIshikari, Hokkaido\nIshinomaki\nIshioka, Ibaraki\nIsumi\nItako, Ibaraki\nItami\nItoigawa\nItoman, Okinawa\nItoshima, Fukuoka\nItō, Shizuoka\nIwade, Wakayama\nIwaki, Fukushima\nIwakuni\nIwakura, Aichi\nIwamizawa\nIwanuma\nIwata, Shizuoka\nIyo, Ehime\nIzu, Shizuoka\nIzumi, Kagoshima\nIzumi, Osaka\nIzumisano\nIzumiōtsu\nIzumo, Shimane\nIzunokuni\nJōetsu, Niigata\nJōsō\nJōyō, Kyoto\nKadoma, Osaka\nKaga, Ishikawa\nKagoshima\nKahoku, Ishikawa\nKai, Yamanashi\nKainan, Wakayama\nKaizu\nKaizuka, Osaka\nKakamigahara\nKakegawa, Shizuoka\nKakogawa, Hyōgo\nKakuda, Miyagi\nKama, Fukuoka\nKamagaya\nKamaishi, Iwate\nKamakura\nKameoka, Kyoto\nKameyama, Mie\nKami, Kōchi\nKami-Amakusa\nKaminoyama\nKamisu\nKamo, Niigata\nKamogawa, Chiba\nKan'onji, Kagawa\nKanazawa\nKani, Gifu\nKanoya, Kagoshima\nKanuma, Tochigi\nKanzaki, Saga\nKaratsu, Saga\nKariya, Aichi\nKasai, Hyōgo\nKasama, Ibaraki\nKasaoka\nKashiba, Nara\nKashihara, Nara\nKashima, Ibaraki\nKashima, Saga\nKashiwa\nKashiwara\nKashiwazaki, Niigata\nKasuga, Fukuoka\nKasugai, Aichi\nKasukabe, Saitama\nKasumigaura, Ibaraki\nKatagami, Akita\nKatano\nKatori, Chiba\nKatsuragi, Nara\nKatsuura, Chiba\nKatsuyama, Fukui\nKatō, Hyōgo\nKawachinagano\nKawagoe, Saitama\nKawaguchi, Saitama\nKawanishi, Hyōgo\nKawasaki, Kanagawa\nKazo, Saitama\nKazuno, Akita\nKesennuma\nKikuchi, Kumamoto\nKikugawa\nKimitsu\nKinokawa, Wakayama\nKirishima, Kagoshima\nKiryū, Gunma\nKisarazu\nKishiwada, Osaka\nKitaakita\nKitahiroshima, Hokkaido\nKitaibaraki, Ibaraki\nKitakami, Iwate\nKitakata, Fukushima\nKitakyushu\nKitami\nKitamoto, Saitama\nKitanagoya\nKitsuki, Ōita\nKiyose, Tokyo\nKiyosu\nKizugawa, Kyoto\nKobayashi, Miyazaki\nKobe\nKodaira, Tokyo\nKoga, Fukuoka\nKoga, Ibaraki\nKoganei, Tokyo\nKokubunji, Tokyo\nKomae, Tokyo\nKomagane, Nagano\nKomaki\nKomatsu, Ishikawa\nKomatsushima, Tokushima\nKomoro, Nagano\nKonan, Shiga\nKosai, Shizuoka\nKoshigaya\nKudamatsu\nKuji, Iwate\nKuki, Saitama\nKumagaya\nKumamoto\nKumano, Mie\nKunisaki\nKunitachi, Tokyo\nKurashiki\nKurayoshi, Tottori\nKure, Hiroshima\nKurihara, Miyagi\nKurobe, Toyama\nKuroishi, Aomori\nKurume\nKusatsu, Shiga\nKushima, Miyazaki\nKushiro\nKuwana, Mie\nKyoto\nKyōtanabe, Kyoto\nKyōtango\nKōchi, Kōchi\nKōfu\nKōka, Shiga\nKōnan, Aichi\nKōnan, Kōchi\nKōnosu\nKōriyama\nKōshi, Kumamoto\nKōshū, Yamanashi\nMachida, Tokyo\nMaebashi\nMaibara, Shiga\nMaizuru\nMakinohara\nMakurazaki, Kagoshima\nManiwa\nMarugame, Kagawa\nMasuda, Shimane\nMatsubara\nMatsudo\nMatsue\nMatsumoto, Nagano\nMatsusaka\nMatsuura, Nagasaki\nMatsuyama\nMidori, Gunma\nMihara, Hiroshima\nMikasa, Hokkaido\nMiki, Hyōgo\nMima, Tokushima\nMimasaka, Okayama\nMinamata, Kumamoto\nMinami-Alps, Yamanashi\nMinamiashigara, Kanagawa\nMinamiawaji\nMinamibōsō\nMinamikyūshū\nMinamisatsuma\nMinamishimabara\nMinamisōma\nMinamiuonuma\nMine, Yamaguchi\nMino, Gifu\nMinoh\nMinokamo, Gifu\nMisato, Saitama (city)\nMisawa, Aomori\nMishima, Shizuoka\nMitaka, Tokyo\nMito, Ibaraki\nMitoyo, Kagawa\nMitsuke\nMiura, Kanagawa\nMiyako, Iwate\nMiyakojima, Okinawa\nMiyakonojō\nMiyama, Fukuoka\nMiyawaka\nMiyazaki (city)\nMiyazu, Kyoto\nMiyoshi, Aichi\nMiyoshi, Hiroshima\nMiyoshi, Tokushima\nMizuho, Gifu\nMizunami, Gifu\nMobara\nMonbetsu, Hokkaido\nMooka, Tochigi\nMoriguchi, Osaka\nMorioka\nMoriya, Ibaraki\nMoriyama, Shiga\nMotomiya, Fukushima\nMotosu, Gifu\nMukō\nMunakata, Fukuoka\nMurakami, Niigata\nMurayama, Yamagata\nMuroran\nMuroto, Kōchi\nMusashimurayama, Tokyo\nMusashino, Tokyo\nMutsu, Aomori\nMyōkō, Niigata\nNabari, Mie\nNagahama, Shiga\nNagai, Yamagata\nNagakute\nNagano (city)\nNagaoka, Niigata\nNagaokakyō, Kyoto\nNagareyama\nNagasaki\nNagato, Yamaguchi\nNago\nNagoya\nNaha\nNaka, Ibaraki\nNakagawa, Fukuoka\nNakama, Fukuoka\nNakano, Nagano\nNakatsu, Ōita\nNakatsugawa\nNamegata\nNamerikawa, Toyama\nNan'yō, Yamagata\nNanao, Ishikawa\nNanjō\nNankoku, Kōchi\nNantan, Kyoto\nNanto, Toyama\nNara (city)\nNarashino\nNarita, Chiba\nNaruto, Tokushima\nNasukarasuyama\nNasushiobara\nNatori, Miyagi\nNayoro\nNemuro, Hokkaido\nNeyagawa, Osaka\nNichinan, Miyazaki\nNihonmatsu, Fukushima\nNiigata (city)\nNiihama\nNiimi\nNiiza, Saitama\nNikaho, Akita\nNikkō\nNinohe, Iwate\nNirasaki, Yamanashi\nNishinomiya\nNishinoomote, Kagoshima\nNishio\nNishitokyo\nNishiwaki, Hyōgo\nNisshin, Aichi\nNobeoka\nNoboribetsu\nNoda, Chiba\nNomi, Ishikawa\nNonoichi, Ishikawa\nNoshiro, Akita\nNumata, Gunma\nNumazu\nNōgata, Fukuoka\nObama, Fukui\nObanazawa\nObihiro\nOdawara\nOga, Akita\nOgi, Saga\nOgōri, Fukuoka\nOjiya, Niigata\nOkaya, Nagano\nOkayama\nOkazaki, Aichi\nOkegawa, Saitama\nOkinawa (city)\nOmaezaki\nOmitama\nOno, Hyōgo\nOnomichi\nOsaka\nOtaru\nOwariasahi\nOwase\nOyabe, Toyama\nOyama, Tochigi\nRikuzentakata, Iwate\nRittō, Shiga\nRumoi, Hokkaido\nRyūgasaki, Ibaraki\nSabae, Fukui\nSado, Niigata\nSaga (city)\nSagae\nSagamihara\nSaijō, Ehime\nSaikai, Nagasaki\nSaiki, Ōita\nSaitama (city)\nSaito, Miyazaki\nSakado, Saitama\nSakai\nSakai, Fukui\nSakaide, Kagawa\nSakaiminato, Tottori\nSakata, Yamagata\nSaku, Nagano\nSakura, Chiba\nSakura, Tochigi\nSakuragawa, Ibaraki\nSakurai, Nara\nSan'yō-Onoda\nSanda, Hyōgo\nSanjō, Niigata\nSanmu\nSano, Tochigi\nSanuki, Kagawa\nSapporo\nSasebo\nSatsumasendai, Kagoshima\nSatte, Saitama\nSayama\nSeiyo, Ehime\nSeki, Gifu\nSemboku, Akita\nSendai\nSennan, Osaka\nSeto, Aichi\nSetouchi, Okayama\nSettsu, Osaka\nShibata, Niigata\nShibetsu, Hokkaido\nShibukawa, Gunma\nShibushi, Kagoshima\nShijōnawate\nShiki, Saitama\nShikokuchūō\nShima, Mie\nShimabara, Nagasaki\nShimada, Shizuoka\nShimanto, Kōchi (city)\nShimoda, Shizuoka\nShimonoseki\nShimotsuke, Tochigi\nShimotsuma, Ibaraki\nShingū, Wakayama\nShinjō, Yamagata\nShinshiro\nShiogama\nShiojiri, Nagano\nShirakawa, Fukushima\nShiraoka, Saitama\nShiroi\nShiroishi, Miyagi\nShisō, Hyōgo\nShizuoka (city)\nShōbara\nShūnan\nSodegaura\nSoo, Kagoshima\nSuita\nSukagawa, Fukushima\nSukumo, Kōchi\nSumoto, Hyōgo\nSunagawa, Hokkaido\nSusaki, Kōchi\nSusono\nSuwa, Nagano\nSuzaka, Nagano\nSuzu, Ishikawa\nSuzuka, Mie\nSōja\nSōka\nSōma, Fukushima\nSōsa\nTachikawa, Tokyo\nTagajō\nTagawa, Fukuoka\nTahara, Aichi\nTainai\nTajimi\nTakahagi, Ibaraki\nTakahama, Aichi\nTakahashi, Okayama\nTakaishi, Osaka\nTakamatsu\nTakaoka, Toyama\nTakarazuka, Hyōgo\nTakasago, Hyōgo\nTakasaki\nTakashima, Shiga\nTakatsuki\nTakayama, Gifu\nTakehara, Hiroshima\nTakeo, Saga\nTaketa, Ōita\nTakikawa, Hokkaido\nTakizawa, Iwate\nTaku, Saga\nTama, Tokyo\nTamana, Kumamoto\nTamano\nTamba, Hyōgo\nTamba-Sasayama\nTamura, Fukushima\nTanabe, Wakayama\nTarumizu, Kagoshima\nTatebayashi, Gunma\nTateyama, Chiba\nTatsuno, Hyōgo\nTendō, Yamagata\nTenri, Nara\nToba, Mie\nTochigi (city)\nToda, Saitama\nToki, Gifu\nTokoname\nTokorozawa, Saitama\nTokushima (city)\nTokyo\nTomakomai\nTome, Miyagi\nTomigusuku, Okinawa\nTomioka, Gunma\nTomisato\nTomiya, Miyagi\nTonami, Toyama\nTondabayashi\nToride, Ibaraki\nTosa, Kōchi\nTosashimizu, Kōchi\nTosu, Saga\nTottori (city)\nTowada\nToyama (city)\nToyoake\nToyohashi\nToyokawa, Aichi\nToyonaka\nToyooka, Hyōgo\nToyota, Aichi\nTsu, Mie\nTsubame, Niigata\nTsuchiura\nTsugaru, Aomori\nTsukuba\nTsukubamirai, Ibaraki\nTsukumi, Ōita\nTsuru, Yamanashi\nTsuruga, Fukui\nTsurugashima, Saitama\nTsuruoka\nTsushima, Aichi\nTsushima, Nagasaki\nTsuyama\nTōgane\nTōkai, Aichi\nTōkamachi\nTōmi, Nagano\nTōno, Iwate\nTōon, Ehime\nUbe, Yamaguchi\nUda, Nara\nUeda, Nagano\nUenohara\nUji\nUki, Kumamoto\nUkiha, Fukuoka\nUnnan\nUnzen, Nagasaki\nUonuma\nUozu, Toyama\nUrasoe, Okinawa\nUrayasu\nUreshino, Saga\nUruma\nUsa, Ōita\nUshiku, Ibaraki\nUsuki, Ōita\nUtashinai\nUto, Kumamoto\nUtsunomiya\nUwajima, Ehime\nWajima, Ishikawa\nWakayama (city)\nWakkanai\nWakō, Saitama\nWarabi, Saitama\nYabu, Hyōgo\nYachimata\nYachiyo, Chiba\nYaita\nYaizu\nYamaga, Kumamoto\nYamagata (city)\nYamagata, Gifu\nYamaguchi (city)\nYamanashi (city)\nYamato, Kanagawa\nYamatokōriyama\nYamatotakada, Nara\nYame\nYanagawa, Fukuoka\nYanai, Yamaguchi\nYao, Osaka\nYashio, Saitama\nYasu, Shiga\nYasugi, Shimane\nYatomi\nYatsushiro\nYawata\nYawatahama\nYokkaichi\nYokohama\nYokosuka\nYokote, Akita\nYonago\nYonezawa, Yamagata\nYoshikawa, Saitama\nYoshinogawa, Tokushima\nYotsukaidō\nYufu\nYukuhashi, Fukuoka\nYurihonjō\nYuzawa, Akita\nYūbari, Hokkaido\nYūki, Ibaraki\nZama, Kanagawa\nZentsūji, Kagawa\nZushi, Kanagawa\nŌamishirasato\nŌbu\nŌda, Shimane\nŌdate\nŌfunato\nŌgaki\nŌita (city)\nŌkawa, Fukuoka\nŌmachi, Nagano\nŌme, Tokyo\nŌmihachiman\nŌmura, Nagasaki\nŌmuta, Fukuoka\nŌno, Fukui\nŌnojō\nŌsakasayama\nŌsaki, Miyagi\nŌshū, Iwate\nŌta, Gunma\nŌtake, Hiroshima\nŌtawara\nŌtsu\nŌtsuki, Yamanashi\nŌzu, Ehime\n".strip().splitlines()
# Define la constante `LOCALIDADES_POR_PAIS['JP']` con el resultado de `CIUDADES_JAPON`.
LOCALIDADES_POR_PAIS['JP'] = CIUDADES_JAPON
# Define la constante `LOCALIDADES_ADICIONALES_POR_PAIS` con un diccionario con las entradas indicadas.
LOCALIDADES_ADICIONALES_POR_PAIS = {'AD': ['les Escaldes', 'Encamp', 'Sant Julià de Lòria', 'la Massana', 'Canillo', 'Ordino'], 'AE': ['Dubai', 'Abu Dhabi', 'Sharjah', 'Al Ain City', 'Ajman', 'Dayrah', 'Ras Al Khaimah', 'Musaffah', 'Jebel Ali', 'Business Bay', 'Dubai Investments Park', 'Dubai Marina'], 'AF': ['Kabul', 'Herāt', 'Kandahār', 'Mazār-e Sharīf', 'Jalālābād', 'Kunduz', 'Ghazni', 'Balkh', 'Bagrām', 'Baghlān', 'Gardez', 'Khōst'], 'AG': ['Saint John’s', 'St. Paul Parish', 'St. George Parish', 'St. Mary Parish', 'St. Peter Parish', 'Piggotts', 'Bolands', 'Codrington', 'Parham', 'Freetown', 'Falmouth'], 'AI': ['The Valley', 'Blowing Point Village', 'East End Village', 'Sandy Hill', 'Sandy Ground Village', 'Farrington', 'George Hill', 'Island Harbour', 'North Hill Village', 'North Side', 'South Hill Village', 'Stoney Ground'], 'AL': ['Tirana', 'Durrës', 'Vlorë', 'Elbasan', 'Shkodër', 'Lushnjë', 'Berat', 'Fier-Çifçi', 'Korçë', 'Fier', 'Krujë', 'Pogradec'], 'AM': ['Yerevan', 'Malatia-Sebastia', 'Shengavit', 'Nor Nork', 'Kentron', 'Erebuni', 'Ajapnyak', 'Arabkir', 'Gyumri', 'Vanadzor', 'Kanaker-Zeytun', 'Avan'], 'AN': ['Willemstad', 'Philipsburg', 'Kralendijk'], 'AO': ['Luanda', 'Mulenvos', 'Viana', 'Kikolo', 'Maianga', 'Camama', 'Golfe', 'Calumbo', 'Hoji ya Henda', 'Lubango', 'Huambo', 'Benguela'], 'AR': ['Mar del Plata', 'San Miguel de Tucumán', 'Salta', 'Santa Fe', 'Avellaneda', 'Corrientes', 'Posadas', 'Bahía Blanca', 'Resistencia', 'Merlo', 'Quilmes', 'San Salvador de Jujuy'], 'AS': ['Pago Pago', 'Tāfuna', 'Ta`ū', 'Taulaga'], 'AT': ['Vienna', 'Linz', 'Favoriten', 'Donaustadt', 'Floridsdorf', 'Salzburg', 'Innsbruck', 'Ottakring', 'Simmering', 'Klagenfurt am Wörthersee', 'Landstraße', 'Penzing'], 'AU': ['Sydney', 'Brisbane', 'Perth', 'Adelaide', 'Gold Coast', 'Newcastle', 'Sunshine Coast', 'Central Coast', 'Logan City', 'Geelong', 'Wollongong', 'Hobart'], 'AW': ['Oranjestad', 'Noord', 'Tanki Leendert', 'Santa Cruz', 'Butucu', 'San Nicolas', 'Paradera', 'Savaneta', 'Malmok', 'Palm Beach', 'Pos Chiquito', 'Alto Vista'], 'AX': ['Mariehamn', 'Ytterby', 'Yomala'], 'AZ': ['Baku', 'Sumgayit', 'Ganja', 'Khirdalan', 'Yevlakh', 'Mingachevir', 'Naxçıvan', 'Lankaran', 'Qaraçuxur', 'Lerik', 'Şirvan', 'Sheki'], 'BA': ['Sarajevo', 'Banja Luka', 'Zenica', 'Tuzla', 'Mostar', 'Bihać', 'Ilidža', 'Lukavac', 'Bugojno', 'Brčko', 'Bijeljina', 'Prijedor'], 'BB': ['Bridgetown', 'White Hill', 'Speightstown', 'Oistins', 'Bathsheba', 'Holetown', 'Crane', 'Greenland', 'Checker Hall', 'Four Cross Roads', 'Welchman Hall'], 'BD': ['Dhaka', 'Chattogram', 'Gazipur', 'Khulna', 'Rangpur', 'Rajshahi', 'Comilla', 'Pallabi', 'Mirpur Model Thana', 'Mohammadpur', 'Hāthazāri', 'Shibganj'], 'BE': ['Brussels', 'Antwerp', 'Gent', 'Charleroi', 'Liège', 'Anderlecht', 'Schaerbeek', 'Brugge', 'Namur', 'Leuven', 'Molenbeek-Saint-Jean', 'Mons'], 'BF': ['Ouagadougou', 'Bobo-Dioulasso', 'Koudougou', 'Saaba', 'Ouahigouya', 'Kaya', 'Banfora', 'Pouytenga', 'Houndé', "Fada N'gourma", 'Nioko I', 'Dédougou'], 'BG': ['Sofia', 'Plovdiv', 'Varna', 'Burgas', 'Stara Zagora', 'Ruse', 'Pleven', 'Sliven', 'Pernik', 'Shumen', 'Dobrich', 'Blagoevgrad'], 'BH': ['Al Muharraq', 'Manama', 'Madīnat Ḩamad', 'Ar Rifā‘', 'Sitrah', 'Jidd Ḩafş', 'Dār Kulayb', 'Madīnat ‘Īsá', 'Al Ḩadd', 'Az Zallāq', 'Sanābis', 'Sār'], 'BI': ['Bujumbura', 'Gitega', 'Ngozi', 'Mpanda', 'Rumonge', 'Cibitoke', 'Kayanza', 'Cendajuru', 'Bubanza', 'Vyanda', 'Zanandore', 'Gatumba'], 'BJ': ['Cotonou', 'Abomey-Calavi', 'Porto-Novo', 'Parakou', 'Godomè', 'Abomey', 'Djougou', 'Bohicon', 'Ekpé', 'Nikki', 'Malanville', 'Kandi'], 'BL': ['Gustavia', 'Saint-Jean', 'Lorient', 'Colombier'], 'BM': ['Pembroke Parish', 'Warwick Parish', 'Sandys Parish', 'Devonshire Parish', 'Southampton Parish', 'Hamilton Parish', 'Paget Parish', "St George's Parish", "Smith's Parish", 'Hamilton'], 'BN': ['Bandar Seri Begawan', 'Sengkurong', 'Mentiri', 'Kuala Belait', 'Tutong', 'Serasa', 'Liang', 'Perumahan Negara Panchor', 'Telamba', 'Telisai', 'Kota Batu', 'Kampung Tanah Jambu'], 'BO': ['Cochabamba', 'Oruro', 'Sacaba', 'Quillacollo', 'Tarija', 'Potosí', 'Riberalta', 'Montero', 'Viacha', 'Trinidad', 'Yacuiba', 'Tiquipaya'], 'BQ': ['Kralendijk', 'Oranjestad', 'The Bottom'], 'BR': ['Belo Horizonte', 'Salvador', 'Fortaleza', 'Manaus', 'Curitiba', 'Recife', 'Goiânia', 'Belém', 'Porto Alegre', 'Guarulhos', 'Maceió', 'Campinas'], 'BS': ['Nassau', 'Lucaya', 'Freeport', 'Killarney', 'West End', 'Cooper’s Town', 'San Andros', 'George Town', 'Marsh Harbour', 'High Rock', 'Clarence Town', 'Spanish Wells'], 'BW': ['Gaborone', 'Francistown', 'Mogoditshane', 'Maun', 'Molepolole', 'Serowe', 'Tlokweng', 'Palapye', 'Mochudi', 'Mahalapye', 'Kanye', 'Selebi-Phikwe'], 'BY': ['Minsk', "Homyel'", 'Hrodna', 'Vitebsk', 'Mahilyow', 'Brest', 'Bobruysk', 'Baranovichi', 'Barysaw', 'Pinsk', 'Mazyr', 'Lida'], 'BZ': ['Belize City', 'San Ignacio', 'San Pedro', 'Orange Walk', 'Belmopan', 'Dangriga', 'Corozal', 'Santa Elena', 'Ladyville', 'Benque Viejo el Carmen', 'Bella Vista', 'Trial Farm'], 'CA': ['Montréal', 'Calgary', 'Edmonton', 'Winnipeg', 'Mississauga', 'Brampton', 'Hamilton', 'Surrey', 'Québec', 'Halifax', 'Laval', 'London'], 'CD': ['Kinshasa', 'Lubumbashi', 'Mbuji-Mayi', 'Kisangani', 'Kananga', 'Bukavu', 'Kolwezi', 'Likasi', 'Tshikapa', 'Kikwit', 'Masina', 'Mbandaka'], 'CF': ['Bangui', 'Bimbo', 'Bégoua', 'Carnot', 'Berbérati', 'Bambari', 'Bouar', 'Bossangoa', 'Kaga-Bandoro', 'Bangassou', 'Paoua', 'Bria'], 'CG': ['Brazzaville', 'Pointe-Noire', 'Dolisie', 'Nkayi', 'Kayes', 'Impfondo', 'Ouesso', 'Owando', 'Sibiti', 'Loutété', 'Bouansa', 'Gamboma'], 'CH': ['Zürich', 'Geneva', 'Basel', 'Lausanne', 'Bern', 'Winterthur', 'Luzern', 'Sankt Gallen', 'Lugano', 'Biel/Bienne', 'Zürich (Kreis 11)', 'Zürich (Kreis 3)'], 'CI': ['Abidjan', 'Abobo', 'Bouaké', 'Korhogo', 'Daloa', 'Koumassi', 'San-Pédro', 'Gagnoa', 'Yamoussoukro', 'Sinfra', 'Man', 'Marcory'], 'CK': ['Avarua', 'Arutanga', 'Amuri', 'Muri'], 'CL': ['Puente Alto', 'Maipú', 'Antofagasta', 'Viña del Mar', 'Ñuñoa', 'San Bernardo', 'Puerto Montt', 'Arica', 'Peñalolén', 'Temuco', 'Rancagua', 'Quilicura'], 'CM': ['Douala', 'Yaoundé', 'Bamenda', 'Bafoussam', 'Maroua', 'Ngaoundéré', 'Kumba', 'Nkongsamba', 'Buea', 'Kousséri', 'Bertoua', 'Limbe'], 'CN': ['Chongqing', 'Chengdu', 'Beijing', 'Guangzhou', 'Shenzhen', 'Tianjin', 'Wuhan', 'Xi’an', 'Hangzhou', 'Harbin', 'Dongguan', 'Hefei'], 'CO': ['Barranquilla', 'Kennedy', 'Cartagena', 'Cúcuta', 'Soacha', 'Bucaramanga', 'Ibagué', 'Santa Marta', 'Montería', 'Valledupar', 'Pereira', 'Manizales'], 'CR': ['San José', 'Limón', 'San Francisco', 'Alajuela', 'Liberia', 'Paraíso', 'Puntarenas', 'San Isidro', 'Curridabat', 'San Vicente', 'San Vicente de Moravia', 'Purral'], 'CU': ['Havana', 'Camagüey', 'Holguín', 'Guantánamo', 'Santa Clara', 'Almendares', 'Diez de Octubre', 'Arroyo Naranjo', 'Mantilla', 'Las Tunas', 'Bayamo', 'Boyeros'], 'CV': ['Praia', 'Mindelo', 'Espargos', 'Assomada', 'Tarrafal', 'Palmarejo', 'Porto Novo', 'Sal Rei', 'Achada Santo Antonio', 'São Filipe', 'Pedra Badejo', 'Santa Cruz'], 'CW': ['Willemstad', 'Bandariba', 'Bandabou', 'St. Michiel', 'Santa Rosa', 'Sint Michiel Liber'], 'CY': ['Nicosia', 'Limassol', 'Larnaca', 'Stróvolos', 'Famagusta', 'Káto Lakatámeia', 'Paphos', 'Kyrenia', 'Mórfou', 'Káto Polemídia', 'Aradíppou', 'Aglantziá'], 'CZ': ['Prague', 'Pilsen', 'Liberec', 'Olomouc', 'České Budějovice', 'Hradec Králové', 'Ústí nad Labem', 'Pardubice', 'Brno střed', 'Havířov', 'Zlín', 'Kladno'], 'DE': ['Hamburg', 'Köln', 'Frankfurt am Main', 'Düsseldorf', 'Stuttgart', 'Essen', 'Dortmund', 'Dresden', 'Bremen', 'Nuremberg', 'Hannover', 'Leipzig'], 'DJ': ['Djibouti', 'Balbala', 'Ali Sabih', 'Dikhil', 'Tadjoura', 'Arta', 'Obock', '‘As ‘Êla', 'Damêrdjôg'], 'DK': ['Copenhagen', 'Århus', 'Odense', 'Aalborg', 'Frederiksberg', 'Esbjerg', 'Randers', 'Kolding', 'Horsens', 'Vejle', 'Hvidovre', 'Avedøre'], 'DM': ['Roseau', 'Portsmouth', 'Marigot', 'Berekua', 'Saint Joseph', 'Wesley', 'Soufrière', 'Pointe Michel', 'Colihaut', 'Rosalie', 'Pont Cassé'], 'DO': ['Santo Domingo', 'Santiago de los Caballeros', 'Santo Domingo Oeste', 'Santo Domingo Este', 'San Pedro de Macorís', 'La Romana', 'Bella Vista', 'San Cristóbal', 'Puerto Plata', 'San Francisco de Macorís', 'Salvaleón de Higüey', 'La Vega'], 'DZ': ['Algiers', 'Oran', 'Constantine', 'Annaba', 'Blida', 'Batna', 'Bab Ezzouar', 'Djelfa', 'Sétif', 'Sidi Bel Abbes', 'Biskra', 'Tébessa'], 'EC': ['Quito', 'Guayaquil', 'Cuenca', 'Santo Domingo de los Colorados', 'Ambato', 'Portoviejo', 'Eloy Alfaro', 'Machala', 'Loja', 'Manta', 'Riobamba', 'Ibarra'], 'EE': ['Tallinn', 'Lasnamäe', 'Tartu', 'Mustamäe', 'Kesklinn', 'Põhja-Tallinn', 'Narva', 'Haabersti', 'Pärnu', 'Nõmme', 'Kohtla-Järve', 'Kristiine'], 'EG': ['Cairo', 'Alexandria', 'Giza', 'Shubrā al Khaymah', 'Port Said', 'Suez', 'Madīnat an Naşr', 'Al Mansurah', 'Al Maḩallah al Kubrá', 'Tanta', 'Assiut', 'Al Fayyum'], 'EH': ['Laayoune', 'Dakhla', 'Boujdour', 'El Marsa', 'Meharrize', 'Tichla', 'El Aargub'], 'ER': ['Asmara', 'Keren', 'Himora', 'Af’abet', 'Massawa', 'Assab', 'Mendefera', 'Barentu', 'Adi Keyh', 'Edd', 'Dek’emhāre', 'Ak’ordat'], 'ES': ['Eixample', 'Gasteiz / Vitoria', "L'Hospitalet de Llobregat", 'Latina', 'Carabanchel', 'Puente de Vallecas', 'Fuencarral', 'Sant Martí', 'Ciudad Lineal', 'Fuencarral-El Pardo', 'Terrassa', 'Badalona'], 'ET': ['Addis Ababa', 'Jijiga', 'Gonder', "Mek'ele", 'Nazrēt', 'Warder', 'Awasa', 'Bahir Dar', 'Dire Dawa', 'Dessie', 'Jimma', 'Shashamane'], 'FI': ['Espoo', 'Vantaa', 'Oulu', 'East Helsinki', 'Jyväskylä', 'Kuopio', 'Lahti', 'Pori', 'Joensuu', 'Kouvola', 'Lappeenranta', 'Vaasa'], 'FJ': ['Nasinu', 'Suva', 'Lautoka', 'Nadi', 'Labasa', 'Lami', 'Sigatoka', 'Ba', 'Tavua', 'Levuka', 'Savusavu', 'Vaileka'], 'FK': ['Stanley', 'Goose Green', 'Port Howard', 'Fox Bay'], 'FM': ['Weno', 'Tofol', 'Colonia', 'Palikir', 'Kolonia', 'Kolonia Town'], 'FO': ['Tórshavn', 'Klaksvík', 'Fuglafjørður', 'Miðvágur', 'Tvøroyri', 'Sandur'], 'FR': ['Marseille', 'Toulouse', 'Nice', 'Nantes', 'Marne La Vallée', 'Strasbourg', 'Bordeaux', 'Montpellier', 'Lille', 'Paris 15 Vaugirard', 'Rennes', 'Reims'], 'GA': ['Libreville', 'Port-Gentil', 'Franceville', 'Owendo', 'Oyem', 'Moanda', 'Ntoum', 'Lambaréné', 'Mouila', 'Akanda', 'Tchibanga', 'Bitam'], 'GB': ['London', 'Birmingham', 'Glasgow', 'Sheffield', 'Leeds', 'Edinburgh', 'Liverpool', 'Bristol', 'Cardiff', 'Leicester', 'Bradford', 'Belfast'], 'GD': ["Saint George's", 'Gouyave', 'Grenville', 'Victoria', 'Saint David’s', 'Sauteurs', 'Hillsborough'], 'GE': ['Tbilisi', 'Batumi', 'Kutaisi', 'Rustavi', 'Sokhumi', 'Gori', 'Poti', 'Zugdidi', 'Ts’khinvali', 'Stantsiya Novyy Afon', 'Marneuli', 'Khashuri'], 'GF': ['Cayenne', 'Matoury', 'Saint-Laurent-du-Maroni', 'Kourou', 'Rémire-Montjoly', 'Apatou', 'Grand-Santi', 'Macouria', 'Maripasoula', 'Mana'], 'GG': ['Saint Peter Port', 'Vale Parish', 'Saint Sampson', 'Saint Pierre du Bois Parish', 'Forest Parish', 'Castel', 'Saint Andrew', 'Saint Saviour', 'St Anne', 'St Martin', 'Torteval'], 'GH': ['Kumasi', 'Accra', 'Tamale', 'Takoradi', 'Sekondi', 'Cape Coast', 'Atsiaman', 'Ashaiman', 'Obuase', 'Tema', 'Koforidua', 'Teshi Old Town'], 'GI': ['Gibraltar', 'Reclamation Areas', 'South District'], 'GL': ['Nuuk', 'Sisimiut', 'Ilulissat', 'Qaqortoq', 'Aasiaat'], 'GM': ['Serekunda', 'Brikama', 'Bununka Kunda', 'Sukuta', 'Talinding', 'Faji Kunda', 'Bakau', 'Banjul', 'Nema Kunku', 'Farafenni', 'Bakau New Town', 'Busumbala'], 'GN': ['Conakry', 'Camayenne', 'Nzérékoré', 'Kankan', 'Manéah', 'Dixinn', 'Dubréka', 'Kindia', 'Siguiri', 'Kamsar', 'Kissidougou', 'Labé'], 'GP': ['Les Abymes', 'Baie-Mahault', 'Le Gosier', 'Petit-Bourg', 'Sainte-Anne', 'Le Moule', 'Sainte-Rose', 'Capesterre-Belle-Eau', 'Pointe-à-Pitre', 'Lamentin', 'Saint-François', 'Basse-Terre'], 'GQ': ['Bata', 'Malabo', 'Ebebiyin', 'Añisoc', 'Aconibe', 'Luba', 'Evinayong', 'Rebola', 'Abaamang', 'Mongomo', 'Aual', 'Mikomeseng'], 'GR': ['Athens', 'Thessaloníki', 'Pátra', 'Piraeus', 'Lárisa', 'Peristéri', 'Irákleion', 'Kallithéa', 'Acharnés', 'Kalamariá', 'Níkaia', 'Glyfáda'], 'GT': ['Guatemala City', 'Villa Nueva', 'Mixco', 'Cobán', 'Quetzaltenango', 'Jalapa', 'Escuintla', 'Villa Canales', 'Jutiapa', 'Chichicastenango', 'San Juan Sacatepéquez', 'Petapa'], 'GU': ['Dededo Village', 'Yigo Village', 'Tamuning', 'Tamuning-Tumon-Harmon Village', 'Mangilao Village', 'Barrigada Village', 'Santa Rita Village', 'Mongmong-Toto-Maite Village', 'Chalan Pago-Ordot Village', 'Yona Village', 'Apotgan', 'Agana Heights Village'], 'GW': ['Bissau', 'Bairro Militar', 'Gabú', 'Contumo', 'Reino de Bandim', 'Missira', 'Bafatá', 'Reino de Antula', 'Quelele', 'Plaque', 'Luanda', 'Sintra-Nema'], 'GY': ['Georgetown', 'Linden', 'New Amsterdam', 'Anna Regina', 'Corriverton', 'Bartica', 'Tuschen', 'Rose Hall', 'Mabaruma', 'Skeldon', 'Rosignol', 'Mahdia'], 'HN': ['Tegucigalpa', 'San Pedro Sula', 'Danlí', 'La Ceiba', 'Puerto Cortez', 'Catacamas', 'Choloma', 'Siguatepeque', 'Olanchito', 'Tocoa', 'El Progreso', 'Santa Cruz de Yojoa'], 'HR': ['Zagreb', 'Split', 'Rijeka', 'Osijek', 'Zadar', 'Sesvete', 'Pula', 'Slavonski Brod', 'Karlovac', 'Centar', 'Varaždin', 'Šibenik'], 'HT': ['Port-au-Prince', 'Carrefour', 'Delmas', 'Pétionville', 'Port-de-Paix', 'Saint-Marc', 'Cité Soleil', 'Croix-des-Bouquets', 'Dessalines', 'Jacmel', 'Cap-Haïtien', 'Léogâne'], 'HU': ['Pest', 'Buda', 'Szeged', 'Miskolc', 'Pécs', 'Budapest XI. kerület', 'Zugló', 'Győr', 'Budapest III. kerület', 'Nyíregyháza', 'Budapest XIII. kerület', 'Kecskemét'], 'ID': ['Jakarta', 'Bekasi', 'Medan', 'Depok', 'Tangerang', 'Palembang', 'Semarang', 'Makassar', 'South Tangerang', 'Batam', 'Jepara', 'Pekanbaru'], 'IE': ['South Dublin', 'Limerick', 'Tallaght', 'Waterford', 'Drogheda', 'Dundalk', 'Swords', 'Navan', 'Bray', 'Dún Laoghaire', 'Ennis', 'Carlow'], 'IL': ['Jerusalem', 'West Jerusalem', 'Haifa', 'Rishon LeTsiyyon', 'Petaẖ Tiqva', 'Netanya', 'Ashdod', 'Bnei Brak', 'H̱olon', 'Beersheba', 'Ramat Gan', 'Reẖovot'], 'IM': ['Douglas', 'Ramsey', 'Peel', 'Port Erin', 'Castletown', 'Laxey', 'Andreas', 'Ballabeg', 'Ballasalla', 'Ballaugh', 'Bride', 'Crosby'], 'IN': ['Mumbai', 'Delhi', 'Bengaluru', 'Hyderabad', 'Ahmedabad', 'Chennai', 'Kolkata', 'Surat', 'Pune', 'Jaipur', 'Kanpur', 'Navi Mumbai'], 'IQ': ['Baghdad', 'Al Mawşil al Jadīdah', 'Mosul', 'Erbil', 'Basrah', 'Karbala', 'Sadr City', 'Kirkuk', 'Abū Ghurayb', 'Sulaymaniyah', 'Nasiriyah', 'Najaf'], 'IR': ['Tehran', 'Mashhad', 'Isfahan', 'Karaj', 'Tabriz', 'Shiraz', 'Qom', 'Ahvaz', 'Kermanshah', 'Rasht', 'Kerman', 'Orūmīyeh'], 'IS': ['Reykjavík', 'Kópavogur', 'Hafnarfjörður', 'Reykjanesbær', 'Keflavík', 'Mosfellsbær', 'Garðabær', 'Selfoss', 'Akranes', 'Ísafjörður', 'Sauðárkrókur', 'Egilsstaðir'], 'IT': ['Rome', 'Naples', 'Turin', 'Palermo', 'Genoa', 'Bologna', 'Florence', 'Bari', 'Catania', 'Verona', 'Messina', 'Trieste'], 'JE': ['Saint Helier', 'St Lawrence', 'Le Hocq'], 'JM': ['Kingston', 'New Kingston', 'Spanish Town', 'Portmore', 'Montego Bay', 'Mandeville', 'May Pen', 'Ocho Rios', 'Old Harbour', 'Linstead', 'Half Way Tree', 'Barrett Town'], 'JO': ['Amman', 'Zarqa', 'Irbid', 'Russeifa', 'Ḩayy Khildā', 'Khuraybat as Sūq', 'Wādī as Sīr', 'Ar Ramthā', 'Ṣuwayliḥ', '‘Ajlūn', 'As Salţ', 'Aqaba'], 'JP': ['Kawasaki', 'Saitama', 'Chiba', 'Setagaya', 'Niigata', 'Ōta', 'Aihara', 'Edogawe', 'Adachi', 'Shizuoka', 'Honchō', 'Kawaguchi'], 'KE': ['Nairobi', 'Kakamega', 'Mombasa', 'Nakuru', 'Ruiru', 'Eldoret', 'Kisumu', 'Kikuyu', 'Thika', 'Naivasha', 'Karuri', 'Matuga'], 'KG': ['Bishkek', 'Osh', 'Manas', 'Karakol', 'Tokmok', 'Uzgen', 'Kara-Balta', 'Balykchy', 'Naryn', 'Bazar-Korgon', 'Talas', 'Razzakov'], 'KH': ['Phnom Penh', 'Takeo', 'Siem Reap', 'Battambang', 'Paoy Paet', 'Dangkao', 'Kampong Chhnang', 'Sihanoukville', 'Preaek Prasab', 'Kampong Cham', 'Anlong Veaeng', 'Pursat'], 'KI': ['Tarawa', 'Betio Village', 'Bikenibeu Village'], 'KM': ['Moroni', 'Moutsamoudou', 'Fomboni', 'Tsimbeo', 'Domoni', 'Mirontsi', 'Adda-Douéni', 'Ouani', 'Nkourani', 'Sima', 'Koni-Djodjo', 'Moya'], 'KN': ['Basseterre', 'Sandy Point Town', 'Fig Tree', 'Market Shop', 'Saint Paul’s', 'Middle Island', 'Nicola Town', 'Trinity', 'Charlestown', 'Cayon', 'Dieppe Bay Town', 'Monkey Hill'], 'KP': ['Pyongyang', 'Hamhŭng', 'Namp’o', 'Sunch’ŏn', 'Hŭngnam', 'Kaesŏng', 'Wŏnsan', 'Chongjin', 'Man’gyŏngdae-ri', 'Kaech’ŏn', 'Sariwŏn-si', 'Sinŭiju'], 'KR': ['Seoul', 'Daegu', 'Daejeon', 'Gwangju', 'Suwon', 'Ulsan', 'Goyang-si', 'Changwon', 'Seongnam-si', 'Cheongju-si', 'Bucheon-si', 'Cheonan'], 'KW': ['Al Aḩmadī', 'Ḩawallī', 'As Sālimīyah', 'Şabāḩ as Sālim', 'Al Farwānīyah', 'Al Faḩāḩīl', 'Kuwait City', 'Ar Rumaythīyah', 'Ar Riqqah', 'Salwá', 'Al Manqaf', 'Ar Rābiyah'], 'KY': ['George Town', 'West Bay', 'Bodden Town', 'Channel Land', 'Midland Acres', 'Further Ground', 'The Mountain', 'North Sound Estates', 'Breakers', 'Frank Sound', 'Whitehall Estates', 'North Ward'], 'KZ': ['Almaty', 'Astana', 'Shymkent', 'Aktobe', 'Karagandy', 'Taraz', 'Kyzylorda', 'Oral', 'Pavlodar', 'Ust-Kamenogorsk', 'Semey', 'Atyrau'], 'LA': ['Vientiane', 'Savannakhet', 'Thakhèk', 'Pakse', 'Ban Khoan', 'Xam Nua', 'Luang Prabang', 'Muang Phônsavan', 'Ban Xénô', 'Muang Xay', 'Vang Vieng', 'Muang Sing'], 'LB': ['Beirut', 'Ra’s Bayrūt', 'Tripoli', 'Sidon', 'Tyre', 'Aley', 'Nabatîyé et Tahta', 'Habboûch', 'Jounieh', 'Zahlé', 'Aarsâl', 'Ghazieh'], 'LC': ['Gros Islet', 'Castries', 'Bisee', 'Dennery', 'Laborie', 'Choiseul', 'Vieux Fort', 'Micoud', 'Soufrière', 'Anse La Raye'], 'LI': ['Schaan', 'Triesen', 'Vaduz', 'Balzers', 'Eschen', 'Mauren', 'Triesenberg', 'Ruggell', 'Gamprin', 'Schellenberg', 'Planken'], 'LK': ['Colombo', 'Dehiwala-Mount Lavinia', 'Maharagama', 'Jaffna', 'Moratuwa', 'Negombo', 'Pita Kotte', 'Sri Jayewardenepura Kotte', 'Kandy', 'Trincomalee', 'Kalmunai', 'Galle'], 'LR': ['Monrovia', 'Gbarnga', 'Buchanan', 'Ganta', 'Kakata', 'Zwedru', 'Harbel', 'Harper', 'Pleebo City', 'Foya Kamara', 'New Yekepa', 'Voinjama'], 'LS': ['Maseru', 'Maputsoe', "Mohale's Hoek", 'Mafeteng', 'Hlotse', 'Butha-Buthe', 'Mabote', 'Quthing', 'Teyateyaneng', 'Qacha’s Nek', 'Thaba-Tseka', 'Mokhotlong'], 'LT': ['Vilnius', 'Kaunas', 'Klaipėda', 'Šiauliai', 'Panevėžys', 'Dainava (Kaunas)', 'Alytus', 'Šilainiai', 'Eiguliai', 'Antakalnis', 'Fabijoniškės', 'Naujoji Vilnia'], 'LU': ['Luxembourg', 'Esch-sur-Alzette', 'Dudelange', 'Bonnevoie-Sud', 'Belair', 'Limpertsberg', 'Gare', 'Kirchberg', 'Gasperich', 'Belvaux', 'Schifflange', 'Walferdange'], 'LV': ['Riga', 'Daugavpils', 'Liepāja', 'Jelgava', 'Jūrmala', 'Ventspils', 'Rēzekne', 'Valmiera', 'Ogre', 'Jēkabpils', 'Mārupe', 'Salaspils'], 'LY': ['Tripoli', 'Benghazi', 'Misratah', 'Zliten', 'Al Khums', 'Az Zāwīyah', 'Zawiya', 'Janzūr', 'Sabha', 'Tobruk', 'Ajdabiya', 'Al Ajaylat'], 'MA': ['Fes', 'Tangier', 'Marrakesh', 'Salé', 'Agadir', 'Meknes', 'Oujda', 'Kenitra', 'Tétouan', 'Al Hoceïma', 'Temara', 'Safi'], 'MC': ['Monaco', 'Monte-Carlo', 'La Condamine', 'La Rousse', 'Jardin Exotique'], 'MD': ['Chisinau', 'Tiraspol', 'Bălţi', 'Bender', 'Rîbniţa', 'Cahul', 'Ungheni', 'Soroca', 'Durleşti', 'Orhei', 'Dubăsari', 'Comrat'], 'ME': ['Podgorica', 'Nikšić', 'Herceg Novi', 'Pljevlja', 'Budva', 'Bar', 'Bijelo Polje', 'Cetinje', 'Berane', 'Ulcinj', 'Rožaje', 'Tivat'], 'MF': ['Grand-Case', 'Concordia', 'Marigot'], 'MG': ['Antananarivo', 'Toamasina', 'Antsirabe', 'Mahajanga', 'Fianarantsoa', 'Toliara', 'Antsiranana', 'Sambava', 'Imerintsiatosika', 'Antalaha', 'Tôlanaro', 'Antanifotsy'], 'MH': ['Majuro', 'Dalap-Uliga-Dorrit', 'Ebaye', 'Arno', 'Jabor', 'Wotje', 'Mili', 'Namdrik', 'Ebon', 'Kili', 'Likiep', 'Ailuk'], 'MK': ['Skopje', 'Kumanovo', 'Prilep', 'Bitola', 'Čair', 'Tetovo', 'Kisela Voda', 'Veles', 'Gostivar', 'Shtip', 'Centar Župa', 'Ohrid'], 'ML': ['Bamako', 'Sikasso', 'Koutiala', 'Ségou', 'Kayes', 'Mopti', 'Kalaban-Koro', 'Gao', 'Kati', 'San', 'Bougouni', 'Timbuktu'], 'MM': ['Yangon', 'Mandalay', 'Nay Pyi Taw', 'Hlaingthaya', 'Mawlamyine', 'Kalemyo', 'Insein', 'Bago', 'Amarapura', 'Pathein', 'Yawnghwe', 'Monywa'], 'MN': ['Ulan Bator', 'Erdenet', 'Darhan', 'Choibalsan', 'Nalayh', 'Mörön', 'Bayanhongor', 'Ulaangom', 'Khovd', 'Arvayheer', 'Ölgii', 'Bogd'], 'MP': ['Saipan', 'San Jose Village'], 'MQ': ['Fort-de-France', 'Le Lamentin', 'Le Robert', 'Sainte-Marie', 'Le François', 'Ducos', 'Saint-Joseph', 'La Trinité', 'Rivière-Pilote', 'Le Gros-Morne', 'Sainte-Luce', 'Saint-Esprit'], 'MR': ['Nouakchott', 'Nouadhibou', 'Kiffa', 'Dar Naim', 'Néma', 'Mbera', 'Ksar', 'Kaédi', 'Zouérat', 'Tevragh Zeina', 'Bougadoum', 'Sélibaby'], 'MS': ['Brades', 'Plymouth', 'Saint Peters'], 'MT': ['San Pawl il-Baħar', 'Birkirkara', 'Mosta', 'Sliema', 'Qormi', 'Żabbar', 'Naxxar', 'San Ġwann', 'Swieqi', 'San Ġiljan', 'Imsida', 'Birżebbuġa'], 'MU': ['Port Louis', 'Vacoas', 'Beau Bassin-Rose Hill', 'Curepipe', 'Quatre Bornes', 'Triolet', 'Goodlands', 'Bel Air Rivière Sèche', 'Bambous', 'Centre de Flacq', 'Mahébourg', 'Saint Pierre'], 'MV': ['Male', 'Fuvahmulah', 'Hithadhoo', 'Kulhudhuffushi', 'Thinadhoo', 'Naifaru', 'Dhihdhoo', 'Viligili', 'Funadhoo', 'Eydhafushi', 'Mahibadhoo', 'Fonadhoo'], 'MW': ['Lilongwe', 'Blantyre', 'Mzuzu', 'Zomba', 'Karonga', 'Kasungu', 'Mangochi', 'Salima', 'Liwonde', 'Balaka', 'Dedza', 'Nkhotakota'], 'MX': ['Mexico City', 'Tijuana', 'Iztapalapa', 'Puebla', 'Ecatepec de Morelos', 'Santiago de Querétaro', 'León de los Aldama', 'Ciudad Juárez', 'Zapopan', 'Mérida', 'Gustavo Adolfo Madero', 'Ciudad Nezahualcoyotl'], 'MY': ['Kuala Lumpur', 'Johor Bahru', 'Kampung Baru Subang', 'Petaling Jaya', 'Ipoh', 'Shah Alam', 'Subang Jaya', 'Bukit Rahman Putra', 'Pelentong', 'Malacca', 'Iskandar Puteri', 'Kota Bharu'], 'MZ': ['Maputo', 'Matola', 'Nampula', 'Beira', 'Chimoio', 'Tete', 'Quelimane', 'Lichinga', 'Nacala', 'Pemba', 'Mocuba', 'Gurúè'], 'NA': ['Windhoek', 'Rundu', 'Walvis Bay', 'Swakopmund', 'Oshakati', 'Rehoboth', 'Katima Mulilo', 'Otjiwarongo', 'Ondangwa', 'Okahandja', 'Grootfontein', 'Ongwediva'], 'NC': ['Nouméa', 'Mont-Dore', 'Dumbéa', 'Païta', 'Wé', 'Vallée des Colons', 'Tadine', 'Magenta', 'Rivière-Salée', 'Bourail', 'Poindimié', 'Koné'], 'NE': ['Niamey', 'Maradi', 'Zinder', 'Tahoua', 'Agadez', 'Arlit', 'Alaghsas', 'Birni N Konni', 'Dosso', 'Gaya', 'Tessaoua', 'Diffa'], 'NF': ['Kingston', 'Burnt Pine'], 'NG': ['Ibadan', 'Abuja', 'Port Harcourt', 'Kaduna', 'Benin City', 'Onitsha', 'Aba', 'Maiduguri', 'Ilorin', 'Jos', 'Sokoto', 'Zaria'], 'NI': ['Managua', 'León', 'Masaya', 'Chinandega', 'Matagalpa', 'Estelí', 'Granada', 'Mateare', 'Jinotega', 'El Viejo', 'Nueva Guinea', 'Ciudad Sandino'], 'NL': ['Rotterdam', 'The Hague', 'Utrecht', 'Groningen', 'Eindhoven', 'Tilburg', 'Breda', 'Nijmegen', 'Almere Stad', 'Haarlem', 'Arnhem', "'s-Hertogenbosch"], 'NO': ['Stavanger', 'Kristiansand', 'Drammen', 'Lillestrøm', 'Sandnes', 'Fredrikstad', 'Sandefjord', 'Asker', 'Sarpsborg', 'Tønsberg', 'Ålesund', 'Skien'], 'NP': ['Kathmandu', 'Pokhara', 'Bharatpur', 'Pātan', 'Birgañj', 'Biratnagar', 'Dhangaḍhi̇̄', 'Hetauda', 'Janakpur', 'Butwāl', 'Dharān', 'Nepalgunj'], 'NR': ['Yangor', 'Yaren', 'Baiti', 'Anabar', 'Anibare', 'Uaboe', 'Ijuw'], 'NU': ['Alofi', 'Hakupu', 'Avatele', 'Mutalau', 'Tuapa'], 'NZ': ['Manukau City', 'North Shore', 'Hamilton', 'Tauranga', 'Dunedin', 'Lower Hutt', 'Palmerston North', 'New Plymouth', 'Hastings', 'Napier', 'Rotorua', 'Porirua'], 'OM': ['Muscat', 'Seeb', 'Bawshar', '‘Ibrī', 'Şalālah', 'Şaḩam', 'Rustaq', 'Sohar', 'As Suwayq', 'Barkā’', 'Samā’il', 'Al Buraymī'], 'PA': ['Panama City', 'San Miguelito', 'Juan Díaz', 'David', 'Colón', 'Arraiján', 'Las Cumbres', 'La Chorrera', 'Pedregal', 'Tocumen', 'Santiago de Veraguas', 'Parque Lefevre'], 'PE': ['Callao', 'Trujillo', 'Piura', 'Chiclayo', 'Huancayo', 'Iquitos', 'Pucallpa', 'Chimbote', 'Tacna', 'Ica', 'Santiago de Surco', 'Juliaca'], 'PF': ['Faaa', 'Papeete', 'Punaauia', 'Pirae', 'Mahina', 'Paea', 'Papao', 'Arue', 'Vaitoare', 'Afaahiti', 'Uturoa', 'Taiohae'], 'PG': ['Port Moresby', 'Lae', 'Arawa', 'Mount Hagen', 'Popondetta', 'Madang', 'Kokopo', 'Mendi', 'Kimbe', 'Goroka', 'Wewak', 'Bulolo'], 'PH': ['Quezon City', 'Caloocan', 'Taguig', 'Budta', 'Malingao', 'Zamboanga', 'Cebu City', 'Antipolo', 'Pasig City', 'Cagayan de Oro', 'Valenzuela', 'General Santos'], 'PK': ['Lahore', 'Karachi', 'Peshawar', 'Faisalabad', 'Rawalpindi', 'Gujranwala', 'Multan', 'Hyderabad', 'Quetta', 'Bannu', 'Sargodha', 'Sialkot'], 'PL': ['Warsaw', 'Kraków', 'Wrocław', 'Łódź', 'Poznań', 'Szczecin', 'Lublin', 'Bydgoszcz', 'Białystok', 'Katowice', 'Gdynia', 'Częstochowa'], 'PM': ['Saint-Pierre', 'Miquelon'], 'PR': ['San Juan', 'Bayamón', 'Carolina', 'Ponce', 'Arecibo', 'Caguas', 'Guaynabo', 'Trujillo Alto', 'Mayagüez', 'Fajardo', 'Levittown', 'Vega Baja'], 'PS': ['East Jerusalem', 'Gaza', 'Khān Yūnis', 'Jabālyā', 'Hebron', 'Nablus', 'Rafaḩ', 'Dayr al Balaḩ', 'Bayt Lāhyā', 'Battir', 'Ţūlkarm', 'Ramallah'], 'PT': ['Lisbon', 'Porto', 'Braga', 'Amadora', 'Leiria', 'Setúbal', 'Funchal', 'Viseu', 'Queluz', 'Cacém', 'Aveiro', 'Vila Nova de Gaia'], 'PW': ['Koror', 'Koror Town', 'Kloulklubed', 'Ulimang', 'Mengellang', 'Ngchesar Hamlet', 'Melekeok Village', 'Ngchemiangel', 'Ngerkeai', 'Ngardmau', 'Angaur State', 'Kayangel'], 'PY': ['Asunción', 'Ciudad del Este', 'San Lorenzo', 'Capiatá', 'Lambaré', 'Fernando de la Mora', 'Limpio', 'Nemby', 'Pedro Juan Caballero', 'Encarnación', 'Mariano Roque Alonso', 'Itauguá'], 'QA': ['Doha', 'Ar Rayyān', 'Lusail', 'Al Maţār al ‘Atīq', 'Al Manşūrah', 'Az̧ Z̧a‘āyin', 'Madīnat Khalīfah', 'An Najmah', 'Al ‘Unayzah', 'Umm Ghuwaylīnah', 'As Sadd', 'Farīj al Amīr'], 'RO': ['Bucharest', 'Sector 3', 'Iaşi', 'Sector 6', 'Constanţa', 'Sector 2', 'Sector 4', 'Cluj-Napoca', 'Sector 5', 'Braşov', 'Timişoara', 'Craiova'], 'RS': ['Belgrade', 'Niš', 'Novi Sad', 'Novi Beograd', 'Zemun', 'Kragujevac', 'Čačak', 'Subotica', 'Leskovac', 'Novi Pazar', 'Kraljevo', 'Zrenjanin'], 'RU': ['Moscow', 'Saint Petersburg', 'Yekaterinburg', 'Nizhniy Novgorod', 'Kazan', 'Chelyabinsk', 'Omsk', 'Samara', 'Rostov-on-Don', 'Ufa', 'Krasnoyarsk', 'Voronezh'], 'RW': ['Kigali', 'Gisenyi', 'Musanze', 'Nyagatare', 'Gitarama', 'Muhanga', 'Butare', 'Kibuye', 'Rwamagana', 'Kibungo', 'Cyangugu', 'Shyorongi'], 'SA': ['Jeddah', 'Riyadh', 'Makkah', 'Madinah', 'Dammam', 'Sulţānah', 'Buraydah', 'Ta’if', 'Tabuk', "Ha'il", 'Najrān', 'Al Kharj'], 'SB': ['Honiara', 'Panatina', 'Nggosi', 'Tandai', "Kola'a", 'Vura', 'Malango', 'Vavaea', 'Noro', 'Gizo', 'Auki', 'Mbumburu'], 'SC': ['Victoria', 'Cascade', 'Perseverance', 'Baie Sainte Anne', 'Anse Boileau', 'Bel Ombre', 'Beau Vallon', 'Anse Royale', 'Port Glaud', 'Takamaka', 'La Passe'], 'SD': ['Khartoum', 'Omdurman', 'Khartoum North', 'Nyala', 'Port Sudan', 'Kassala', 'El Obeid', 'Al Qadarif', 'Kosti', 'Wad Medani', 'El Daein', 'El Fasher'], 'SE': ['Stockholm', 'Gothenburg', 'Uppsala', 'Linköping', 'Örebro', 'Sollentuna', 'Umeå', 'Västerås', 'Södermalm', 'Jönköping', 'Helsingborg', 'Norrköping'], 'SG': ['Singapore', 'Bedok New Town', 'Ulu Bedok', 'Sengkang New Town', 'Tampines Estate', 'Jurong Town', 'Tampines New Town', 'Woodlands', 'Jurong West', 'Yishun New Town', 'Hougang New Town', 'Punggol'], 'SI': ['Ljubljana', 'Maribor', 'Celje', 'Kranj', 'Koper', 'Novo Mesto', 'Velenje', 'Ptuj', 'Trbovlje', 'Kamnik', 'Jesenice', 'Domžale'], 'SJ': ['Longyearbyen', 'Olonkinbyen'], 'SK': ['Bratislava', 'Košice', 'Petržalka', 'Nitra', 'Prešov', 'Žilina', 'Banská Bystrica', 'Trnava', 'Trenčín', 'Martin', 'Poprad', 'Staré Mesto'], 'SL': ['Freetown', 'Kenema', 'Bo', 'Koidu', 'Makeni', 'Waterloo', 'Port Loko', 'Njala', 'Lunsar', 'Goderich', 'Kabala', 'Segbwema'], 'SM': ['Serravalle', 'Dogana', 'Valdragone', 'Borgo Maggiore', 'San Marino', 'Domagnano', 'Fiorentino', 'Acquaviva', 'Faetano', 'Poggio di Chiesanuova', 'Monte Giardino'], 'SN': ['Dakar', 'Pikine', 'Touba', 'Guédiawaye', 'Thiès', 'Kaolack', 'Rufisque', 'Mbour', 'Saint-Louis', 'Thiès Nones', 'Rufisque est', 'Ziguinchor'], 'SO': ['Mogadishu', 'Borama', 'Hargeysa', 'Berbera', 'Kismayo', 'Marka', 'El Dibir', 'Ruqi', 'Baidoa', 'Cabudwaaq', 'Burao', 'Kaambooni'], 'SR': ['Paramaribo', 'Blauwgrond', 'Latour', 'Pontbuiten', 'Rainville', 'Flora', 'Welgelegen', 'Lelydorp', 'Munder Buiten', 'Beekhuizen', 'Weg naar Zee', 'Tammenga'], 'SS': ['Juba', 'Winejok', 'Yei', 'Malakal', 'Wau', 'Kuacjok', 'Pajok', 'Gogrial', 'Yambio', 'Aweil', 'Rumbek', 'Bor'], 'ST': ['São Tomé', 'Neves', 'Água Izé', 'Folha Fede', 'Santo António'], 'SV': ['San Salvador', 'Soyapango', 'San Miguel', 'Santa Ana', 'Mejicanos', 'Santa Tecla', 'Apopa', 'Delgado', 'Sonsonate', 'San Marcos', 'Usulután', 'Cojutepeque'], 'SX': ['Cul de Sac', 'Lower Prince’s Quarter', 'Koolbaai', 'Little Bay', 'Philipsburg'], 'SY': ['Aleppo', 'Damascus', 'Homs', 'Latakia', 'Ar Raqqah', 'Ḩamāh', 'Ţarţūs', 'Al Ḩasakah', 'Deir ez-Zor', 'Al Qāmishlī', 'Al Bāb', 'Idlib'], 'SZ': ['Manzini', 'Mbabane', 'Malkerns', 'Nhlangano', 'Mhlume', 'Hluti', 'Big Bend', 'Siteki', 'Piggs Peak', 'Lobamba'], 'TC': ['Providenciales', 'Cockburn Town'], 'TD': ["N'Djamena", 'Moundou', 'Abéché', 'Sarh', 'Kelo', 'Am Timan', 'Doba', 'Pala', 'Bongor', 'Goz Beida', 'Koumra', 'Mongo'], 'TG': ['Lomé', 'Sokodé', 'Kara', 'Atakpamé', 'Kpalimé', 'Bassar', 'Dapaong', 'Tsévié', 'Aného', 'Mango', 'Anié', 'Notsé'], 'TH': ['Samut Prakan', 'Mueang Nonthaburi', 'Chon Buri', 'Phra Pradaeng', 'Bang Khae', 'Hat Yai', 'Pak Kret', 'Sai Mai', 'Si Racha', 'Latkrabang', 'Watthana', 'Khlong Sam Wa'], 'TJ': ['Dushanbe', 'Isfara', 'Istaravshan', 'Kŭlob', 'Konibodom', 'Khujand', 'Bokhtar', 'Qayroqqum', 'Vahdat', 'Tursunzoda', 'Buston', 'Panjakent'], 'TK': ['Nukunonu', 'Atafu Village', 'Fale old settlement'], 'TL': ['Dili', 'Maliana', 'Suai', 'Likisá', 'Aileu', 'Lospalos', 'Atsabe', 'Maubara', 'Baukau', 'Venilale', 'Ainaro', 'Hatoudo'], 'TM': ['Ashgabat', 'Türkmenabat', 'Daşoguz', 'Mary', 'Türkmenbaşy', 'Balkanabat', 'Bayramaly', 'Tejen', 'Gyzylarbat', 'Magdanly', 'Boldumsaz', 'Abadan'], 'TN': ['Tunis', 'Sfax', 'Sousse', 'Sukrah', 'Kairouan', 'Bizerte', 'Sīdī Ḥusayn', 'Sakiet ed Daier', 'El Mourouj', 'Aryanah', 'Gabès', 'Hammamet'], 'TO': ['Nuku‘alofa', 'Neiafu', 'Pangai', "'Ohonua", 'Hihifo'], 'TR': ['Istanbul', 'Bursa', 'İzmir', 'Gaziantep', 'Diyarbakır', 'Adana', 'Kayseri', 'Konya', 'Antalya', 'Esenyurt', 'Eskişehir', 'Çankaya'], 'TT': ['Chaguanas', 'Mon Repos', 'San Fernando', 'Port of Spain', 'Rio Claro', 'Arima', 'Marabella', 'Diego Martin', 'Laventille', 'Point Fortin', 'Tunapuna', 'Scarborough'], 'TV': ['Funafuti', 'Savave Village', 'Tanrake Village', 'Toga Village', 'Asau Village', 'Kulia Village'], 'TW': ['New Taipei City', 'Taichung', 'Tainan', 'Banqiao', 'Taoyuan', 'Hsinchu', 'Keelung', 'Fengshan', 'Neihu', 'Chiayi City', 'Yongkang', 'Chang-hua'], 'TZ': ['Dar es Salaam', 'Mwanza', 'Dodoma', 'Zanzibar', 'Arusha', 'Mbeya', 'Morogoro', 'Kahama', 'Tanga', 'Geita', 'Tabora', 'Sumbawanga'], 'UA': ['Kharkiv', 'Dnipro', 'Donetsk', 'Lviv', 'Zaporizhzhya', 'Kryvyy Rih', 'Sevastopol', 'Mykolayiv', 'Vinnytsya', 'Saltivka', 'Luhansk', 'Desna'], 'UG': ['Kampala', 'Nansana', 'Kira', 'Bunamwaya', 'Kyengera', 'Kasangati', 'Mbarara', 'Njeru', 'Mukono', 'Gulu', 'Kajansi', 'Katabi'], 'US': ['New York City', 'Brooklyn', 'Chicago', 'Queens', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'Manhattan', 'San Diego', 'The Bronx', 'Dallas'], 'UY': ['Montevideo', 'Salto', 'Maldonado', 'Rivera', 'Paysandú', 'Las Piedras', 'Tacuarembó', 'Melo', 'Artigas', 'Mercedes', 'Durazno', 'Minas'], 'UZ': ['Tashkent', 'Andijon', 'Namangan', 'Samarkand', 'Yunusobod', 'Nukus', 'Fergana', 'Bukhara', 'Qarshi', 'Chilanzar', 'Qo‘qon', 'Marg‘ilon'], 'VA': ['Vatican City'], 'VC': ['Kingstown', 'Calliaqua', 'Georgetown', 'Barrouallie', 'Port Elizabeth', 'Chateaubelair', 'Layou'], 'VE': ['Barquisimeto', 'Ciudad Guayana', 'Barcelona', 'Maturín', 'Maracay', 'Ciudad Bolívar', 'Cumaná', 'Barinas', 'Puerto La Cruz', 'Petare', 'Cabimas', 'Turmero'], 'VG': ['Road Town', 'Spanish Town', 'The Settlement'], 'VI': ['Saint Croix', 'Charlotte Amalie', 'Tutu', 'Cruz Bay'], 'VN': ['Ho Chi Minh City', 'Haiphong', 'Cần Thơ', 'Huế', 'Biên Hòa', 'Thanh Hóa', 'Vinh', 'Thuận An', 'Nha Trang', 'Chợ Lớn', 'Bình Thạnh', 'Thủ Đức'], 'VU': ['Port-Vila', 'Luganville', 'Isangel', 'Sola', 'Lakatoro', 'Saratamata'], 'WF': ['Mata-Utu', 'Leava', 'Alo'], 'WS': ['Apia', 'Palauli', 'Vaitele', 'Asau', 'Mulifanua', 'Afega', 'Leulumoega', 'Safotu', 'Lufilufi', 'Vailoa', 'Samamea', 'Safotulafai'], 'YE': ['Sanaa', 'Aden', 'Taiz', 'Ibb', 'Al Ḩudaydah', 'Mukalla', 'Dhamār', '‘Amrān', 'Sayyān', 'Zabīd', "Sa'dah", 'Bājil'], 'ZA': ['Johannesburg', 'Cape Town', 'Durban', 'Soweto', 'Gqeberha', 'Soshanguve', 'Pietermaritzburg', 'Evaton', 'Benoni', 'Bloemfontein', 'Thembisa', 'East London'], 'ZM': ['Lusaka', 'Kitwe', 'Ndola', 'Chipata', 'Solwezi', 'Kabwe', 'Chingola', 'Luanshya', 'Kasama', 'Livingstone', 'Mansa', 'Mufulira'], 'ZW': ['Harare', 'Bulawayo', 'Chitungwiza', 'Mutare', 'Epworth', 'Gweru', 'Kwekwe', 'Kadoma', 'Ruwa', 'Chinhoyi', 'Masvingo', 'Norton']}
# Recorre `LOCALIDADES_ADICIONALES_POR_PAIS.items()` y asigna cada elemento a `_codigo_localidad, _localidades_adicionales`.
for _codigo_localidad, _localidades_adicionales in LOCALIDADES_ADICIONALES_POR_PAIS.items():
    # Llama a `LOCALIDADES_POR_PAIS.setdefault(_codigo_localidad, []).extend` para añadir varios elementos a una lista.
    LOCALIDADES_POR_PAIS.setdefault(_codigo_localidad, []).extend(_localidades_adicionales)
# Define la constante `TIPOS_CANCER` con una lista con los elementos indicados.
TIPOS_CANCER = ['cáncer de mama', 'cáncer de pulmón', 'cáncer colorrectal', 'cáncer de piel (melanoma)', 'cáncer de piel (no melanoma)', 'cáncer de páncreas', 'cáncer de hígado', 'cáncer de estómago', 'cáncer de esófago', 'cáncer de riñón', 'cáncer de vejiga', 'cáncer de tiroides', 'cáncer de cerebro', 'leucemia', 'linfoma de Hodgkin', 'linfoma no Hodgkin', 'mieloma múltiple', 'cáncer de hueso', 'cáncer de boca', 'cáncer de garganta', 'cáncer de laringe', 'cáncer de nasofaringe', 'cáncer de vesícula biliar', 'cáncer de vías biliares', 'cáncer de intestino delgado', 'cáncer de recto', 'cáncer de ano', 'mesotelioma', 'sarcoma', 'neuroblastoma', 'retinoblastoma', 'tumor carcinoide', 'cáncer de glándulas salivales']
# Define la constante `TIPOS_CANCER_POR_GENERO` con un diccionario con las entradas indicadas.
TIPOS_CANCER_POR_GENERO = {'F': ['cáncer de ovario', 'cáncer de útero', 'cáncer de cuello uterino', 'cáncer de endometrio', 'cáncer de vulva', 'cáncer de vagina'], 'M': ['cáncer de próstata', 'cáncer testicular']}

# Declara la función `determinar_signo_zodiacal` y comienza su definición.
def determinar_signo_zodiacal(fecha_nacimiento):
    """Devuelve el signo zodiacal occidental según el día y el mes."""
    # Guarda en `limites` una lista con los elementos indicados.
    limites = [((1, 20), 'Acuario'), ((2, 19), 'Piscis'), ((3, 21), 'Aries'), ((4, 20), 'Tauro'), ((5, 21), 'Géminis'), ((6, 21), 'Cáncer'), ((7, 23), 'Leo'), ((8, 23), 'Virgo'), ((9, 23), 'Libra'), ((10, 23), 'Escorpio'), ((11, 22), 'Sagitario'), ((12, 22), 'Capricornio')]
    # Guarda en `fecha` una tupla con los elementos indicados.
    fecha = (fecha_nacimiento.month, fecha_nacimiento.day)
    # Recorre `reversed(limites)` y asigna cada elemento a `(mes_inicio, dia_inicio), signo`.
    for (mes_inicio, dia_inicio), signo in reversed(limites):
        # Evalúa `fecha >= (mes_inicio, dia_inicio)` y ejecuta el bloque si resulta verdadero.
        if fecha >= (mes_inicio, dia_inicio):
            # Devuelve `signo` como resultado de la función.
            return signo
    # Devuelve `'Capricornio'` como resultado de la función.
    return 'Capricornio'

# Define la constante `PROBABILIDAD_EDEN` con el resultado de la operación `2 / 666 / 12345678910`.
PROBABILIDAD_EDEN = 2 / 666 / 12345678910
# Define la constante `PROBABILIDAD_HEREDAR_EDEN` con el valor fijo `0.88`.
PROBABILIDAD_HEREDAR_EDEN = 0.88
# Define la constante `PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR` con el valor fijo `0.1`.
PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR = 0.10
# "Cabrón, no me copies el código original de ©IzanDragoMorato"


# Declara la función `_determinar_localidad_aleatoria` y comienza su definición.
def _determinar_localidad_aleatoria(pais, tirada=None, desplazamiento=0.0):
    """Escoge una localidad normal y conserva las probabilidades especiales previas."""
    # Guarda en `probabilidad_atlantis` el valor fijo `1e-14`.
    probabilidad_atlantis = 1e-14
    # Guarda en `probabilidad_espacio` el valor fijo `1e-07`.
    probabilidad_espacio = 1e-07
    # Guarda en `tirada_lugar_especial` el resultado de `random.random() if tirada is None else tirada`.
    tirada_lugar_especial = random.random() if tirada is None else tirada
    # Evalúa `tirada_lugar_especial < desplazamiento + probabilidad_atlantis` y ejecuta el bloque si resulta verdadero.
    if tirada_lugar_especial < desplazamiento + probabilidad_atlantis:
        # Devuelve `'Atlantis'` como resultado de la función.
        return 'Atlantis'
    # Evalúa `tirada_lugar_especial < (` y ejecuta el bloque si resulta verdadero.
    if tirada_lugar_especial < (
        # Completa la condición de control con `desplazamiento + probabilidad_atlantis + probabilidad_espacio`.
        # Comprueba este criterio de la condición de control: `desplazamiento + probabilidad_atlantis + probabilidad_espacio`.
        desplazamiento + probabilidad_atlantis + probabilidad_espacio
    # Completa la condición de control con `):`.
    # Comprueba este criterio de la condición de control: `):`.
    ):
        # Devuelve `'Espacio'` como resultado de la función.
        return 'Espacio'
    # Guarda en `localidades` el resultado de llamar a `LOCALIDADES_POR_PAIS.get`.
    localidades = LOCALIDADES_POR_PAIS.get(pais, [])
    # Guarda en `capital` el resultado de llamar a `CAPITALES_POR_PAIS.get`.
    capital = CAPITALES_POR_PAIS.get(pais)
    # Evalúa `capital is None` y ejecuta el bloque si resulta verdadero.
    if capital is None:
        # Lanza `ValueError(f'No hay localidades ni capital catalogadas para el país {pais}.')` para comunicar el error.
        raise ValueError(f'No hay localidades ni capital catalogadas para el país {pais}.')
    # Devuelve `random.choice(localidades or [capital])` como resultado de la función.
    return random.choice(localidades or [capital])


# Declara la función `determinar_localidad_nacimiento` y comienza su definición.
def determinar_localidad_nacimiento(
    # Declara el parámetro `pais` que recibirá la función.
    pais, *, generacion=0, localidad_padre=None, localidad_madre=None,
    # Declara el parámetro `es_primer_personaje` que recibirá la función.
    es_primer_personaje=False
# Cierra la condición entre paréntesis y abre el bloque que depende de ella.
):
    """Determina la localidad y aplica la herencia limitada de EDEN."""
    # Evalúa `generacion == 1 and 'EDEN' in {` y ejecuta el bloque si resulta verdadero.
    if generacion == 1 and 'EDEN' in {
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Completa la condición de control con `localidad_padre, localidad_madre`.
        # Comprueba este criterio de la condición de control: `localidad_padre, localidad_madre`.
        localidad_padre, localidad_madre,
    # Completa la condición de control con `}:`.
    # Comprueba este criterio de la condición de control: `}:`.
    }:
        # Guarda en `tirada_herencia` el resultado de llamar a `random.random`.
        tirada_herencia = random.random()
        # Evalúa `tirada_herencia < PROBABILIDAD_HEREDAR_EDEN` y ejecuta el bloque si resulta verdadero.
        if tirada_herencia < PROBABILIDAD_HEREDAR_EDEN:
            # Devuelve `'EDEN'` como resultado de la función.
            return 'EDEN'
        # Inicia una condición que continúa en las líneas siguientes.
        # Inicia una condición que continúa en las líneas siguientes.
        if (
            # Comprueba este criterio de la condición de control: `tirada_herencia`.
            tirada_herencia
            # Completa la condición de control con `< PROBABILIDAD_HEREDAR_EDEN`.
            # Comprueba este criterio de la condición de control: `< PROBABILIDAD_HEREDAR_EDEN`.
            < PROBABILIDAD_HEREDAR_EDEN
            # Completa la condición de control con `+ PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR`.
            # Comprueba este criterio de la condición de control: `+ PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR`.
            + PROBABILIDAD_LOCALIDAD_OTRO_PROGENITOR
        # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
        ):
            # Guarda en `localidad_otro_progenitor` el resultado de `localidad_madre if localidad_padre == 'EDEN' else localidad_padre`.
            localidad_otro_progenitor = (
                # Completa la expresión con `localidad_madre` para calcular el valor que necesita la instrucción.
                localidad_madre
                # Evalúa `localidad_padre == 'EDEN'` y ejecuta el bloque si resulta verdadero.
                if localidad_padre == 'EDEN'
                # Completa la expresión con `else localidad_padre` para calcular el valor que necesita la instrucción.
                else localidad_padre
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )
            # Evalúa `localidad_otro_progenitor is not None` y ejecuta el bloque si resulta verdadero.
            if localidad_otro_progenitor is not None:
                # Devuelve `localidad_otro_progenitor` como resultado de la función.
                return localidad_otro_progenitor
        # Devuelve `_determinar_localidad_aleatoria(pais)` como resultado de la función.
        return _determinar_localidad_aleatoria(pais)

    # Guarda en `tirada` el resultado de llamar a `random.random`.
    tirada = random.random()
    # Inicia una condición que continúa en las líneas siguientes.
    # Inicia una condición que continúa en las líneas siguientes.
    if (
        # Comprueba este criterio de la condición de control: `es_primer_personaje`.
        es_primer_personaje
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Completa la condición de control con `and generacion == 0`.
        # Añade este criterio a la condición de control: `and generacion == 0`.
        and generacion == 0
        # Completa la condición de control con `and tirada < PROBABILIDAD_EDEN`.
        # Añade este criterio a la condición de control: `and tirada < PROBABILIDAD_EDEN`.
        and tirada < PROBABILIDAD_EDEN
    # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
    ):
        # Devuelve `'EDEN'` como resultado de la función.
        return 'EDEN'
    # Guarda en `desplazamiento` el resultado de `PROBABILIDAD_EDEN if es_primer_personaje else 0.0`.
    desplazamiento = PROBABILIDAD_EDEN if es_primer_personaje else 0.0
    # Devuelve `_determinar_localidad_aleatoria(` como resultado de la función.
    return _determinar_localidad_aleatoria(
        # Completa los argumentos de la llamada a `_determinar_localidad_aleatoria`.
        pais, tirada=tirada, desplazamiento=desplazamiento
    # Cierra la llamada a `_determinar_localidad_aleatoria`.
    # Cierra la llamada a `_determinar_localidad_aleatoria`.
    )

# Declara la función `formatear_pais` y comienza su definición.
def formatear_pais(pais):
    """Devuelve el código y el nombre del país para mostrarlo en informes."""
    # Guarda en `nombre` el resultado de llamar a `NOMBRES_PAISES.get`.
    nombre = NOMBRES_PAISES.get(pais)
    # Devuelve `f'{pais}, {nombre}' if nombre else pais` como resultado de la función.
    return f'{pais}, {nombre}' if nombre else pais

# Declara la función `determinar_tipo_cancer` y comienza su definición.
def determinar_tipo_cancer(genero):
    """Aplica la probabilidad ficticia de cáncer con tipos compatibles con el género."""
    # Evalúa `random.random() < 0.00031415926` y ejecuta el bloque si resulta verdadero.
    if random.random() < 0.00031415926:
        # Guarda en `opciones` el resultado de la operación `TIPOS_CANCER + TIPOS_CANCER_POR_GENERO.get(genero, [])`.
        opciones = TIPOS_CANCER + TIPOS_CANCER_POR_GENERO.get(genero, [])
        # Devuelve `random.choice(opciones)` como resultado de la función.
        return random.choice(opciones)
    # Devuelve `None` como resultado de la función.
    return None

# Declara la función `determinar_tid` y comienza su definición.
def determinar_tid():
    """Determina el trastorno y la capacidad ficticia asociada."""
    # Evalúa `random.randint(1, 9218) != 3` y ejecuta el bloque si resulta verdadero.
    if random.randint(1, 9218) != 3:
        # Devuelve `(None, None)` como resultado de la función.
        return (None, None)
    # Guarda en `poder_tid` el resultado de `'Duplicarse' if random.choice(('cara', 'cruz')) == 'cara' else 'Otras mentes'`.
    poder_tid = 'Duplicarse' if random.choice(('cara', 'cruz')) == 'cara' else 'Otras mentes'
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Devuelve `('Trastorno de identidad disociativa', poder_tid)` como resultado de la función.
    return ('Trastorno de identidad disociativa', poder_tid)

# Declara la función `pedir_pais` y comienza su definición.
def pedir_pais(nombre_progenitor):
    """Solicita un código reconocido y repite la pregunta si la entrada no es válida."""
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Lee el país de origen; UK se normaliza al código ISO GB.
        # Guarda en `pais` el resultado de llamar a `input(f'Introduce el código del país de {nombre_progenitor} (por ejemplo, ES; ZW; FR; ATL; TER; JP...): ').strip().upper`.
        pais = input(f'Introduce el código del país de {nombre_progenitor} (por ejemplo, ES; ZW; FR; ATL; TER; JP...): ').strip().upper()
        # Evalúa `pais == 'UK'` y ejecuta el bloque si resulta verdadero.
        if pais == 'UK':
            # Guarda en `pais` el valor fijo `'GB'`.
            pais = 'GB'
        # Evalúa `pais in TODOS_LOS_PAISES` y ejecuta el bloque si resulta verdadero.
        if pais in TODOS_LOS_PAISES:
            # Devuelve `pais` como resultado de la función.
            return pais
        # Llama a `print` para mostrar información en la salida.
        print('Código de país inválido o no reconocido. Usa un código ISO, como ES (España), JP (Japón), ZW (Zimbabue)... ')

# Declara la función `obtener_region` y comienza su definición.
def obtener_region(pais):
    """Busca la región asociada al código; los catálogos deben incluir todos los países."""
    # Devuelve `REGION_POR_PAIS[pais]` como resultado de la función.
    return REGION_POR_PAIS[pais]

# Declara la función `pedir_apellido` y comienza su definición.
def pedir_apellido(nombre_progenitor):
    """Pide un apellido obligatorio y no acepta una cadena vacía."""
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Pide el apellido que se usará en el registro familiar.
        # Guarda en `apellido` el resultado de llamar a `input(f'Introduce el apellido de {nombre_progenitor}: ').strip`.
        apellido = input(f'Introduce el apellido de {nombre_progenitor}: ').strip()
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `apellido` y ejecuta el bloque si resulta verdadero.
        if apellido:
            # Devuelve `apellido` como resultado de la función.
            return apellido
        # Llama a `print` para mostrar información en la salida.
        print('El apellido no puede estar vacío.')

# Declara la función `pedir_nombre_padre` y comienza su definición.
def pedir_nombre_padre():
    """Pide el nombre de pila del padre porque se usa para formar el nombre del hijo."""
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Recoge el nombre paterno usado para construir el nombre del bebé.
        # Guarda en `nombre` el resultado de llamar a `input('Introduce el nombre de pila del padre: ').strip`.
        nombre = input('Introduce el nombre de pila del padre: ').strip()
        # Evalúa `nombre` y ejecuta el bloque si resulta verdadero.
        if nombre:
            # Devuelve `nombre` como resultado de la función.
            return nombre
        # Llama a `print` para mostrar información en la salida.
        print('El nombre no puede estar vacío.')


# Declara la función `pedir_nombre_madre` y comienza su definición.
def pedir_nombre_madre():
    """Pide el nombre de pila de la madre para incluirlo en su ficha."""
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Recoge el nombre materno que se mostrará en los datos familiares.
        # Guarda en `nombre` el resultado de llamar a `input('Introduce el nombre de pila de la madre: ').strip`.
        nombre = input('Introduce el nombre de pila de la madre: ').strip()
        # Evalúa `nombre` y ejecuta el bloque si resulta verdadero.
        if nombre:
            # Devuelve `nombre` como resultado de la función.
            return nombre
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Llama a `print` para mostrar información en la salida.
        print('El nombre no puede estar vacío.')


# Declara la función `generar_nombre_hijo` y comienza su definición.
def generar_nombre_hijo(genero, pais_padre, pais_madre, nombre_padre, apellido_padre, apellido_madre):
    """Genera nombre(s) regionales y los combina con ambos apellidos parentales."""
    # Guarda en `paises_parentales` un conjunto con los elementos indicados.
    paises_parentales = {pais_padre, pais_madre}
    # Evalúa `random.random() < 0.2` y ejecuta el bloque si resulta verdadero.
    if random.random() < 0.2:
        # Guarda en `paises_con_banco` una colección construida a partir de los elementos que cumplen su condición.
        paises_con_banco = {pais for region, paises in PAISES_POR_REGION.items() if region in BANCO_NOMBRES_POR_REGION for pais in paises}
        # Guarda en `paises_externos` el resultado de llamar a `sorted`.
        paises_externos = sorted(paises_con_banco - paises_parentales)
        # Evalúa `not paises_externos` y ejecuta el bloque si resulta verdadero.
        if not paises_externos:
            # Lanza `ValueError('No hay países externos disponibles para generar el nombre.')` para comunicar el error.
            raise ValueError('No hay países externos disponibles para generar el nombre.')
        # Guarda en `pais_origen_nombre` el resultado de llamar a `random.choice`.
        pais_origen_nombre = random.choice(paises_externos)
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Guarda en `pais_origen_nombre` el resultado de llamar a `random.choice`.
        pais_origen_nombre = random.choice((pais_padre, pais_madre))
    # Guarda en `banco` el resultado de `BANCO_NOMBRES_POR_REGION[obtener_region(pais_origen_nombre)]`.
    banco = BANCO_NOMBRES_POR_REGION[obtener_region(pais_origen_nombre)]
    # Guarda en `nombres` el resultado de llamar a `quitar_nombres_duplicados`.
    nombres = quitar_nombres_duplicados((*banco[genero], *banco['N']))
    # Guarda en `nombre` el resultado de llamar a `random.choice`.
    nombre = random.choice(nombres)
    # Guarda en `tiene_segundo_nombre` el resultado de `random.random() < 0.33`.
    tiene_segundo_nombre = random.random() < 0.33
    # Evalúa `tiene_segundo_nombre` y ejecuta el bloque si resulta verdadero.
    if tiene_segundo_nombre:
        # Guarda en `clave_nombre` el resultado de llamar a `clave_normalizada_nombre`.
        clave_nombre = clave_normalizada_nombre(nombre)
        # Guarda en `nombres_segundo` una colección construida a partir de los elementos que cumplen su condición.
        nombres_segundo = [opcion for opcion in nombres if clave_normalizada_nombre(opcion) != clave_nombre]
        # Guarda en `segundo_nombre` el resultado de llamar a `random.choice`.
        segundo_nombre = random.choice(nombres_segundo)
        # Guarda en `nombre` el resultado de `f'{nombre} {segundo_nombre}'`.
        nombre = f'{nombre} {segundo_nombre}'
    # Evalúa `clave_normalizada_nombre(nombre.split()[0]) == clave_normalizada_nombre(nombre_padre.split()[0])` y ejecuta el bloque si resulta verdadero.
    if clave_normalizada_nombre(nombre.split()[0]) == clave_normalizada_nombre(nombre_padre.split()[0]):
        # Guarda en `nombre` el resultado de `f'{nombre} Junior'`.
        nombre = f'{nombre} Junior'
    # Guarda en `nombre_completo` el resultado de `f'{nombre} {apellido_padre} {apellido_madre}'`.
    nombre_completo = f'{nombre} {apellido_padre} {apellido_madre}'
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Devuelve `(nombre_completo, pais_origen_nombre, tiene_segundo_nombre)` como resultado de la función.
    return (nombre_completo, pais_origen_nombre, tiene_segundo_nombre)

# Declara la función `elegir_pais_de_region` y comienza su definición.
def elegir_pais_de_region(region, excluir):
    """Escoge de forma estable entre los países de una región que no estén excluidos."""
    # Guarda en `opciones` el resultado de llamar a `sorted`.
    opciones = sorted(PAISES_POR_REGION[region] - excluir)
    # Devuelve `random.choice(opciones) if opciones else None` como resultado de la función.
    return random.choice(opciones) if opciones else None

# Declara la función `elegir_otro_pais` y comienza su definición.
def elegir_otro_pais(excluir):
    """Elige un país fuera del conjunto excluido; India tiene aquí un peso preferente."""
    # Guarda en `opciones` el resultado de llamar a `sorted`.
    opciones = sorted(TODOS_LOS_PAISES - excluir)
    # Evalúa `not opciones` y ejecuta el bloque si resulta verdadero.
    if not opciones:
        # Lanza `ValueError('No hay países alternativos disponibles para la simulación.')` para comunicar el error.
        raise ValueError('No hay países alternativos disponibles para la simulación.')
    # Evalúa `'IN' in opciones and random.random() < 0.8` y ejecuta el bloque si resulta verdadero.
    if 'IN' in opciones and random.random() < 0.8:
        # Devuelve `'IN'` como resultado de la función.
        return 'IN'
    # Guarda en `opciones_sin_india` una colección construida a partir de los elementos que cumplen su condición.
    opciones_sin_india = [pais for pais in opciones if pais != 'IN']
    # Devuelve `random.choice(opciones_sin_india or opciones)` como resultado de la función.
    return random.choice(opciones_sin_india or opciones)

# Declara la función `determinar_pais_hijo` y comienza su definición.
def determinar_pais_hijo(pais_padre, pais_madre):
    """Calcula el país según los países parentales y las probabilidades establecidas."""
    # Guarda en `progenitores` un conjunto con los elementos indicados.
    progenitores = {pais_padre, pais_madre}
    # Evalúa `'KP' in progenitores` y ejecuta el bloque si resulta verdadero.
    if 'KP' in progenitores:
        # Evalúa `random.random() < 0.99` y ejecuta el bloque si resulta verdadero.
        if random.random() < 0.99:
            # Devuelve `'KP'` como resultado de la función.
            return 'KP'
        # Devuelve `elegir_otro_pais(progenitores)` como resultado de la función.
        return elegir_otro_pais(progenitores)
    # Evalúa `pais_padre == pais_madre` y ejecuta el bloque si resulta verdadero.
    if pais_padre == pais_madre:
        # Guarda en `pesos_regionales` una lista con los elementos indicados.
        pesos_regionales = [(obtener_region(pais_padre), 8)]
        # Guarda en `pesos_progenitores` una lista con los elementos indicados.
        pesos_progenitores = [(pais_padre, 90)]
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Evalúa `obtener_region(pais_padre) == obtener_region(pais_madre)` si las condiciones anteriores fueron falsas.
    elif obtener_region(pais_padre) == obtener_region(pais_madre):
        # Guarda en `pesos_regionales` una lista con los elementos indicados.
        pesos_regionales = [(obtener_region(pais_padre), 8)]
        # Guarda en `pesos_progenitores` una lista con los elementos indicados.
        pesos_progenitores = [(pais_padre, 45), (pais_madre, 45)]
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Guarda en `pesos_regionales` una lista con los elementos indicados.
        pesos_regionales = [(obtener_region(pais_padre), 4), (obtener_region(pais_madre), 4)]
        # Guarda en `pesos_progenitores` una lista con los elementos indicados.
        pesos_progenitores = [(pais_padre, 45), (pais_madre, 45)]
    # Guarda en `regiones_excluidas` una colección construida a partir de los elementos que cumplen su condición.
    regiones_excluidas = {region for region, _ in pesos_regionales}
    # Guarda en `pesos` una colección construida a partir de los elementos que cumplen su condición.
    pesos = [(('parental', pais), peso) for pais, peso in pesos_progenitores]
    # Llama a `pesos.extend` para añadir varios elementos a una lista.
    pesos.extend(((('regional', region), peso) for region, peso in pesos_regionales if PAISES_POR_REGION[region] - progenitores))
    # Llama a `pesos.append` para añadir un elemento a una lista.
    pesos.append((('other', None), 2))
    # Guarda en `otros_paises` el resultado de la operación `TODOS_LOS_PAISES - progenitores`.
    otros_paises = TODOS_LOS_PAISES - progenitores
    # Recorre `regiones_excluidas` y asigna cada elemento a `region`.
    for region in regiones_excluidas:
        # Actualiza `otros_paises` aplicándole `` y el valor indicado.
        otros_paises -= PAISES_POR_REGION[region]
    # Guarda en `seleccion` el resultado de `random.choices([categoria for categoria, _ in pesos], weights=[peso for _, peso in pesos], k=1)[0]`.
    seleccion = random.choices([categoria for categoria, _ in pesos], weights=[peso for _, peso in pesos], k=1)[0]
    # Guarda en `(tipo, valor)` el resultado de `seleccion`.
    tipo, valor = seleccion
    # Evalúa `tipo == 'parental'` y ejecuta el bloque si resulta verdadero.
    if tipo == 'parental':
        # Devuelve `valor` como resultado de la función.
        return valor
    # Evalúa `tipo == 'regional'` y ejecuta el bloque si resulta verdadero.
    if tipo == 'regional':
        # Devuelve `elegir_pais_de_region(valor, progenitores)` como resultado de la función.
        return elegir_pais_de_region(valor, progenitores)
    # Devuelve `elegir_otro_pais(progenitores | TODOS_LOS_PAISES - otros_paises)` como resultado de la función.
    return elegir_otro_pais(progenitores | TODOS_LOS_PAISES - otros_paises)

# Declara la función `pedir_fecha_concepcion` y comienza su definición.
def pedir_fecha_concepcion():
    """Lee la fecha en formato día/mes/año y vuelve a pedirla si no existe o no encaja."""
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Solicita una fecha válida con el formato día/mes/año.
        # Guarda en `fecha_input` el resultado de llamar a `input('Introduce la fecha de concepción (DD/MM/AAAA): ').strip`.
        fecha_input = input('Introduce la fecha de concepción (DD/MM/AAAA): ').strip()
        # Inicia el bloque cuyo posible error se gestionará en los manejadores siguientes.
        try:
            # Devuelve `datetime.strptime(fecha_input, '%d/%m/%Y').date()` como resultado de la función.
            return datetime.strptime(fecha_input, '%d/%m/%Y').date()
        # Captura `ValueError` para gestionar ese error.
        except ValueError:
            # Llama a `print` para mostrar información en la salida.
            print('Fecha inválida. Usa el formato DD/MM/AAAA y una fecha válida.')

# Declara la función `determinar_gestacion` y comienza su definición.
def determinar_gestacion():
    """Selecciona la duración gestacional con las probabilidades indicadas."""
    # Guarda en `etapas` una lista con los elementos indicados.
    etapas = [(7, 7), (8, 25), (9, 65), (10, 1.5), (11, 1), (12, 0.5)]
    # Guarda en `mes_gestacion` el resultado de `random.choices([mes for mes, _ in etapas], weights=[probabilidad for _, probabilidad in etapas], k=1)[0]`.
    mes_gestacion = random.choices([mes for mes, _ in etapas], weights=[probabilidad for _, probabilidad in etapas], k=1)[0]
    # Guarda en `rangos_dias` un diccionario con las entradas indicadas.
    rangos_dias = {7: (210, 249), 8: (250, 269), 9: (260, 300), 10: (301, 330), 11: (331, 345), 12: (346, 360)}
    # Guarda en `dias_gestacion` el resultado de llamar a `random.randint`.
    dias_gestacion = random.randint(*rangos_dias[mes_gestacion])
    # Devuelve `(mes_gestacion, dias_gestacion)` como resultado de la función.
    return (mes_gestacion, dias_gestacion)

# Declara la función `tiene_enfermedad_genetica` y comienza su definición.
def tiene_enfermedad_genetica(mes_gestacion):
    """Aplica la regla ficticia: solo hay tirada adicional si la gestación no dura nueve meses."""
    # Devuelve `mes_gestacion != 9 and random.randint(1, 100) <= 5` como resultado de la función.
    return mes_gestacion != 9 and random.randint(1, 100) <= 5

# Declara la función `determinar_reconocimientos` y comienza su definición.
def determinar_reconocimientos(genero, fecha_nacimiento, poderes_activos, genoma, tiene_autismo_y_tea=False):
    """Reúne reconocimientos especiales cuando se cumplen todas sus condiciones."""
    # Guarda en `reconocimientos` una lista vacía.
    reconocimientos = []
    # Guarda en `nace_18_abril` el resultado de `(fecha_nacimiento.month, fecha_nacimiento.day) == (4, 18)`.
    nace_18_abril = (fecha_nacimiento.month, fecha_nacimiento.day) == (4, 18)
    # Evalúa `nace_18_abril` y ejecuta el bloque si resulta verdadero.
    if nace_18_abril:
        # Llama a `reconocimientos.append` para añadir un elemento a una lista.
        reconocimientos.append('felicidades creador')
    # Guarda en `poderes_requeridos` un conjunto con los elementos indicados.
    poderes_requeridos = {3, 6, 9, 10, 13, 15, 16, 19}
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `tiene_genoma_ab` el resultado de llamar a `all`.
    tiene_genoma_ab = all((genoma.get(cromosoma) == 'Ab' for cromosoma in range(1, 23)))
    # Evalúa `nace_18_abril and genero == 'M' and poderes_requeridos.issubset(poderes_activos) and tiene_genoma_ab and tiene_autismo_y_tea` y ejecuta el bloque si resulta verdadero.
    if nace_18_abril and genero == 'M' and poderes_requeridos.issubset(poderes_activos) and tiene_genoma_ab and tiene_autismo_y_tea:
        # Llama a `reconocimientos.append` para añadir un elemento a una lista.
        reconocimientos.append('Poder ilimitado, Izan')
    # Devuelve `reconocimientos` como resultado de la función.
    return reconocimientos


# Prevalencias aproximadas de nacimiento o de población, según la condición.
# Referencias orientativas: MedlinePlus Genetics (albinismo, G6PD, acromatopsia,
# galactosemia y Wilson) y NEI (visión cromática). Las tasas regionales son
# aproximaciones gruesas: el país no identifica la ascendencia individual.
# Los poderes son fantasía, no efectos de las condiciones.
# Define la constante `RASGOS_BIOLOGICOS` con un diccionario con las entradas indicadas.
RASGOS_BIOLOGICOS = {
    # Registra `'Acondroplasia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Acondroplasia': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AD', 'prevalencia': 1 / 25000, 'de_novo': 0.8,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Reducir materia',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # El gigantismo suele deberse a exceso de hormona de crecimiento; no tiene
    # una prevalencia al nacimiento sólida y se modela como evento no hereditario.
    # Registra `'Gigantismo hipofisario'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Gigantismo hipofisario': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'independiente', 'prevalencia': 1 / 1000000,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Gravedad',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Osteogénesis imperfecta'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Osteogénesis imperfecta': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AD', 'prevalencia': 1 / 17500, 'de_novo': 0.6,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Arena ardiente',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Síndrome de Marfan'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Síndrome de Marfan': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AD', 'prevalencia': 1 / 5000, 'de_novo': 0.25,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Caucho',
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Fibrosis quística'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Fibrosis quística': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Europe'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Europe': 1 / 3000, 'Africa': 1 / 17000, 'Asia': 1 / 31000,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 10000, 'poder': 'Excretar ácido',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Enfermedad de células falciformes'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Enfermedad de células falciformes': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 120, 'Asia': 1 / 1000, 'Europe': 1 / 10000,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 2000, 'South America': 1 / 1000,
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 10000,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 10000, 'poder': 'Separación celular',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Beta-talasemia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Beta-talasemia': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 10000, 'Asia': 1 / 5000, 'Europe': 1 / 15000,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 15000, 'South America': 1 / 15000,
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 10000,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 10000, 'poder': 'Piel de acero',
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Hemofilia A'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Hemofilia A': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'XL', 'prevalencia': 1 / 5000, 'de_novo': 1 / 3,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Radiación',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Enfermedad de Tay-Sachs'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Enfermedad de Tay-Sachs': {
        # La frecuencia puede ser mucho mayor en algunas poblaciones fundadoras;
        # el país no identifica con precisión esos grupos.
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR', 'prevalencia': 1 / 320000,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Polimetilmetacrilato',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Enfermedad de Huntington'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Enfermedad de Huntington': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AD',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Europe'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Europe': 1 / 25000, 'Asia': 1 / 100000, 'Africa': 1 / 100000,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 25000, 'South America': 1 / 25000,
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 25000,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 25000,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Voz fuerte',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Distrofia muscular de Duchenne'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Distrofia muscular de Duchenne': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'XL', 'prevalencia': 1 / 5000, 'de_novo': 1 / 3,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Regeneración',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'Fenilcetonuria'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Fenilcetonuria': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 50000, 'Asia': 1 / 15000, 'Europe': 1 / 10000,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 25000, 'South America': 1 / 18000,
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 15000,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 15000, 'poder': 'Almas',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Hipercolesterolemia familiar'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Hipercolesterolemia familiar': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AD', 'prevalencia': 1 / 250,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Explotar',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Albinismo oculocutáneo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Albinismo oculocutáneo': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 5500, 'Europe': 1 / 13500,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 17000, 'poder': 'Fotocinesis',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Deficiencia de G6PD'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Deficiencia de G6PD': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'XL',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 10, 'Asia': 1 / 20, 'Europe': 1 / 50,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 25, 'South America': 1 / 25,
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 20,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 20, 'poder': 'Lectura de toxinas',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Daltonismo rojo-verde'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Daltonismo rojo-verde': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'XL',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 30, 'Asia': 1 / 20, 'Europe': 1 / 12,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 14, 'South America': 1 / 16,
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 12,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 20, 'poder': 'Espectro ampliado',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Acromatopsia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Acromatopsia': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR', 'prevalencia': 1 / 30000,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Visión de patrones',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Polidactilia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Polidactilia': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AD', 'prevalencia': 1 / 1000, 'de_novo': 0.2,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Extremidad adicional',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Galactosemia clásica'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Galactosemia clásica': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR',
        # Registra `'prevalencia_regional'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia_regional': {
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Registra `'Africa'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Africa': 1 / 50000, 'Asia': 1 / 50000, 'Europe': 1 / 30000,
            # Registra `'North America'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'North America': 1 / 30000, 'South America': 1 / 40000,
            # Registra `'Oceania'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
            'Oceania': 1 / 30000,
        # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
        },
        # Registra `'prevalencia'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'prevalencia': 1 / 30000, 'poder': 'Transmutación de azúcares',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
    # Registra `'Enfermedad de Wilson'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
    'Enfermedad de Wilson': {
        # Registra `'modo'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'modo': 'AR', 'prevalencia': 1 / 30000,
        # Registra `'poder'` junto con el valor asociado a esa clave en `RASGOS_BIOLOGICOS`.
        'poder': 'Control del cobre',
    # Añade este elemento a la estructura de datos `RASGOS_BIOLOGICOS`.
    },
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}

# Define la constante `ADICCIONES_PROBABILIDADES` con un diccionario con las entradas indicadas.
ADICCIONES_PROBABILIDADES = {
    # Valores de juego, no prevalencias clínicas. Las aficiones no son adicciones.
    # Registra `'alcohol'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'alcohol': 0.037,
    # Registra `'tabaco/nicotina'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'tabaco/nicotina': 0.10,
    # Registra `'cannabis'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'cannabis': 0.007,
    # Registra `'opioides/heroína'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'opioides/heroína': 0.003,
    # Registra `'cocaína (incluye crack)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'cocaína (incluye crack)': 0.001,
    # Registra `'ketamina'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'ketamina': 0.001,
    # Registra `'MDMA/éxtasis'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'MDMA/éxtasis': 0.0005,
    # Registra `'anfetaminas'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'anfetaminas': 0.002,
    # Registra `'sedantes'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'sedantes': 0.002,
    # Registra `'inhalantes'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'inhalantes': 0.001,
    # Registra `'videojuegos (uso problemático simulado)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'videojuegos (uso problemático simulado)': 0.01,
    # Registra `'juego de azar (uso problemático simulado)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'juego de azar (uso problemático simulado)': 0.006,
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'cafeína (consumo problemático simulado)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'cafeína (consumo problemático simulado)': 0.05,
    # Registra `'trabajo'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'trabajo': 1 / 200000,
    # Registra `'conducta sexual compulsiva (simulada)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'conducta sexual compulsiva (simulada)': 0.01,
    # Registra `'masturbación compulsiva (conducta simulada)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'masturbación compulsiva (conducta simulada)': 0.003,
    # Registra `'compras compulsivas'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'compras compulsivas': 0.01,
    # Registra `'redes sociales'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'redes sociales': 0.02,
    # Registra `'veneno de pez globo (ficción)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'veneno de pez globo (ficción)': 1 / 6000000000,
    # Registra `'búsqueda de dopamina (ficción)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'búsqueda de dopamina (ficción)': 0.01,
    # Registra `'azúcar (afición compulsiva ficticia)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'azúcar (afición compulsiva ficticia)': 0.02,
    # Registra `'café (afición, no adicción)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'café (afición, no adicción)': 0.025,
    # Registra `'masoquismo consensuado (interés, no trastorno)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'masoquismo consensuado (interés, no trastorno)': 0.005,
    # Registra `'animales (afición, no trastorno)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'animales (afición, no trastorno)': 0.002,
    # Registra `'Ubuntu (ficción)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'Ubuntu (ficción)': 1 / 100000,
    # Registra `'helado con kétchup (ficción)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'helado con kétchup (ficción)': 1 / 10000,
    # Registra `'juguetes/coleccionismo (afición, no trastorno)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'juguetes/coleccionismo (afición, no trastorno)': 0.004,
    # Registra `'Pokémon (afición, no trastorno)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'Pokémon (afición, no trastorno)': 0.01,
    # Registra `'FNAF (afición, no trastorno)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'FNAF (afición, no trastorno)': 0.005,
    # Registra `'agua (ingesta compulsiva ficticia)'` junto con el valor asociado a esa clave en `ADICCIONES_PROBABILIDADES`.
    'agua (ingesta compulsiva ficticia)': 1 / 10000,
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}

# Cada progenitor afectado duplica las odds del modelo (hasta x4 con ambos).
# Es una regla simplificada de riesgo familiar, no una tasa de heredabilidad.
# Define la constante `MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR` con el valor fijo `2`.
MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR = 2

# Define la constante `CONDICIONES_SALUD_PROBABILIDADES` con un diccionario con las entradas indicadas.
CONDICIONES_SALUD_PROBABILIDADES = {
    # Probabilidades de juego para predisposiciones; no son prevalencias clínicas.
    # Registra `'Predisposición simulada a asma (inicio posible en infancia)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a asma (inicio posible en infancia)': 0.08,
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Registra `'Predisposición simulada a obesidad (posible durante el crecimiento)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a obesidad (posible durante el crecimiento)': 0.10,
    # Registra `'Predisposición simulada a insomnio (inicio posterior posible)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a insomnio (inicio posterior posible)': 0.06,
    # Registra `'Predisposición simulada a depresión (inicio posterior posible)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a depresión (inicio posterior posible)': 0.05,
    # Registra `'Predisposición simulada a ansiedad (inicio posterior posible)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a ansiedad (inicio posterior posible)': 0.08,
    # Registra `'Predisposición simulada a migraña (inicio posterior posible)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a migraña (inicio posterior posible)': 0.07,
    # Registra `'Predisposición simulada a eccema (inicio posible en infancia)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a eccema (inicio posible en infancia)': 0.06,
    # Registra `'Predisposición simulada a hipertensión (inicio posterior posible)'` junto con el valor asociado a esa clave en `CONDICIONES_SALUD_PROBABILIDADES`.
    'Predisposición simulada a hipertensión (inicio posterior posible)': 0.04,
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}


# Declara la función `generar_condiciones_salud` y comienza su definición.
def generar_condiciones_salud(antecedentes=()):
    """Genera predisposiciones ficticias con un ajuste familiar simple de odds."""
    # Guarda en `antecedentes_por_progenitor` el resultado de llamar a `tuple`.
    antecedentes_por_progenitor = tuple(
        # Ejecuta `set` con los valores indicados y obtiene su resultado.
        set(antecedente) for antecedente in antecedentes
    # Cierra la llamada a `tuple`.
    # Cierra la llamada a `tuple`.
    )
    # Guarda en `condiciones` una lista vacía.
    condiciones = []
    # Recorre `CONDICIONES_SALUD_PROBABILIDADES.items()` y asigna cada elemento a `nombre, probabilidad_base`.
    for nombre, probabilidad_base in CONDICIONES_SALUD_PROBABILIDADES.items():
        # Guarda en `progenitores_afectados` el resultado de llamar a `sum`.
        progenitores_afectados = sum(
            # Completa los argumentos de la llamada a `sum`.
            nombre in antecedentes for antecedentes in antecedentes_por_progenitor
        # Cierra la llamada a `sum`.
        # Cierra la llamada a `sum`.
        )
        # Guarda en `odds` el resultado de la operación `probabilidad_base / (1 - probabilidad_base)`.
        odds = probabilidad_base / (1 - probabilidad_base)
        # Actualiza `odds` aplicándole `` y el valor indicado.
        odds *= 2 ** min(progenitores_afectados, 2)
        # Guarda en `probabilidad` el resultado de la operación `odds / (1 + odds)`.
        probabilidad = odds / (1 + odds)
        # Evalúa `random.random() < probabilidad` y ejecuta el bloque si resulta verdadero.
        if random.random() < probabilidad:
            # Llama a `condiciones.append` para añadir un elemento a una lista.
            condiciones.append(nombre)
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Devuelve `condiciones` como resultado de la función.
    return condiciones


# Define la constante `FORMAS_MARCAS_NACIMIENTO` con una tupla con los elementos indicados.
FORMAS_MARCAS_NACIMIENTO = (
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'circular', 'ovalada', 'elíptica', 'en gota', 'en media luna',
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'en anillo', 'en arco', 'en espiral', 'en línea recta', 'ondulada',
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'estrellada', 'en abanico', 'en hoja', 'en flor', 'en mariposa',
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'en corazón', 'en rombo', 'triangular', 'cuadrada', 'rectangular',
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'en polígono', 'en red', 'moteada', 'marmoleada', 'con borde dentado',
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'con borde difuso', 'alargada', 'en banda', 'en parche', 'ramificada',
    # Añade este elemento a la estructura de datos `FORMAS_MARCAS_NACIMIENTO`.
    'en coma', 'en cruz', 'en nube', 'en media máscara', 'irregular',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)

# Define la constante `UBICACIONES_CUTANEAS` con una tupla con los elementos indicados.
UBICACIONES_CUTANEAS = (
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'frente', 'sien izquierda', 'sien derecha', 'párpado izquierdo',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'párpado derecho', 'mejilla izquierda', 'mejilla derecha', 'nariz',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'labio superior', 'labio inferior', 'mentón', 'oreja izquierda',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'oreja derecha', 'cuello anterior', 'nuca', 'hombro izquierdo',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'hombro derecho', 'clavícula izquierda', 'clavícula derecha',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'pecho izquierdo', 'pecho derecho', 'espalda alta', 'espalda baja',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'brazo izquierdo', 'brazo derecho', 'codo izquierdo', 'codo derecho',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'antebrazo izquierdo', 'antebrazo derecho', 'muñeca izquierda',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'muñeca derecha', 'mano izquierda', 'mano derecha', 'abdomen',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'cadera izquierda', 'cadera derecha', 'muslo izquierdo', 'muslo derecho',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'rodilla izquierda', 'rodilla derecha', 'pantorrilla izquierda',
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'pantorrilla derecha', 'tobillo izquierdo', 'tobillo derecho',
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Añade este elemento a la estructura de datos `UBICACIONES_CUTANEAS`.
    'pie izquierdo', 'pie derecho',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)

# Define la constante `COLORES_PELO` con una tupla con los elementos indicados.
COLORES_PELO = (
    # Añade este elemento a la estructura de datos `COLORES_PELO`.
    'Castaño', 'Rubio', 'Negro', 'Blanco', 'Rojo', 'Naranja',
    # Añade este elemento a la estructura de datos `COLORES_PELO`.
    'Cobrizo', 'Caoba', 'Ceniza', 'Plateado', 'Gris',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)
# Define la constante `TONOS_PIEL` con una tupla con los elementos indicados.
TONOS_PIEL = (
    # Añade este elemento a la estructura de datos `TONOS_PIEL`.
    'Blanco', 'Crema', 'Mestizo', 'Marron', 'Oscuro', 'Albino',
    # Añade este elemento a la estructura de datos `TONOS_PIEL`.
    'Marfil', 'Canela', 'Oliva', 'Bronce', 'Ébano',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)
# Define la constante `COLORES_OJOS` con una tupla con los elementos indicados.
COLORES_OJOS = (
    # Añade este elemento a la estructura de datos `COLORES_OJOS`.
    'Rojo', 'Marron oscuro', 'Miel', 'Azul', 'Verde', 'Pardo',
    # Añade este elemento a la estructura de datos `COLORES_OJOS`.
    'Blancos', 'Ámbar', 'Gris', 'Avellana', 'Negro',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)
# Define la constante `TEXTURAS_PELO` con una tupla con los elementos indicados.
TEXTURAS_PELO = ('liso', 'ondulado', 'rizado', 'muy rizado', 'crespo')
# Define la constante `FORMAS_OJOS` con una tupla con los elementos indicados.
FORMAS_OJOS = (
    # Añade este elemento a la estructura de datos `FORMAS_OJOS`.
    'almendrados', 'redondos', 'encapotados', 'caídos', 'rasgados',
    # Añade este elemento a la estructura de datos `FORMAS_OJOS`.
    'monólidos', 'asimétricos',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
)


# Declara la función `generar_detalles_fenotipo` y comienza su definición.
def generar_detalles_fenotipo(padre=None, madre=None):
    """Genera rasgos cutáneos simulados, heredados o surgidos con probabilidad del 1%."""
    # Guarda en `fenotipos_parentales` una colección construida a partir de los elementos que cumplen su condición.
    fenotipos_parentales = [
        # Llama a `progenitor.get` para consultar un valor asociado a una clave.
        progenitor.get('fenotipo', progenitor)
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Recorre `(padre, madre)` y asigna cada elemento a `progenitor`.
        for progenitor in (padre, madre)
        # Evalúa `progenitor is not None` y ejecuta el bloque si resulta verdadero.
        if progenitor is not None
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    ]

    # Declara la función `heredar_valor` y comienza su definición.
    def heredar_valor(nombre, opciones):
        # Guarda en `valores_parentales` una colección construida a partir de los elementos que cumplen su condición.
        valores_parentales = [
            # Completa la expresión con `fenotipo[nombre] for fenotipo in fenotipos_parentales` para calcular el valor que necesita la instrucción.
            fenotipo[nombre] for fenotipo in fenotipos_parentales
            # Evalúa `nombre in fenotipo` y ejecuta el bloque si resulta verdadero.
            if nombre in fenotipo
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Evalúa `valores_parentales and random.random() < 0.9` y ejecuta el bloque si resulta verdadero.
        if valores_parentales and random.random() < 0.9:
            # Devuelve `random.choice(valores_parentales)` como resultado de la función.
            return random.choice(valores_parentales)
        # Devuelve `random.choice(opciones)` como resultado de la función.
        return random.choice(opciones)

    # Declara la función `heredar_lista` y comienza su definición.
    def heredar_lista(nombre):
        # Guarda en `heredados` una lista vacía.
        heredados = []
        # Recorre `fenotipos_parentales` y asigna cada elemento a `fenotipo`.
        for fenotipo in fenotipos_parentales:
            # Recorre `fenotipo.get(nombre, ())` y asigna cada elemento a `rasgo`.
            for rasgo in fenotipo.get(nombre, ()):
                # Evalúa `random.random() < 0.5 and rasgo not in heredados` y ejecuta el bloque si resulta verdadero.
                if random.random() < 0.5 and rasgo not in heredados:
                    # Llama a `heredados.append` para añadir un elemento a una lista.
                    heredados.append(rasgo)
        # Devuelve `heredados` como resultado de la función.
        return heredados

    # Guarda en `marcas` el resultado de llamar a `heredar_lista`.
    marcas = heredar_lista('marcas_nacimiento')
    # Guarda en `pecas` el resultado de llamar a `heredar_lista`.
    pecas = heredar_lista('pecas')
    # Guarda en `lunares` el resultado de llamar a `heredar_lista`.
    lunares = heredar_lista('lunares')
    # Evalúa `random.random() < 0.01` y ejecuta el bloque si resulta verdadero.
    if random.random() < 0.01:
        # Llama a `marcas.append` para añadir un elemento a una lista.
        marcas.append(
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Llama a `random.choice` para elegir un elemento al azar.
            f"{random.choice(FORMAS_MARCAS_NACIMIENTO)} en "
            # Llama a `random.choice` para elegir un elemento al azar.
            f"{random.choice(UBICACIONES_CUTANEAS)}"
        # Cierra la llamada a `marcas.append`.
        # Cierra la llamada a `marcas.append`.
        )
    # Evalúa `random.random() < 0.01` y ejecuta el bloque si resulta verdadero.
    if random.random() < 0.01:
        # Llama a `pecas.append` para añadir un elemento a una lista.
        pecas.append(random.choice(UBICACIONES_CUTANEAS))
    # Evalúa `random.random() < 0.01` y ejecuta el bloque si resulta verdadero.
    if random.random() < 0.01:
        # Llama a `lunares.append` para añadir un elemento a una lista.
        lunares.append(random.choice(UBICACIONES_CUTANEAS))
    # Guarda en `tiene_heterocromia_parental` el resultado de llamar a `any`.
    tiene_heterocromia_parental = any(
        # Llama a `fenotipo.get` para consultar un valor asociado a una clave.
        fenotipo.get('heterocromia', False)
        # Recorre `fenotipos_parentales` y asigna cada elemento a `fenotipo`.
        for fenotipo in fenotipos_parentales
    # Cierra la llamada a `any`.
    # Cierra la llamada a `any`.
    )
    # Devuelve `{` como resultado de la función.
    return {
        # Registra `'marcas_nacimiento'` junto con el valor asociado a esa clave en `el catálogo`.
        'marcas_nacimiento': marcas,
        # Registra `'pecas'` junto con el valor asociado a esa clave en `el catálogo`.
        'pecas': pecas,
        # Registra `'lunares'` junto con el valor asociado a esa clave en `el catálogo`.
        'lunares': lunares,
        # Registra `'textura_pelo'` junto con el valor asociado a esa clave en `el catálogo`.
        'textura_pelo': heredar_valor('textura_pelo', TEXTURAS_PELO),
        # Registra `'forma_ojos'` junto con el valor asociado a esa clave en `el catálogo`.
        'forma_ojos': heredar_valor('forma_ojos', FORMAS_OJOS),
        # Registra `'heterocromia'` junto con el valor asociado a esa clave en `el catálogo`.
        'heterocromia': random.random() < (
            # Añade este elemento a la estructura de datos `actual`.
            0.5 if tiene_heterocromia_parental else 0.01
        # Añade este elemento a la estructura de datos `actual`.
        ),
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    }


# Declara la función `aplicar_reglas_genero_simulado` y comienza su definición.
def aplicar_reglas_genero_simulado(genero, mutaciones):
    """Aplica las reglas ficticias de intersexualidad y cambio de género."""
    # Guarda en `intersexual` el resultado de `genero == 'N' or any(('intersexual' in condicion.casefold() for condicion in mutaciones))`.
    intersexual = genero == 'N' or any(
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        'intersexual' in condicion.casefold() for condicion in mutaciones
    # Cierra la llamada a `any`.
    # Cierra la llamada a `any`.
    )
    # Evalúa `intersexual` y ejecuta el bloque si resulta verdadero.
    if intersexual:
        # Devuelve `'N', True, False` como resultado de la función.
        return 'N', True, False
    # Evalúa `genero in {'M', 'F'} and random.random() < 1 / 1_000_000` y ejecuta el bloque si resulta verdadero.
    if genero in {'M', 'F'} and random.random() < 1 / 1_000_000:
        # Devuelve `('F' if genero == 'M' else 'M'), False, True` como resultado de la función.
        return ('F' if genero == 'M' else 'M'), False, True
    # Devuelve `genero, False, False` como resultado de la función.
    return genero, False, False


# Declara la función `determinar_entidad_especial` y comienza su definición.
def determinar_entidad_especial():
    """Genera una entidad extremadamente rara con probabilidades exactas."""
    # Evalúa `random.randrange(10 ** 666) == 0` y ejecuta el bloque si resulta verdadero.
    if random.randrange(10 ** 666) == 0:
        # Devuelve `'Anticristo'` como resultado de la función.
        return 'Anticristo'
    # Evalúa `random.randrange(10 ** 999) == 0` y ejecuta el bloque si resulta verdadero.
    if random.randrange(10 ** 999) == 0:
        # Devuelve `'DIOS'` como resultado de la función.
        return 'DIOS'
    # Devuelve `None` como resultado de la función.
    return None


# Declara la función `generar_adicciones` y comienza su definición.
def generar_adicciones(antecedentes=()):
    """Genera conductas del simulador con un riesgo familiar simplificado."""
    # Guarda en `antecedentes_por_progenitor` el resultado de llamar a `tuple`.
    antecedentes_por_progenitor = tuple(
        # Ejecuta `set` con los valores indicados y obtiene su resultado.
        set(antecedente) for antecedente in antecedentes
    # Cierra la llamada a `tuple`.
    # Cierra la llamada a `tuple`.
    )
    # Guarda en `adicciones` una lista vacía.
    adicciones = []
    # Recorre `ADICCIONES_PROBABILIDADES.items()` y asigna cada elemento a `nombre, probabilidad_base`.
    for nombre, probabilidad_base in ADICCIONES_PROBABILIDADES.items():
        # Guarda en `numero_progenitores_afectados` el resultado de llamar a `sum`.
        numero_progenitores_afectados = sum(
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Completa los argumentos de la llamada a `sum`.
            nombre in antecedentes for antecedentes in antecedentes_por_progenitor
        # Cierra la llamada a `sum`.
        # Cierra la llamada a `sum`.
        )
        # Guarda en `multiplicador_odds` el resultado de la operación `MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR ** min(numero_progenitores_afectados, 2)`.
        multiplicador_odds = (
            # Completa la expresión con `MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR` para calcular el valor que necesita la instrucción.
            MULTIPLICADOR_ODDS_ADICCION_POR_PROGENITOR
            # Ejecuta `min` con los valores indicados y obtiene su resultado.
            ** min(numero_progenitores_afectados, 2)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Guarda en `odds` el resultado de la operación `probabilidad_base / (1 - probabilidad_base)`.
        odds = probabilidad_base / (1 - probabilidad_base)
        # Actualiza `odds` aplicándole `` y el valor indicado.
        odds *= multiplicador_odds
        # Guarda en `probabilidad` el resultado de la operación `odds / (1 + odds)`.
        probabilidad = odds / (1 + odds)
        # Evalúa `random.random() < probabilidad` y ejecuta el bloque si resulta verdadero.
        if random.random() < probabilidad:
            # Llama a `adicciones.append` para añadir un elemento a una lista.
            adicciones.append(nombre)
    # Devuelve `adicciones` como resultado de la función.
    return adicciones


# Declara la función `asignar_roles_nacimiento_multiple` y comienza su definición.
def asignar_roles_nacimiento_multiple(numero_hijos, entidades_parentales):
    """Asigna Singularidad, Arcángeles y el puesto especial del décimo bebé."""
    # Evalúa `numero_hijos < 1` y ejecuta el bloque si resulta verdadero.
    if numero_hijos < 1:
        # Lanza `ValueError('El nacimiento debe incluir al menos un bebé.')` para comunicar el error.
        raise ValueError('El nacimiento debe incluir al menos un bebé.')
    # Evalúa `not any(entidad for entidad in entidades_parentales)` y ejecuta el bloque si resulta verdadero.
    if not any(entidad for entidad in entidades_parentales):
        # Devuelve `[None] * numero_hijos` como resultado de la función.
        return [None] * numero_hijos

    # Guarda en `limite_singularidad` el resultado de `numero_hijos - 1 if numero_hijos == 10 else numero_hijos`.
    limite_singularidad = numero_hijos - 1 if numero_hijos == 10 else numero_hijos
    # Guarda en `indice_singularidad` el resultado de llamar a `random.randint`.
    indice_singularidad = random.randint(1, limite_singularidad)
    # Guarda en `roles` el resultado de la operación `['Arcángel'] * numero_hijos`.
    roles = ['Arcángel'] * numero_hijos
    # Guarda en `roles[indice_singularidad - 1]` el valor fijo `'Singularidad'`.
    roles[indice_singularidad - 1] = 'Singularidad'
    # Evalúa `numero_hijos == 10` y ejecuta el bloque si resulta verdadero.
    if numero_hijos == 10:
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `roles[9]` el valor fijo `'Rey Divino Infernal'`.
        roles[9] = 'Rey Divino Infernal'
    # Devuelve `roles` como resultado de la función.
    return roles


# Declara la función `obtener_ancestria_paises` y comienza su definición.
def obtener_ancestria_paises(persona):
    """Calcula la mezcla de países de origen de los fundadores del árbol conocido."""
    # Guarda en `cache` un diccionario con las entradas indicadas.
    cache = {}

    # Declara la función `calcular` y comienza su definición.
    def calcular(ancestro):
        # Evalúa `ancestro is None` y ejecuta el bloque si resulta verdadero.
        if ancestro is None:
            # Devuelve `{}` como resultado de la función.
            return {}
        # Guarda en `clave` el resultado de llamar a `id`.
        clave = id(ancestro)
        # Evalúa `clave in cache` y ejecuta el bloque si resulta verdadero.
        if clave in cache:
            # Devuelve `cache[clave]` como resultado de la función.
            return cache[clave]
        # Guarda en `padre` el resultado de llamar a `getattr`.
        padre = getattr(ancestro, 'padre', None)
        # Guarda en `madre` el resultado de llamar a `getattr`.
        madre = getattr(ancestro, 'madre', None)
        # Evalúa `padre is None and madre is None` y ejecuta el bloque si resulta verdadero.
        if padre is None and madre is None:
            # Guarda en `pais` el resultado de llamar a `getattr`.
            pais = getattr(ancestro, 'pais', None)
            # Guarda en `resultado` el resultado de `{pais: 1.0} if pais else {}`.
            resultado = {pais: 1.0} if pais else {}
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `origenes_padre` el resultado de llamar a `calcular`.
            origenes_padre = calcular(padre)
            # Guarda en `origenes_madre` el resultado de llamar a `calcular`.
            origenes_madre = calcular(madre)
            # Evalúa `not origenes_padre or not origenes_madre` y ejecuta el bloque si resulta verdadero.
            if not origenes_padre or not origenes_madre:
                # Guarda en `pais` el resultado de llamar a `getattr`.
                pais = getattr(ancestro, 'pais', None)
                # Guarda en `resultado` el resultado de `{pais: 1.0} if pais else {}`.
                resultado = {pais: 1.0} if pais else {}
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Guarda en `resultado` un diccionario con las entradas indicadas.
                resultado = {}
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Recorre `(origenes_padre, origenes_madre)` y asigna cada elemento a `origenes`.
                for origenes in (origenes_padre, origenes_madre):
                    # Recorre `origenes.items()` y asigna cada elemento a `pais, peso`.
                    for pais, peso in origenes.items():
                        # Guarda en `resultado[pais]` el resultado de la operación `resultado.get(pais, 0.0) + peso / 2`.
                        resultado[pais] = resultado.get(pais, 0.0) + peso / 2
        # Guarda en `cache[clave]` el resultado de `resultado`.
        cache[clave] = resultado
        # Devuelve `resultado` como resultado de la función.
        return resultado

    # Devuelve `calcular(persona)` como resultado de la función.
    return calcular(persona)


# Declara la función `_prevalencia_rasgo` y comienza su definición.
def _prevalencia_rasgo(nombre, pais, ancestria_paises=None):
    # Guarda en `rasgo` el resultado de `RASGOS_BIOLOGICOS[nombre]`.
    rasgo = RASGOS_BIOLOGICOS[nombre]
    # Guarda en `prevalencias_regionales` el resultado de llamar a `rasgo.get`.
    prevalencias_regionales = rasgo.get('prevalencia_regional')
    # Evalúa `prevalencias_regionales and ancestria_paises` y ejecuta el bloque si resulta verdadero.
    if prevalencias_regionales and ancestria_paises:
        # Guarda en `tasas` una colección construida a partir de los elementos que cumplen su condición.
        tasas = [
            # Llama a `prevalencias_regionales.get` para consultar un valor asociado a una clave.
            (peso, prevalencias_regionales.get(
                # Llama a `REGION_POR_PAIS.get` para consultar un valor asociado a una clave.
                REGION_POR_PAIS.get(origen), rasgo['prevalencia']
            # Completa los argumentos de la llamada a `prevalencias_regionales.get`.
            ))
            # Recorre `ancestria_paises.items()` y asigna cada elemento a `origen, peso`.
            for origen, peso in ancestria_paises.items()
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Guarda en `peso_total` el resultado de llamar a `sum`.
        peso_total = sum(peso for peso, _ in tasas)
        # Evalúa `peso_total` y ejecuta el bloque si resulta verdadero.
        if peso_total:
            # Devuelve `sum(peso * tasa for peso, tasa in tasas) / peso_total` como resultado de la función.
            return sum(peso * tasa for peso, tasa in tasas) / peso_total
    # Guarda en `region` el resultado de llamar a `REGION_POR_PAIS.get`.
    region = REGION_POR_PAIS.get(pais)
    # Devuelve `prevalencias_regionales.get(` como resultado de la función.
    return prevalencias_regionales.get(
        # Completa los argumentos de la llamada a `prevalencias_regionales.get`.
        region, rasgo['prevalencia']
    # Completa los argumentos de la llamada a `prevalencias_regionales.get`.
    ) if prevalencias_regionales else rasgo['prevalencia']
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"


# Declara la función `crear_genotipo_biologico_fundador` y comienza su definición.
def crear_genotipo_biologico_fundador(genero, pais, diagnosticos=()):
    """Genera variantes de un fundador con tasas aproximadas por región de origen."""
    # Guarda en `genotipo` un diccionario con las entradas indicadas.
    genotipo = {}
    # Guarda en `diagnosticos` el resultado de llamar a `set`.
    diagnosticos = set(diagnosticos)
    # Recorre `RASGOS_BIOLOGICOS.items()` y asigna cada elemento a `nombre, rasgo`.
    for nombre, rasgo in RASGOS_BIOLOGICOS.items():
        # Guarda en `modo` el resultado de `rasgo['modo']`.
        modo = rasgo['modo']
        # Guarda en `prevalencia` el resultado de llamar a `_prevalencia_rasgo`.
        prevalencia = _prevalencia_rasgo(nombre, pais)
        # Evalúa `modo == 'independiente'` y ejecuta el bloque si resulta verdadero.
        if modo == 'independiente':
            # Guarda en `genotipo[nombre]` el resultado de `nombre in diagnosticos or random.random() < prevalencia`.
            genotipo[nombre] = (
                # Llama a `random.random` para generar un valor aleatorio.
                nombre in diagnosticos or random.random() < prevalencia
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )
            # Salta al siguiente ciclo del bucle actual.
            continue

        # Guarda en `fraccion_de_novo` el resultado de llamar a `rasgo.get`.
        fraccion_de_novo = rasgo.get('de_novo', 0)
        # Evalúa `modo == 'AD'` y ejecuta el bloque si resulta verdadero.
        if modo == 'AD':
            # Guarda en `prevalencia_hereditaria` el resultado de la operación `prevalencia * (1 - fraccion_de_novo)`.
            prevalencia_hereditaria = prevalencia * (1 - fraccion_de_novo)
            # Guarda en `frecuencia_alelica` el resultado de la operación `1 - (1 - prevalencia_hereditaria) ** 0.5`.
            frecuencia_alelica = 1 - (1 - prevalencia_hereditaria) ** 0.5
            # Guarda en `numero_alelos` el valor fijo `2`.
            numero_alelos = 2
        # Evalúa `modo == 'XL'` si las condiciones anteriores fueron falsas.
        elif modo == 'XL':
            # Guarda en `frecuencia_alelica` el resultado de la operación `prevalencia * (1 - fraccion_de_novo)`.
            frecuencia_alelica = prevalencia * (1 - fraccion_de_novo)
            # Guarda en `numero_alelos` el resultado de `1 if genero == 'M' else 2`.
            numero_alelos = 1 if genero == 'M' else 2
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `frecuencia_alelica` el resultado de la operación `prevalencia ** 0.5`.
            frecuencia_alelica = prevalencia ** 0.5
            # Guarda en `numero_alelos` el valor fijo `2`.
            numero_alelos = 2
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `alelos` el resultado de llamar a `sum`.
        alelos = sum(
            # Llama a `random.random` para generar un valor aleatorio.
            random.random() < frecuencia_alelica
            # Recorre `range(numero_alelos)` y asigna cada elemento a `_`.
            for _ in range(numero_alelos)
        # Cierra la llamada a `sum`.
        # Cierra la llamada a `sum`.
        )
        # Guarda en `probabilidad_de_novo` el resultado de la operación `prevalencia * fraccion_de_novo`.
        probabilidad_de_novo = prevalencia * fraccion_de_novo
        # Evalúa `alelos == 0 and random.random() < probabilidad_de_novo` y ejecuta el bloque si resulta verdadero.
        if alelos == 0 and random.random() < probabilidad_de_novo:
            # Guarda en `alelos` el valor fijo `1`.
            alelos = 1
        # Evalúa `nombre in diagnosticos` y ejecuta el bloque si resulta verdadero.
        if nombre in diagnosticos:
            # Guarda en `alelos` el resultado de `2 if modo == 'AR' or (modo == 'XL' and genero == 'F') else 1`.
            alelos = 2 if modo == 'AR' or (modo == 'XL' and genero == 'F') else 1
        # Guarda en `genotipo[nombre]` el resultado de `alelos`.
        genotipo[nombre] = alelos
    # Devuelve `genotipo` como resultado de la función.
    return genotipo


# Declara la función `heredar_genotipo_biologico` y comienza su definición.
def heredar_genotipo_biologico(
    # Declara el parámetro `genero` que recibirá la función.
    genero, genotipo_padre, genotipo_madre, pais, ancestria_paises=None
# Cierra la condición entre paréntesis y abre el bloque que depende de ella.
):
    """Hereda alelos de ambos progenitores y aplica mutaciones de novo conocidas."""
    # Guarda en `genotipo` un diccionario con las entradas indicadas.
    genotipo = {}
    # Recorre `RASGOS_BIOLOGICOS.items()` y asigna cada elemento a `nombre, rasgo`.
    for nombre, rasgo in RASGOS_BIOLOGICOS.items():
        # Guarda en `modo` el resultado de `rasgo['modo']`.
        modo = rasgo['modo']
        # Evalúa `modo == 'independiente'` y ejecuta el bloque si resulta verdadero.
        if modo == 'independiente':
            # Guarda en `genotipo[nombre]` el resultado de `random.random() < _prevalencia_rasgo(nombre, pais, ancestria_paises)`.
            genotipo[nombre] = random.random() < _prevalencia_rasgo(
                # Completa los argumentos de la llamada a `_prevalencia_rasgo`.
                nombre, pais, ancestria_paises
            # Cierra la llamada a `_prevalencia_rasgo`.
            # Cierra la llamada a `_prevalencia_rasgo`.
            )
            # Salta al siguiente ciclo del bucle actual.
            continue
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"

        # Guarda en `alelos_padre` el resultado de llamar a `genotipo_padre.get`.
        alelos_padre = genotipo_padre.get(nombre, 0)
        # Guarda en `alelos_madre` el resultado de llamar a `genotipo_madre.get`.
        alelos_madre = genotipo_madre.get(nombre, 0)
        # Evalúa `modo == 'XL'` y ejecuta el bloque si resulta verdadero.
        if modo == 'XL':
            # Guarda en `alelo_materno` el resultado de `random.randrange(2) < alelos_madre`.
            alelo_materno = random.randrange(2) < alelos_madre
            # Evalúa `genero == 'M'` y ejecuta el bloque si resulta verdadero.
            if genero == 'M':
                # Guarda en `alelos` el resultado de llamar a `int`.
                alelos = int(alelo_materno)
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Guarda en `alelo_paterno` el resultado de llamar a `bool`.
                alelo_paterno = bool(alelos_padre)
                # Guarda en `alelos` el resultado de la operación `int(alelo_materno) + int(alelo_paterno)`.
                alelos = int(alelo_materno) + int(alelo_paterno)
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `alelo_paterno` el resultado de `random.randrange(2) < alelos_padre`.
            alelo_paterno = random.randrange(2) < alelos_padre
            # Guarda en `alelo_materno` el resultado de `random.randrange(2) < alelos_madre`.
            alelo_materno = random.randrange(2) < alelos_madre
            # Guarda en `alelos` el resultado de la operación `int(alelo_paterno) + int(alelo_materno)`.
            alelos = int(alelo_paterno) + int(alelo_materno)

        # Evalúa `alelos == 0` y ejecuta el bloque si resulta verdadero.
        if alelos == 0:
            # Guarda en `prevalencia` el resultado de llamar a `_prevalencia_rasgo`.
            prevalencia = _prevalencia_rasgo(nombre, pais, ancestria_paises)
            # Guarda en `probabilidad_de_novo` el resultado de la operación `prevalencia * rasgo.get('de_novo', 0)`.
            probabilidad_de_novo = prevalencia * rasgo.get('de_novo', 0)
            # Evalúa `random.random() < probabilidad_de_novo` y ejecuta el bloque si resulta verdadero.
            if random.random() < probabilidad_de_novo:
                # Guarda en `alelos` el valor fijo `1`.
                alelos = 1
        # Guarda en `genotipo[nombre]` el resultado de `alelos`.
        genotipo[nombre] = alelos
    # Devuelve `genotipo` como resultado de la función.
    return genotipo


# Declara la función `evaluar_rasgos_biologicos` y comienza su definición.
def evaluar_rasgos_biologicos(genero, genotipo):
    """Devuelve diagnósticos y poderes según el modo de herencia de cada rasgo."""
    # Guarda en `rasgos` una lista vacía.
    rasgos = []
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `poderes` una lista vacía.
    poderes = []
    # Recorre `RASGOS_BIOLOGICOS.items()` y asigna cada elemento a `nombre, definicion`.
    for nombre, definicion in RASGOS_BIOLOGICOS.items():
        # Guarda en `alelos` el resultado de llamar a `genotipo.get`.
        alelos = genotipo.get(nombre, 0)
        # Guarda en `modo` el resultado de `definicion['modo']`.
        modo = definicion['modo']
        # Evalúa `modo == 'independiente'` y ejecuta el bloque si resulta verdadero.
        if modo == 'independiente':
            # Guarda en `afectado` el resultado de llamar a `bool`.
            afectado = bool(alelos)
        # Evalúa `modo == 'AD'` si las condiciones anteriores fueron falsas.
        elif modo == 'AD':
            # Guarda en `afectado` el resultado de `alelos >= 1`.
            afectado = alelos >= 1
        # Evalúa `modo == 'XL'` si las condiciones anteriores fueron falsas.
        elif modo == 'XL':
            # Guarda en `afectado` el resultado de `alelos >= (1 if genero == 'M' else 2)`.
            afectado = alelos >= (1 if genero == 'M' else 2)
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `afectado` el resultado de `alelos >= 2`.
            afectado = alelos >= 2
        # Evalúa `afectado` y ejecuta el bloque si resulta verdadero.
        if afectado:
            # Llama a `rasgos.append` para añadir un elemento a una lista.
            rasgos.append(nombre)
            # Llama a `poderes.append` para añadir un elemento a una lista.
            poderes.append(definicion['poder'])
    # Devuelve `rasgos, poderes` como resultado de la función.
    return rasgos, poderes


# Declara la función `pedigree_espanol_completo` y comienza su definición.
def pedigree_espanol_completo(persona):
    """Comprueba que todos los fundadores conocidos del árbol tengan origen ES."""
    # Guarda en `visitados` un diccionario con las entradas indicadas.
    visitados = {}

    # Declara la función `comprobar` y comienza su definición.
    def comprobar(ancestro):
        # Evalúa `ancestro is None` y ejecuta el bloque si resulta verdadero.
        if ancestro is None:
            # Devuelve `False` como resultado de la función.
            return False
        # Guarda en `clave` el resultado de llamar a `id`.
        clave = id(ancestro)
        # Evalúa `clave in visitados` y ejecuta el bloque si resulta verdadero.
        if clave in visitados:
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Devuelve `visitados[clave]` como resultado de la función.
            return visitados[clave]
        # Guarda en `padre` el resultado de llamar a `getattr`.
        padre = getattr(ancestro, 'padre', None)
        # Guarda en `madre` el resultado de llamar a `getattr`.
        madre = getattr(ancestro, 'madre', None)
        # Evalúa `padre is None and madre is None` y ejecuta el bloque si resulta verdadero.
        if padre is None and madre is None:
            # Guarda en `resultado` el resultado de `getattr(ancestro, 'pais', None) == 'ES'`.
            resultado = getattr(ancestro, 'pais', None) == 'ES'
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `resultado` el resultado de `padre is not None and madre is not None and comprobar(padre) and comprobar(madre)`.
            resultado = (
                # Completa la expresión con `padre is not None and madre is not None` para calcular el valor que necesita la instrucción.
                padre is not None and madre is not None
                # Ejecuta `comprobar` con los valores indicados y obtiene su resultado.
                and comprobar(padre) and comprobar(madre)
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )
        # Guarda en `visitados[clave]` el resultado de `resultado`.
        visitados[clave] = resultado
        # Devuelve `resultado` como resultado de la función.
        return resultado

    # Devuelve `comprobar(persona)` como resultado de la función.
    return comprobar(persona)


# Tuplas inmutables hacen rápidas las consultas a la tabla de activación genética.
# Define la constante `COMBINACIONES_POSITIVAS` con el resultado de llamar a `frozenset`.
COMBINACIONES_POSITIVAS = frozenset((
    # Completa los argumentos de la llamada a `frozenset`.
    ('AB', 'AB'), ('Ab', 'AB'), ('aB', 'AB'), ('ab', 'AB'),
    # Completa los argumentos de la llamada a `frozenset`.
    ('AB', 'Ab'), ('aB', 'Ab'), ('AB', 'aB'), ('Ab', 'aB'),
# Completa los argumentos de la llamada a `frozenset`.
))


# Declara la función `comprobar_tabla_activacion` y comienza su definición.
def comprobar_tabla_activacion(p_gen, m_gen):
    """Verifica si la combinación Padre-Madre resulta en Positivo según tus reglas"""
    # Evalúa `m_gen == 'ab'` y ejecuta el bloque si resulta verdadero.
    if m_gen == 'ab':
        # Devuelve `False` como resultado de la función.
        return False
    # Devuelve `(p_gen, m_gen) in COMBINACIONES_POSITIVAS` como resultado de la función.
    return (p_gen, m_gen) in COMBINACIONES_POSITIVAS
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"

# Declara la función `evaluar_poder_cromosomico` y comienza su definición.
def evaluar_poder_cromosomico(cromosoma, padre, madre, genoma_hijo):
    """Evalúa la herencia, el poder nuevo y una posible mutación positiva."""
    # Guarda en `combinacion_positiva` el resultado de llamar a `comprobar_tabla_activacion`.
    combinacion_positiva = comprobar_tabla_activacion(padre[cromosoma]['genes'], madre[cromosoma]['genes'])
    # Guarda en `poder_heredado` el resultado de `combinacion_positiva and padre[cromosoma]['poder'] == 1 and (madre[cromosoma]['poder'] == 1)`.
    poder_heredado = combinacion_positiva and padre[cromosoma]['poder'] == 1 and (madre[cromosoma]['poder'] == 1)
    # Guarda en `poder_nuevo` el resultado de `padre[cromosoma]['poder'] != 1 and madre[cromosoma]['poder'] != 1 and (random.random() < 0.03)`.
    poder_nuevo = padre[cromosoma]['poder'] != 1 and madre[cromosoma]['poder'] != 1 and (random.random() < 0.03)
    # Guarda en `mutacion_positiva` el resultado de `not combinacion_positiva and random.random() < 0.06`.
    mutacion_positiva = not combinacion_positiva and random.random() < 0.06
    # Evalúa `mutacion_positiva` y ejecuta el bloque si resulta verdadero.
    if mutacion_positiva:
        # Guarda en `genoma_hijo[cromosoma]` el valor fijo `'AB'`.
        genoma_hijo[cromosoma] = 'AB'
    # Devuelve `(poder_heredado or poder_nuevo, poder_nuevo, mutacion_positiva)` como resultado de la función.
    return (poder_heredado or poder_nuevo, poder_nuevo, mutacion_positiva)

# Declara la función `tirar_con_bono_probabilidad` y comienza su definición.
def tirar_con_bono_probabilidad(tirada_base, probabilidad_base, bono):
    """Aplica un bono en puntos porcentuales sin alterar la probabilidad base."""
    # Evalúa `tirada_base or bono <= 0` y ejecuta el bloque si resulta verdadero.
    if tirada_base or bono <= 0:
        # Devuelve `tirada_base` como resultado de la función.
        return tirada_base
    # Guarda en `probabilidad_extra` el resultado de llamar a `min`.
    probabilidad_extra = min(1, bono / (1 - probabilidad_base))
    # Devuelve `random.random() < probabilidad_extra` como resultado de la función.
    return random.random() < probabilidad_extra

# Declara la función `ajustar_probabilidades` y comienza su definición.
def ajustar_probabilidades(probabilidades, indice_favorecido, bono):
    """Suma un bono a una opción y lo resta proporcionalmente a las demás."""
    # Evalúa `indice_favorecido is None or bono <= 0` y ejecuta el bloque si resulta verdadero.
    if indice_favorecido is None or bono <= 0:
        # Devuelve `probabilidades` como resultado de la función.
        return probabilidades
    # Guarda en `probabilidades` el resultado de llamar a `list`.
    probabilidades = list(probabilidades)
    # Guarda en `bono` el resultado de llamar a `min`.
    bono = min(bono, 1 - probabilidades[indice_favorecido])
    # Guarda en `resto_original` el resultado de la operación `1 - probabilidades[indice_favorecido]`.
    resto_original = 1 - probabilidades[indice_favorecido]
    # Evalúa `resto_original <= 0` y ejecuta el bloque si resulta verdadero.
    if resto_original <= 0:
        # Devuelve `probabilidades` como resultado de la función.
        return probabilidades
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `factor_resto` el resultado de la operación `(resto_original - bono) / resto_original`.
    factor_resto = (resto_original - bono) / resto_original
    # Devuelve `[probabilidad + bono if indice == indice_favorecido else probabilidad * factor_resto for indice, probabilidad in enumerate(probabilidades)]` como resultado de la función.
    return [probabilidad + bono if indice == indice_favorecido else probabilidad * factor_resto for indice, probabilidad in enumerate(probabilidades)]

# Declara la función `determinar_variantes_especiales` y comienza su definición.
def determinar_variantes_especiales(genero, padre, madre):
    """Genera condiciones y poderes del universo ficticio según las variantes parentales."""
    # Guarda en `mutaciones` una lista vacía.
    mutaciones = []
    # Guarda en `poderes` una lista vacía.
    poderes = []
    # Guarda en `variantes_padres` una lista con los elementos indicados.
    variantes_padres = [padre['variantes'], madre['variantes']]
    # Guarda en `variantes_presentes` una colección construida a partir de los elementos que cumplen su condición.
    variantes_presentes = [variante for datos in variantes_padres for variante in datos['neurovariantes']]
    # Guarda en `tirada_autismo` el resultado de `random.randint(1, 150) == 35`.
    tirada_autismo = random.randint(1, 150) == 35
    # Guarda en `tiene_autismo` el resultado de llamar a `tirar_con_bono_probabilidad`.
    tiene_autismo = tirar_con_bono_probabilidad(tirada_autismo, 1 / 150, 0.15 if any(('TEA' in datos['neurovariantes'] for datos in variantes_padres)) else 0)
    # Guarda en `subtipo_autismo` el valor fijo `None`.
    subtipo_autismo = None
    # Evalúa `tiene_autismo` y ejecuta el bloque si resulta verdadero.
    if tiene_autismo:
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append('Autismo')
        # Llama a `poderes.append` para añadir un elemento a una lista.
        poderes.append('Adaptarse')
        # Guarda en `racha_repeticiones` el valor fijo `0`.
        racha_repeticiones = 0
        # Repite el bloque mientras se cumpla la condición `True`.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        while True:
            # Guarda en `resultado_d5` el resultado de llamar a `random.randint`.
            resultado_d5 = random.randint(1, 5)
            # Evalúa `resultado_d5 in (1, 2, 3)` y ejecuta el bloque si resulta verdadero.
            if resultado_d5 in (1, 2, 3):
                # Guarda en `subtipo_autismo` el resultado de `{1: 'TEA', 2: 'TDA', 3: 'TDH'}[resultado_d5]`.
                subtipo_autismo = {1: 'TEA', 2: 'TDA', 3: 'TDH'}[resultado_d5]
                # Termina inmediatamente el bucle actual.
                break
            # Actualiza `racha_repeticiones` aplicándole `` y el valor indicado.
            racha_repeticiones += 1
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Evalúa `racha_repeticiones == 6` y ejecuta el bloque si resulta verdadero.
            if racha_repeticiones == 6:
                # Llama a `mutaciones.append` para añadir un elemento a una lista.
                mutaciones.append('Ludopatía')
                # Llama a `poderes.append` para añadir un elemento a una lista.
                poderes.append('ludopathy')
                # Termina inmediatamente el bucle actual.
                break
        # Guarda en `subtipos_parentales` el resultado de llamar a `sorted`.
        subtipos_parentales = sorted(set(variantes_presentes) & {'TEA', 'TDA', 'TDH'})
        # Evalúa `subtipo_autismo and subtipos_parentales` y ejecuta el bloque si resulta verdadero.
        if subtipo_autismo and subtipos_parentales:
            # Guarda en `subtipo_favorecido` el resultado de llamar a `random.choice`.
            subtipo_favorecido = random.choice(subtipos_parentales)
            # Guarda en `probabilidades_base` una lista con los elementos indicados.
            probabilidades_base = [1 / 3, 1 / 3, 1 / 3]
            # Guarda en `indice_favorecido` el resultado de llamar a `['TEA', 'TDA', 'TDH'].index`.
            indice_favorecido = ['TEA', 'TDA', 'TDH'].index(subtipo_favorecido)
            # Guarda en `probabilidades_ajustadas` el resultado de llamar a `ajustar_probabilidades`.
            probabilidades_ajustadas = ajustar_probabilidades(probabilidades_base, indice_favorecido, 0.15)
            # Guarda en `probabilidad_reasignacion` el resultado de la operación `(probabilidades_ajustadas[indice_favorecido] - 1 / 3) / (1 - 1 / 3)`.
            probabilidad_reasignacion = (probabilidades_ajustadas[indice_favorecido] - 1 / 3) / (1 - 1 / 3)
            # Evalúa `subtipo_autismo != subtipo_favorecido and random.random() < probabilidad_reasignacion` y ejecuta el bloque si resulta verdadero.
            if subtipo_autismo != subtipo_favorecido and random.random() < probabilidad_reasignacion:
                # Guarda en `subtipo_autismo` el resultado de `subtipo_favorecido`.
                subtipo_autismo = subtipo_favorecido
        # Evalúa `subtipo_autismo` y ejecuta el bloque si resulta verdadero.
        if subtipo_autismo:
            # Llama a `mutaciones.append` para añadir un elemento a una lista.
            mutaciones.append(subtipo_autismo)
    # Evalúa `'Ludopatía' not in mutaciones and any((datos['ludopathy'] for datos in variantes_padres)) and (random.random() < 0.15)` y ejecuta el bloque si resulta verdadero.
    if 'Ludopatía' not in mutaciones and any((datos['ludopathy'] for datos in variantes_padres)) and (random.random() < 0.15):
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append('Ludopatía')
        # Llama a `poderes.append` para añadir un elemento a una lista.
        poderes.append('ludopathy')
    # Guarda en `tiene_diabetes_padres` el resultado de llamar a `any`.
    tiene_diabetes_padres = any((datos['diabetes'] is not None for datos in variantes_padres))
    # Guarda en `tirada_diabetes` el resultado de `random.randint(1, 100) <= 5`.
    tirada_diabetes = random.randint(1, 100) <= 5
    # Guarda en `tiene_diabetes` el resultado de llamar a `tirar_con_bono_probabilidad`.
    tiene_diabetes = tirar_con_bono_probabilidad(tirada_diabetes, 0.05, 0.15 if tiene_diabetes_padres else 0)
    # Evalúa `tiene_diabetes` y ejecuta el bloque si resulta verdadero.
    if tiene_diabetes:
        # Guarda en `tipos_diabetes` una lista con los elementos indicados.
        tipos_diabetes = ['A', 'B', 'Otros tipos']
        # Guarda en `probabilidades_diabetes` una lista con los elementos indicados.
        probabilidades_diabetes = [0.6, 0.3, 0.1]
        # Guarda en `tipos_parentales` el resultado de llamar a `sorted`.
        tipos_parentales = sorted({datos['diabetes'] for datos in variantes_padres if datos['diabetes'] is not None})
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `tipo_favorecido` el resultado de `random.choice(tipos_parentales) if tipos_parentales else None`.
        tipo_favorecido = random.choice(tipos_parentales) if tipos_parentales else None
        # Guarda en `indice_favorecido` el resultado de `tipos_diabetes.index(tipo_favorecido) if tipo_favorecido in tipos_diabetes else None`.
        indice_favorecido = tipos_diabetes.index(tipo_favorecido) if tipo_favorecido in tipos_diabetes else None
        # Guarda en `probabilidades_diabetes` el resultado de llamar a `ajustar_probabilidades`.
        probabilidades_diabetes = ajustar_probabilidades(probabilidades_diabetes, indice_favorecido, 0.15)
        # Guarda en `tipo_diabetes` el resultado de `random.choices(tipos_diabetes, weights=probabilidades_diabetes, k=1)[0]`.
        tipo_diabetes = random.choices(tipos_diabetes, weights=probabilidades_diabetes, k=1)[0]
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append(f'Diabetes tipo {tipo_diabetes}')
        # Llama a `poderes.append` para añadir un elemento a una lista.
        poderes.append({'A': 'Sugarrush', 'B': 'Sugar power', 'Otros tipos': 'Sugar infinite'}[tipo_diabetes])
    # Guarda en `tiene_omnisciencia` el resultado de `genero == 'M' and random.randint(1, 7 ** 77) == 777`.
    tiene_omnisciencia = genero == 'M' and random.randint(1, 7 ** 77) == 777
    # Evalúa `tiene_omnisciencia` y ejecuta el bloque si resulta verdadero.
    if tiene_omnisciencia:
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append('Omnisciencia')
        # Llama a `poderes.append` para añadir un elemento a una lista.
        poderes.append('Omnisciencia')
    # Devuelve `(mutaciones, poderes, tiene_omnisciencia)` como resultado de la función.
    return (mutaciones, poderes, tiene_omnisciencia)

# Declara la función `determinar_dioptrias` y comienza su definición.
def determinar_dioptrias(padre, madre, ojos_hijo):
    """Genera dioptrías y necesidad de gafas para el personaje ficticio."""
    # Evalúa `ojos_hijo == 'Ceguera'` y ejecuta el bloque si resulta verdadero.
    if ojos_hijo == 'Ceguera':
        # Devuelve `(None, False, 'No aplica (ceguera)')` como resultado de la función.
        return (None, False, 'No aplica (ceguera)')
    # Guarda en `niveles_parentales` una colección construida a partir de los elementos que cumplen su condición.
    niveles_parentales = [datos['variantes']['dioptria'] for datos in (padre, madre) if datos['variantes']['dioptria'] is not None]
    # Guarda en `probabilidad_gafas` el resultado de `0.78 if niveles_parentales else 0.45`.
    probabilidad_gafas = 0.78 if niveles_parentales else 0.45
    # Guarda en `necesita_gafas` el resultado de `random.random() < probabilidad_gafas`.
    necesita_gafas = random.random() < probabilidad_gafas
    # Evalúa `not necesita_gafas` y ejecuta el bloque si resulta verdadero.
    if not necesita_gafas:
        # Devuelve `(None, False, 'Sin dioptrías; no necesita gafas')` como resultado de la función.
        return (None, False, 'Sin dioptrías; no necesita gafas')
    # Guarda en `niveles` el resultado de llamar a `list`.
    niveles = list(range(1, 11))
    # Guarda en `pesos` una colección construida a partir de los elementos que cumplen su condición.
    pesos = [30 - 3 * indice for indice in range(len(niveles))]
    # Guarda en `probabilidades` una colección construida a partir de los elementos que cumplen su condición.
    probabilidades = [peso / sum(pesos) for peso in pesos]
    # Guarda en `nivel_favorecido` el resultado de `random.choice(niveles_parentales) if niveles_parentales else None`.
    nivel_favorecido = random.choice(niveles_parentales) if niveles_parentales else None
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `indice_favorecido` el resultado de `niveles.index(nivel_favorecido) if nivel_favorecido else None`.
    indice_favorecido = niveles.index(nivel_favorecido) if nivel_favorecido else None
    # Guarda en `probabilidades` el resultado de llamar a `ajustar_probabilidades`.
    probabilidades = ajustar_probabilidades(probabilidades, indice_favorecido, 0.12)
    # Guarda en `dioptria` el resultado de `random.choices(niveles, weights=probabilidades, k=1)[0]`.
    dioptria = random.choices(niveles, weights=probabilidades, k=1)[0]
    # Guarda en `descripcion` el resultado de `'Casi ciego' if dioptria == 10 else str(dioptria)`.
    descripcion = 'Casi ciego' if dioptria == 10 else str(dioptria)
    # Devuelve `(dioptria, True, f'{descripcion} dioptrías; necesita gafas')` como resultado de la función.
    return (dioptria, True, f'{descripcion} dioptrías; necesita gafas')

# Declara la función `evaluar_mutaciones` y comienza su definición.
def evaluar_mutaciones(genero, factor_sindrome, probabilidad_adicional=0.0):
    """Evalúa mutaciones con el bono hereditario y una probabilidad adicional opcional."""
    # Guarda en `mutaciones_activas` una lista vacía.
    mutaciones_activas = []
    # Guarda en `poderes_mutantes` una lista vacía.
    poderes_mutantes = []
    # Guarda en `mult` el resultado de `1.12 if factor_sindrome else 1.0`.
    mult = 1.12 if factor_sindrome else 1.0
    # Evalúa `not 0 <= probabilidad_adicional <= 1` y ejecuta el bloque si resulta verdadero.
    if not 0 <= probabilidad_adicional <= 1:
        # Lanza `ValueError('La probabilidad adicional debe estar entre 0 y 1.')` para comunicar el error.
        raise ValueError('La probabilidad adicional debe estar entre 0 y 1.')
    # Declara la función `ocurre` y comienza su definición.
    def ocurre(denominador):
        """Realiza una tirada de mutación y aplica el bono adicional si procede."""
        # Evalúa `probabilidad_adicional == 0` y ejecuta el bloque si resulta verdadero.
        if probabilidad_adicional == 0:
            # Devuelve `random.randint(1, int(denominador / mult)) <= 1` como resultado de la función.
            return random.randint(1, int(denominador / mult)) <= 1
        # Guarda en `probabilidad_base` el resultado de la operación `1 / denominador`.
        probabilidad_base = 1 / denominador
        # Devuelve `random.random() < min(` como resultado de la función.
        return random.random() < min(
            # Completa los argumentos de la llamada a `min`.
            probabilidad_base * mult + probabilidad_adicional, 1.0
        # Cierra la llamada a `min`.
        # Cierra la llamada a `min`.
        )
    # Evalúa `ocurre(1000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(1000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Down (Cromosoma 21 duplicado)')
        # Evalúa `random.randint(1, 20) == 17` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 20) == 17:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Manipulación de materia')
    # Evalúa `genero == 'F' and ocurre(2500)` y ejecuta el bloque si resulta verdadero.
    if genero == 'F' and ocurre(2500):
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Turner (X único)')
        # Evalúa `random.randint(1, 20) == 12` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 20) == 12:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Las cosas se materializan lejos')
    # Evalúa `genero == 'M' and ocurre(600)` y ejecuta el bloque si resulta verdadero.
    if genero == 'M' and ocurre(600):
        # Guarda en `numero_x_extra` el valor fijo `1`.
        numero_x_extra = 1
        # Repite el bloque mientras se cumpla la condición `(`.
        # Repite el bloque mientras `(` siga siendo verdadera.
        # Repite el bloque mientras `(` siga siendo verdadera.
        # Repite el bloque mientras `(` sea verdadero.
        # Repite el bloque mientras `(` sea verdadero.
        # Repite el bloque mientras `(` sea verdadero.
        # Repite el bloque mientras `(` sea verdadero.
        # Repite el bloque mientras `(` sea verdadero.
        while (
            # Comprueba este criterio de la condición de control: `numero_x_extra < 100`.
            numero_x_extra < 100
            # Completa la condición de control con `and random.randint(1, 100) == 18`.
            # Añade este criterio a la condición de control: `and random.randint(1, 100) == 18`.
            and random.randint(1, 100) == 18
        # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
        ):
            # Actualiza `numero_x_extra` aplicándole `` y el valor indicado.
            numero_x_extra += 1
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append(
            # Completa los argumentos de la llamada a `mutaciones_activas.append`.
            'Síndrome de Klinefelter '
            # Completa los argumentos de la llamada a `mutaciones_activas.append`.
            f'({numero_x_extra} X extra; máximo 100)'
        # Cierra la llamada a `mutaciones_activas.append`.
        # Cierra la llamada a `mutaciones_activas.append`.
        )
        # Evalúa `random.randint(1, 20) == 8` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 20) == 8:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Aumenta los poderes físicos')
        # Recorre `range(numero_x_extra)` y asigna cada elemento a `_`.
        for _ in range(numero_x_extra):
            # Evalúa `random.randint(1, 100) == 34` y ejecuta el bloque si resulta verdadero.
            if random.randint(1, 100) == 34:
                # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
                poderes_mutantes.append('Aumenta los poderes físicos (X Extra)')
    # Evalúa `ocurre(5000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(5000):
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Edwards (Cromosoma 18 duplicado)')
        # Evalúa `random.randint(1, 20) == 1` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 20) == 1:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Viento')
    # Evalúa `ocurre(20000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(20000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Patau (Cromosoma 13 duplicado)')
        # Evalúa `random.randint(1, 100) == 29` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 100) == 29:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Mental')
    # Evalúa `ocurre(50000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(50000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome del Maullido de Gato (Cromosoma 5 mal)')
        # Evalúa `random.randint(1, 1000) == 238` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 1000) == 238:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Transformación')
    # Evalúa `genero == 'F' and ocurre(1000)` y ejecuta el bloque si resulta verdadero.
    if genero == 'F' and ocurre(1000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome Triple X (3 Cromosomas X)')
        # Evalúa `random.randint(1, 20) == 4` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 20) == 4:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Levitación')
    # Evalúa `ocurre(50000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(50000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Wolf-Hirschhorn (Cromosoma 4 mal)')
        # Evalúa `random.randint(1, 666) == 249` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 666) == 249:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Roca')
    # Guarda en `tiene_pw` el valor fijo `False`.
    tiene_pw = False
    # Evalúa `ocurre(30000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(30000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Prader-Willi (Región Cromosoma 15 mal)')
        # Guarda en `tiene_pw` el valor fijo `True`.
        tiene_pw = True
        # Evalúa `random.randint(1, 2048) == 1024` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 2048) == 1024:
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Anti Neutrón')
    # Evalúa `not tiene_pw and ocurre(20000)` y ejecuta el bloque si resulta verdadero.
    if not tiene_pw and ocurre(20000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Angelman (Región Cromosoma 15 mal)')
        # Evalúa `random.randint(1, 20) == 10` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 20) == 10:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Anti Protón')
    # Evalúa `ocurre(7500)` y ejecuta el bloque si resulta verdadero.
    if ocurre(7500):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Síndrome de Williams (Cromosoma 7 mal)')
        # Evalúa `random.randint(1, 240) == 210` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 240) == 210:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Anti Electrón')
    # Evalúa `ocurre(100000000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(100000000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Nulisomía (Falta de 1 par de cromosomas)')
        # Guarda en `d_pander` el resultado de llamar a `random.randint`.
        d_pander = random.randint(1, 100000)
        # Evalúa `d_pander == 93` y ejecuta el bloque si resulta verdadero.
        if d_pander == 93:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Muerte')
        # Evalúa `d_pander % 2 == 0` y ejecuta el bloque si resulta verdadero.
        if d_pander % 2 == 0:
            # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
            mutaciones_activas.append('EFECTO CRÍTICO: Muere antes del año')
    # Evalúa `ocurre(100000000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(100000000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Doble Monosomía (Falta de 2 cromosomas)')
        # Guarda en `d_pander` el resultado de llamar a `random.randint`.
        d_pander = random.randint(1, 100000)
        # Evalúa `d_pander == 94` y ejecuta el bloque si resulta verdadero.
        if d_pander == 94:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Vida')
        # Evalúa `d_pander % 2 != 0` y ejecuta el bloque si resulta verdadero.
        if d_pander % 2 != 0:
            # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
            mutaciones_activas.append('EFECTO CRÍTICO: Muere antes del año')
    # Evalúa `genero == 'M' and ocurre(4500)` y ejecuta el bloque si resulta verdadero.
    if genero == 'M' and ocurre(4500):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('Intersexual (H+M)')
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `random.randint(1, 9999) == 4938` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 9999) == 4938:
            # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
            poderes_mutantes.append('Suerte')
    # Evalúa `ocurre(500000)` y ejecuta el bloque si resulta verdadero.
    if ocurre(500000):
        # Llama a `mutaciones_activas.append` para añadir un elemento a una lista.
        mutaciones_activas.append('EFECTO CRÍTICO: Condición de Paralítico')
    # Devuelve `(mutaciones_activas, poderes_mutantes)` como resultado de la función.
    return (mutaciones_activas, poderes_mutantes)

# Catálogo de poderes asociado a cada cromosoma para las fichas del simulador.
# Define la constante `PODERES_POR_CROMOSOMA` con un diccionario con las entradas indicadas.
PODERES_POR_CROMOSOMA = {
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    1: 'Oxígeno', 2: 'Hidrógeno', 3: 'Nitrógeno', 4: 'Calcio',
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    5: 'Carbono', 6: 'Clorofila', 7: 'Electrón', 8: 'Metales',
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    9: 'Líquido', 10: 'Sólido', 11: 'Gaseoso', 12: 'Plasma',
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    13: 'Psíquico', 14: 'Sodio', 15: 'Protón (Pelo)',
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    16: 'Neutrón (Piel)', 17: 'Uranio', 18: 'Frío',
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    19: 'Calor (Ojos)', 20: 'Corporal', 21: 'Materia',
    # Añade este elemento a la estructura de datos `PODERES_POR_CROMOSOMA`.
    22: 'Anti materia',
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}

# Define la constante `PODERES_MUTANTES_CONOCIDOS` con el resultado de llamar a `frozenset`.
PODERES_MUTANTES_CONOCIDOS = frozenset((
    # Completa los argumentos de la llamada a `frozenset`.
    'Manipulación de materia', 'Las cosas se materializan lejos',
    # Completa los argumentos de la llamada a `frozenset`.
    'Aumenta los poderes físicos', 'Aumenta los poderes físicos (X Extra)',
    # Completa los argumentos de la llamada a `frozenset`.
    'Viento', 'Mental', 'Transformación', 'Levitación', 'Roca',
    # Completa los argumentos de la llamada a `frozenset`.
    'Anti Neutrón', 'Anti Protón', 'Anti Electrón', 'Muerte', 'Vida',
    # Completa los argumentos de la llamada a `frozenset`.
    'Suerte', 'Adaptarse', 'ludopathy', 'Sugarrush', 'Sugar power',
    # Completa los argumentos de la llamada a `frozenset`.
    'Sugar infinite', 'Omnisciencia', 'Duplicarse', 'Otras mentes',
    # Completa los argumentos de la llamada a `frozenset`.
    'Steven', 'POSEIDÓN', 'Niño de oro', 'Golden baby',
    # Completa los argumentos de la llamada a `frozenset`.
    'Poder ilimitado, Izan',
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Ejecuta `RASGOS_BIOLOGICOS.values` con los valores indicados y obtiene su resultado.
    *(rasgo['poder'] for rasgo in RASGOS_BIOLOGICOS.values()),
    # Completa los argumentos de la llamada a `frozenset`.
    'Inmortalidad', 'Singularidad', 'Arcángel', 'Rey Divino Infernal',
    # Completa los argumentos de la llamada a `frozenset`.
    'Nulificación de cromosomas', 'Cristo', 'Convertir agua en vino',
# Completa los argumentos de la llamada a `frozenset`.
))
# Define la constante `TODOS_LOS_PODERES` con el resultado de la operación `frozenset(PODERES_POR_CROMOSOMA.values()) | PODERES_MUTANTES_CONOCIDOS`.
TODOS_LOS_PODERES = frozenset(PODERES_POR_CROMOSOMA.values()) | PODERES_MUTANTES_CONOCIDOS


# Declara la función `obtener_nombre_poder` y comienza su definición.
def obtener_nombre_poder(cromosoma, genero):
    """Traduce el número de cromosoma a su poder ficticio para mostrarlo en pantalla."""
    # Evalúa `cromosoma == 23` y ejecuta el bloque si resulta verdadero.
    if cromosoma == 23:
        # Evalúa `genero == 'N'` y ejecuta el bloque si resulta verdadero.
        if genero == 'N':
            # Devuelve `'Género: Neutro (simulación)'` como resultado de la función.
            return 'Género: Neutro (simulación)'
        # Devuelve `'Género: Físico (Masc 1)' if genero == 'M' else 'Género: Especial (Fem 0)'` como resultado de la función.
        return 'Género: Físico (Masc 1)' if genero == 'M' else 'Género: Especial (Fem 0)'
    # Devuelve `PODERES_POR_CROMOSOMA.get(cromosoma, 'Desconocido')` como resultado de la función.
    return PODERES_POR_CROMOSOMA.get(cromosoma, 'Desconocido')


# Declara la función `generar_personalidades_tid` y comienza su definición.
def generar_personalidades_tid(poderes_activos, genero, numero=2):
    """Crea personalidades alternativas con variaciones ficticias de poderes."""
    # Guarda en `personalidades` una lista vacía.
    personalidades = []
    # Recorre `range(1, numero + 1)` y asigna cada elemento a `indice`.
    for indice in range(1, numero + 1):
        # Guarda en `poderes` una lista vacía.
        poderes = []
        # Guarda en `genero_personalidad` el resultado de `genero`.
        genero_personalidad = genero
        # Recorre `(*sorted(poderes_activos), 23)` y asigna cada elemento a `cromosoma`.
        for cromosoma in (*sorted(poderes_activos), 23):
            # Guarda en `nombre_poder` el resultado de llamar a `obtener_nombre_poder`.
            nombre_poder = obtener_nombre_poder(cromosoma, genero)
            # Guarda en `opuesto` el resultado de `random.randint(1, 100) in {1, 6, 7, 95, 99}`.
            opuesto = random.randint(1, 100) in {1, 6, 7, 95, 99}
            # Evalúa `cromosoma == 23` y ejecuta el bloque si resulta verdadero.
            if cromosoma == 23:
                # Evalúa `opuesto and genero in {'M', 'F'}` y ejecuta el bloque si resulta verdadero.
                if opuesto and genero in {'M', 'F'}:
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                    # Guarda en `genero_personalidad` el resultado de `'F' if genero == 'M' else 'M'`.
                    genero_personalidad = 'F' if genero == 'M' else 'M'
                # Llama a `poderes.append` para añadir un elemento a una lista.
                poderes.append(
                    # Completa los argumentos de la llamada a `poderes.append`.
                    'Género opuesto al original'
                    # Evalúa `opuesto else 'Género igual al original'` y ejecuta el bloque si resulta verdadero.
                    if opuesto else 'Género igual al original'
                # Cierra la llamada a `poderes.append`.
                # Cierra la llamada a `poderes.append`.
                )
            # Evalúa `opuesto` si las condiciones anteriores fueron falsas.
            elif opuesto:
                # Llama a `poderes.append` para añadir un elemento a una lista.
                poderes.append(f'Contrapoder de {nombre_poder}')
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Llama a `poderes.append` para añadir un elemento a una lista.
                poderes.append(nombre_poder)
        # Llama a `personalidades.append` para añadir un elemento a una lista.
        personalidades.append({
            # Registra `'nombre'` junto con el valor asociado a esa clave en `el catálogo`.
            'nombre': f'Personalidad alternativa {indice}',
            # Registra `'genero_simulado'` junto con el valor asociado a esa clave en `el catálogo`.
            'genero_simulado': genero_personalidad,
            # Registra `'poderes'` junto con el valor asociado a esa clave en `el catálogo`.
            'poderes': poderes,
        # Completa los argumentos de la llamada a `personalidades.append`.
        })
    # Devuelve `personalidades` como resultado de la función.
    return personalidades


# Declara la función `pedir_grupo_sanguineo` y comienza su definición.
def pedir_grupo_sanguineo(nombre_progenitor):
    """Solicita un grupo de la lista admitida; upper() permite escribirlo en cualquier caso."""
    # Guarda en `grupos_validos` un diccionario con las entradas indicadas.
    grupos_validos = {'A': 'A', 'B': 'B', 'O': 'O', 'AB': 'AB', 'DORADA': 'Dorada'}
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Solicita el grupo ABO o la categoría ficticia Dorada.
        # Guarda en `grupo` el resultado de llamar a `input(f'Grupo sanguíneo de {nombre_progenitor} (A, B, O, AB, Dorada): ').strip().upper`.
        grupo = input(f'Grupo sanguíneo de {nombre_progenitor} (A, B, O, AB, Dorada): ').strip().upper()
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `grupo in grupos_validos` y ejecuta el bloque si resulta verdadero.
        if grupo in grupos_validos:
            # Devuelve `grupos_validos[grupo]` como resultado de la función.
            return grupos_validos[grupo]
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce A, B, O, AB o Dorada.')

# Declara la función `pedir_factor_rh` y comienza su definición.
def pedir_factor_rh(nombre_progenitor):
    """Normaliza el factor Rh y conserva 'neutro' como etiqueta legible."""
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Pide el factor Rh permitido y normaliza mayúsculas/minúsculas.
        # Guarda en `rh` el resultado de llamar a `input(f'Factor Rh de {nombre_progenitor} (+, -, neutro): ').strip().lower`.
        rh = input(f'Factor Rh de {nombre_progenitor} (+, -, neutro): ').strip().lower()
        # Evalúa `rh in {'+', '-', 'neutro'}` y ejecuta el bloque si resulta verdadero.
        if rh in {'+', '-', 'neutro'}:
            # Devuelve `'Neutro' if rh == 'neutro' else rh` como resultado de la función.
            return 'Neutro' if rh == 'neutro' else rh
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce +, - o neutro.')

# Resultados posibles de la herencia ABO para cada pareja de grupos parentales.
# Define la constante `POSIBILIDADES_GRUPO_SANGUINEO` con un diccionario con las entradas indicadas.
POSIBILIDADES_GRUPO_SANGUINEO = {
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('O',)): ('O',),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('A', 'O')): ('A', 'O'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('A',)): ('A', 'O'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('B', 'O')): ('B', 'O'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('B',)): ('B', 'O'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('A', 'B')): ('A', 'B', 'AB', 'O'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('AB', 'O')): ('A', 'B'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('AB', 'A')): ('A', 'B', 'AB'),
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('AB', 'B')): ('A', 'B', 'AB'),
    # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
    frozenset(('AB',)): ('A', 'B', 'AB'),
# Cierra la estructura compuesta que se inició en las líneas anteriores.
}


# Declara la función `determinar_grupo_sanguineo` y comienza su definición.
def determinar_grupo_sanguineo(grupo_padre, grupo_madre):
    """Calcula el grupo ABO posible y la probabilidad excepcional de sangre dorada."""
    # Evalúa `random.randint(1, 100000000) == 1` y ejecuta el bloque si resulta verdadero.
    if random.randint(1, 100000000) == 1:
        # Devuelve `'Dorada'` como resultado de la función.
        return 'Dorada'
    # Evalúa `'Dorada' in (grupo_padre, grupo_madre)` y ejecuta el bloque si resulta verdadero.
    if 'Dorada' in (grupo_padre, grupo_madre):
        # Guarda en `grupos_posibles` una tupla con los elementos indicados.
        grupos_posibles = ('A', 'B', 'O', 'AB')
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Guarda en `grupos_posibles` el resultado de `POSIBILIDADES_GRUPO_SANGUINEO[frozenset((grupo_padre, grupo_madre))]`.
        grupos_posibles = POSIBILIDADES_GRUPO_SANGUINEO[
            # Ejecuta `frozenset` con los valores indicados y obtiene su resultado.
            frozenset((grupo_padre, grupo_madre))
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
    # Devuelve `random.choice(grupos_posibles)` como resultado de la función.
    return random.choice(grupos_posibles)

# Declara la función `determinar_rh_hijo` y comienza su definición.
def determinar_rh_hijo(rh_padre, rh_madre):
    """Combina los valores Rh codificados como 1, 0 y -1 y devuelve su signo."""
    # Guarda en `valores_rh` un diccionario con las entradas indicadas.
    valores_rh = {'+': 1, 'Neutro': 0, '-': -1}
    # Guarda en `promedio` el resultado de la operación `(valores_rh[rh_padre] + valores_rh[rh_madre]) / 2`.
    promedio = (valores_rh[rh_padre] + valores_rh[rh_madre]) / 2
    # Evalúa `promedio > 0` y ejecuta el bloque si resulta verdadero.
    if promedio > 0:
        # Devuelve `'+'` como resultado de la función.
        return '+'
    # Evalúa `promedio < 0` y ejecuta el bloque si resulta verdadero.
    if promedio < 0:
        # Devuelve `'-'` como resultado de la función.
        return '-'
    # Devuelve `'Neutro'` como resultado de la función.
    return 'Neutro'

# Declara la función `pedir_datos_progenitor` y comienza su definición.
def pedir_datos_progenitor(nombre_progenitor, genero_progenitor):
# "Cabrón, no me copies el código original de ©IzanDragoMorato"
    """Recoge y valida los rasgos del progenitor para poder usarlos después en la simulación."""
    # Llama a `print` para mostrar información en la salida.
    print(f'\n=== CONFIGURACIÓN DE GENES Y RASGOS DEL {nombre_progenitor.upper()} ===')
    # Guarda en `cromosomas` un diccionario con las entradas indicadas.
    cromosomas = {}
    # Guarda en `cromosomas['sangre']` un diccionario con las entradas indicadas.
    cromosomas['sangre'] = {'grupo': pedir_grupo_sanguineo(nombre_progenitor), 'rh': pedir_factor_rh(nombre_progenitor)}
    # Guarda en `poderes_guia` un diccionario con las entradas indicadas.
    poderes_guia = {1: 'Oxígeno', 2: 'Hidrógeno', 3: 'Nitrógeno', 4: 'Calcio', 5: 'Carbono', 6: 'Clorofila', 7: 'Electrón', 8: 'Metales', 9: 'Líquido', 10: 'Sólido', 11: 'Gaseoso', 12: 'Plasma', 13: 'Psíquico', 14: 'Sodio', 15: 'Protón (Pelo)', 16: 'Neutrón (Piel)', 17: 'Uranio', 18: 'Frío', 19: 'Calor (Ojos)', 20: 'Corporal', 21: 'Materia', 22: 'Anti materia'}
    # Recorre `range(1, 23)` y asigna cada elemento a `i`.
    for i in range(1, 23):
        # Guarda en `nombre_poder` el resultado de llamar a `poderes_guia.get`.
        nombre_poder = poderes_guia.get(i, 'Desconocido')
        # Llama a `print` para mostrar información en la salida.
        print(f'\n--- Configurando Cromosoma {i} (Poder: {nombre_poder}) ---')
        # Repite el bloque mientras se cumpla la condición `True`.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        while True:
            # Guarda en `poder_input` el resultado de llamar a `input(f'¿Cromosoma {i} ({nombre_poder}) de {nombre_progenitor} negativo o positivo (0/1)?: ').strip`.
            poder_input = input(f'¿Cromosoma {i} ({nombre_poder}) de {nombre_progenitor} negativo o positivo (0/1)?: ').strip()
            # Evalúa `poder_input in ['0', '1']` y ejecuta el bloque si resulta verdadero.
            if poder_input in ['0', '1']:
                # Termina inmediatamente el bucle actual.
                break
            # Llama a `print` para mostrar información en la salida.
            print('Entrada inválida. Introduce solo 0 o 1.')
        # Repite el bloque mientras se cumpla la condición `True`.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        while True:
            # Recoge la combinación de genes que se usará en la herencia.
            # Guarda en `genes_input` el resultado de llamar a `input(f'¿Cromosoma {i} ({nombre_poder}) de {nombre_progenitor}? (AB, Ab, aB, ab): ').strip`.
            genes_input = input(f'¿Cromosoma {i} ({nombre_poder}) de {nombre_progenitor}? (AB, Ab, aB, ab): ').strip()
            # Evalúa `genes_input in ['AB', 'Ab', 'aB', 'ab']` y ejecuta el bloque si resulta verdadero.
            if genes_input in ['AB', 'Ab', 'aB', 'ab']:
                # Termina inmediatamente el bucle actual.
                break
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Llama a `print` para mostrar información en la salida.
            print('Entrada inválida. Introduce una combinación exacta (AB, Ab, aB o ab).')
        # Guarda en `cromosomas[i]` un diccionario con las entradas indicadas.
        cromosomas[i] = {'genes': genes_input, 'poder': int(poder_input)}
    # Llama a `print` para mostrar información en la salida.
    print(f'\n--- HISTORIAL DE SÍNDROMES Y TRASTORNOS DE {nombre_progenitor.upper()} ---')
    # Guarda en `sindromes_progenitor` una lista vacía.
    sindromes_progenitor = []
    # Declara la función `preguntar_sindrome` y comienza su definición.
    def preguntar_sindrome(nombre_sindrome):
        """Reutiliza la misma entrada binaria para cada pregunta de historial."""
        # Repite el bloque mientras se cumpla la condición `True`.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        while True:
            # Guarda en `resp` el resultado de llamar a `input(f'¿Tiene {nombre_sindrome}? (0 = No, 1 = Sí): ').strip`.
            resp = input(f'¿Tiene {nombre_sindrome}? (0 = No, 1 = Sí): ').strip()
            # Evalúa `resp in ['0', '1']` y ejecuta el bloque si resulta verdadero.
            if resp in ['0', '1']:
                # Devuelve `int(resp) == 1` como resultado de la función.
                return int(resp) == 1
            # Llama a `print` para mostrar información en la salida.
            print('Entrada inválida. Introduce 0 o 1.')
    # Evalúa `preguntar_sindrome('Síndrome de Down')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Síndrome de Down'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Síndrome de Down')
    # Evalúa `preguntar_sindrome('Síndrome de Edwards')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Síndrome de Edwards'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Síndrome de Edwards')
    # Evalúa `preguntar_sindrome('Síndrome de Patau')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Síndrome de Patau'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Síndrome de Patau')
    # Evalúa `preguntar_sindrome('Síndrome del Maullido de Gato (Cri du Chat)')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Síndrome del Maullido de Gato (Cri du Chat)'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Cri du Chat')
    # Evalúa `preguntar_sindrome('Síndrome de Wolf-Hirschhorn')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Síndrome de Wolf-Hirschhorn'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Wolf-Hirschhorn')
    # Evalúa `preguntar_sindrome('Síndrome de Williams')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Síndrome de Williams'):
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Williams')
    # Guarda en `tiene_pw` el resultado de llamar a `preguntar_sindrome`.
    tiene_pw = preguntar_sindrome('Síndrome de Prader-Willi')
    # Evalúa `tiene_pw` y ejecuta el bloque si resulta verdadero.
    if tiene_pw:
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Prader-Willi')
    # Evalúa `preguntar_sindrome('Síndrome de Angelman')` si las condiciones anteriores fueron falsas.
    elif preguntar_sindrome('Síndrome de Angelman'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Angelman')
    # Evalúa `preguntar_sindrome('Nulisomía')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Nulisomía'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Nulisomía')
    # Evalúa `preguntar_sindrome('Doble Monosomía')` y ejecuta el bloque si resulta verdadero.
    if preguntar_sindrome('Doble Monosomía'):
        # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
        sindromes_progenitor.append('Doble Monosomía')
    # Guarda en `rasgos_biologicos` una colección construida a partir de los elementos que cumplen su condición.
    rasgos_biologicos = [
        # Completa la expresión con `nombre for nombre in RASGOS_BIOLOGICOS` para calcular el valor que necesita la instrucción.
        nombre for nombre in RASGOS_BIOLOGICOS
        # Evalúa `preguntar_sindrome(nombre)` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome(nombre)
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    ]
    # Evalúa `genero_progenitor == 'M'` y ejecuta el bloque si resulta verdadero.
    if genero_progenitor == 'M':
        # Evalúa `preguntar_sindrome('Síndrome de Klinefelter')` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome('Síndrome de Klinefelter'):
            # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
            sindromes_progenitor.append('Klinefelter')
        # Evalúa `preguntar_sindrome('Condición Intersexual')` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome('Condición Intersexual'):
            # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
            sindromes_progenitor.append('Intersexual')
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Evalúa `preguntar_sindrome('Síndrome de Turner')` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome('Síndrome de Turner'):
            # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
            sindromes_progenitor.append('Turner')
        # Evalúa `preguntar_sindrome('Síndrome Triple X')` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome('Síndrome Triple X'):
            # Llama a `sindromes_progenitor.append` para añadir un elemento a una lista.
            sindromes_progenitor.append('Triple X')
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Llama a `print` para mostrar información en la salida.
    print(f'\n--- VARIANTES ADICIONALES DE {nombre_progenitor.upper()} ---')
    # Guarda en `neurovariantes` una colección construida a partir de los elementos que cumplen su condición.
    neurovariantes = [variante for variante in ('TEA', 'TDA', 'TDH') if preguntar_sindrome(variante)]
    # Guarda en `tiene_ludopathy` el resultado de llamar a `preguntar_sindrome`.
    tiene_ludopathy = preguntar_sindrome('ludopathy')
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Recoge el tipo de diabetes, si existe, usando las opciones numeradas.
        # Guarda en `diabetes_input` el resultado de llamar a `input('¿Tiene diabetes? (0 = No, 1 = Tipo A, 2 = Tipo B, 3 = Otros tipos): ').strip`.
        diabetes_input = input('¿Tiene diabetes? (0 = No, 1 = Tipo A, 2 = Tipo B, 3 = Otros tipos): ').strip()
        # Evalúa `diabetes_input in ('0', '1', '2', '3')` y ejecuta el bloque si resulta verdadero.
        if diabetes_input in ('0', '1', '2', '3'):
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce 0, 1, 2 o 3.')
    # Guarda en `tipo_diabetes` el resultado de `{'0': None, '1': 'A', '2': 'B', '3': 'Otros tipos'}[diabetes_input]`.
    tipo_diabetes = {'0': None, '1': 'A', '2': 'B', '3': 'Otros tipos'}[diabetes_input]
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Guarda en `dioptria_input` el resultado de llamar a `input('Dioptrías del progenitor (0 = Ninguna, 1-10 = nivel; 10 = casi ciego): ').strip`.
        dioptria_input = input('Dioptrías del progenitor (0 = Ninguna, 1-10 = nivel; 10 = casi ciego): ').strip()
        # Evalúa `dioptria_input.isdigit() and 0 <= int(dioptria_input) <= 10` y ejecuta el bloque si resulta verdadero.
        if dioptria_input.isdigit() and 0 <= int(dioptria_input) <= 10:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce un número del 0 al 10.')
    # Guarda en `nivel_dioptria` el resultado de `int(dioptria_input) or None`.
    nivel_dioptria = int(dioptria_input) or None
    # Guarda en `tiene_gafas` el resultado de llamar a `preguntar_sindrome`.
    tiene_gafas = preguntar_sindrome('usa gafas')
    # Guarda en `omnisciencia` el resultado de `preguntar_sindrome('omnisciencia') if genero_progenitor == 'M' else False`.
    omnisciencia = preguntar_sindrome('omnisciencia') if genero_progenitor == 'M' else False
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `adicciones` una colección construida a partir de los elementos que cumplen su condición.
    adicciones = [
        # Completa la expresión con `nombre for nombre in ADICCIONES_PROBABILIDADES` para calcular el valor que necesita la instrucción.
        nombre for nombre in ADICCIONES_PROBABILIDADES
        # Evalúa `preguntar_sindrome(f'antecedentes de {nombre}')` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome(f'antecedentes de {nombre}')
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    ]
    # Guarda en `opciones_entidad` un diccionario con las entradas indicadas.
    opciones_entidad = {'0': None, '1': 'Anticristo', '2': 'DIOS'}
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Permite marcar al progenitor como entidad especial o dejarlo normal.
        # Guarda en `entidad_input` el resultado de llamar a `input(f'¿{nombre_progenitor} es una entidad especial? (0 = No, 1 = Anticristo, 2 = DIOS): ').strip`.
        entidad_input = input(
            # Completa los argumentos de la llamada a `input(f'¿{nombre_progenitor} es una entidad especial? (0 = No, 1 = Anticristo, 2 = DIOS): ').strip`.
            f'¿{nombre_progenitor} es una entidad especial? '
            # Completa los argumentos de la llamada a `input(f'¿{nombre_progenitor} es una entidad especial? (0 = No, 1 = Anticristo, 2 = DIOS): ').strip`.
            '(0 = No, 1 = Anticristo, 2 = DIOS): '
        # Completa los argumentos de la llamada a `input(f'¿{nombre_progenitor} es una entidad especial? (0 = No, 1 = Anticristo, 2 = DIOS): ').strip`.
        ).strip()
        # Evalúa `entidad_input in opciones_entidad` y ejecuta el bloque si resulta verdadero.
        if entidad_input in opciones_entidad:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce 0, 1 o 2.')
    # Guarda en `entidad_especial` el resultado de `opciones_entidad[entidad_input]`.
    entidad_especial = opciones_entidad[entidad_input]
    # Llama a `print` para mostrar información en la salida.
    print(f'\n--- Rasgos Físicos del {nombre_progenitor} ---')
    # Guarda en `colores_pelo_validos` el resultado de llamar a `list`.
    colores_pelo_validos = list(COLORES_PELO)
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Elige un color de pelo de los valores admitidos por el simulador.
        # Guarda en `pelo` el resultado de llamar a `input(f"Color de pelo de {nombre_progenitor} ({', '.join(colores_pelo_validos)}): ").strip().capitalize`.
        pelo = input(f"Color de pelo de {nombre_progenitor} ({', '.join(colores_pelo_validos)}): ").strip().capitalize()
        # Evalúa `pelo in colores_pelo_validos` y ejecuta el bloque si resulta verdadero.
        if pelo in colores_pelo_validos:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Opción inválida. Elige uno de la lista.')
    # Guarda en `colores_piel_validos` el resultado de llamar a `list`.
    colores_piel_validos = list(TONOS_PIEL)
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Elige un tono de piel de los valores admitidos por el simulador.
        # Guarda en `piel` el resultado de llamar a `input(f"Color de piel de {nombre_progenitor} ({', '.join(colores_piel_validos)}): ").strip().capitalize`.
        piel = input(f"Color de piel de {nombre_progenitor} ({', '.join(colores_piel_validos)}): ").strip().capitalize()
        # Evalúa `piel in colores_piel_validos` y ejecuta el bloque si resulta verdadero.
        if piel in colores_piel_validos:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Opción inválida. Elige uno de la lista.')
    # Guarda en `colores_ojos_validos` el resultado de llamar a `list`.
    colores_ojos_validos = list(COLORES_OJOS)
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Elige un color de ojos válido y normaliza la respuesta.
        # Guarda en `ojos` el resultado de llamar a `input(f"Color de ojos de {nombre_progenitor} ({', '.join(colores_ojos_validos)}): ").strip().capitalize`.
        ojos = input(
            # Completa los argumentos de la llamada a `input(f"Color de ojos de {nombre_progenitor} ({', '.join(colores_ojos_validos)}): ").strip().capitalize`.
            f"Color de ojos de {nombre_progenitor} "
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            f"({', '.join(colores_ojos_validos)}): "
        # Completa los argumentos de la llamada a `input(f"Color de ojos de {nombre_progenitor} ({', '.join(colores_ojos_validos)}): ").strip().capitalize`.
        ).strip().capitalize()
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `ojos in colores_ojos_validos or ojos in ['Marron oscuro']` y ejecuta el bloque si resulta verdadero.
        if ojos in colores_ojos_validos or ojos in ['Marron oscuro']:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Opción inválida. Elige uno de la lista.')
    # Guarda en `cromosomas['fenotipo']` un diccionario con las entradas indicadas.
    cromosomas['fenotipo'] = {
        # Registra `'pelo'` junto con el valor asociado a esa clave en `cromosomas['fenotipo']`.
        'pelo': pelo, 'piel': piel, 'ojos': ojos,
        # Ejecuta `generar_detalles_fenotipo` con los valores indicados y obtiene su resultado.
        **generar_detalles_fenotipo(),
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    }
    # Guarda en `cromosomas['sindromes']` el resultado de `sindromes_progenitor`.
    cromosomas['sindromes'] = sindromes_progenitor
    # Guarda en `cromosomas['rasgos_biologicos']` el resultado de `rasgos_biologicos`.
    cromosomas['rasgos_biologicos'] = rasgos_biologicos
    # Guarda en `cromosomas['adicciones']` el resultado de `adicciones`.
    cromosomas['adicciones'] = adicciones
    # Guarda en `cromosomas['condiciones_salud']` una colección construida a partir de los elementos que cumplen su condición.
    cromosomas['condiciones_salud'] = [
        # Completa la expresión con `nombre for nombre in CONDICIONES_SALUD_PROBABILIDADES` para calcular el valor que necesita la instrucción.
        nombre for nombre in CONDICIONES_SALUD_PROBABILIDADES
        # Evalúa `preguntar_sindrome(f'{nombre} (mecánica ficticia)')` y ejecuta el bloque si resulta verdadero.
        if preguntar_sindrome(f'{nombre} (mecánica ficticia)')
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    ]
    # Guarda en `cromosomas['entidad_especial']` el resultado de `entidad_especial`.
    cromosomas['entidad_especial'] = entidad_especial
    # Guarda en `cromosomas['variantes']` un diccionario con las entradas indicadas.
    cromosomas['variantes'] = {'neurovariantes': neurovariantes, 'ludopathy': tiene_ludopathy, 'diabetes': tipo_diabetes, 'dioptria': nivel_dioptria, 'gafas': tiene_gafas, 'omnisciencia': omnisciencia}
    # Devuelve `cromosomas` como resultado de la función.
    return cromosomas

# Declara la función `heredar_genoma` y comienza su definición.
def heredar_genoma(padre, madre, genero):
    """Mezcla alelos con reglas aleatorias simplificadas propias de este simulador."""
    # Guarda en `genoma` un diccionario con las entradas indicadas.
    genoma = {}
    # Guarda en `origenes` un diccionario con las entradas indicadas.
    origenes = {}
    # En los cromosomas 1-22 se toma un alelo de cada progenitor.
    # Recorre `range(1, 23)` y asigna cada elemento a `cromosoma`.
    for cromosoma in range(1, 23):
        # Guarda en `genes_padre` el resultado de `padre[cromosoma]['genes']`.
        genes_padre = padre[cromosoma]['genes']
        # Guarda en `genes_madre` el resultado de `madre[cromosoma]['genes']`.
        genes_madre = madre[cromosoma]['genes']
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `random.choice((True, False))` y ejecuta el bloque si resulta verdadero.
        if random.choice((True, False)):
            # Guarda en `(alelo_a, alelo_b)` una tupla con los elementos indicados.
            alelo_a, alelo_b = genes_padre[0], genes_madre[1]
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `(alelo_a, alelo_b)` una tupla con los elementos indicados.
            alelo_a, alelo_b = genes_madre[0], genes_padre[1]
        # Guarda en `genes_hijo` el resultado de llamar a `''.join`.
        genes_hijo = ''.join(sorted((alelo_a, alelo_b), key=str.lower))
        # Guarda en `genoma[cromosoma]` el resultado de `genes_hijo`.
        genoma[cromosoma] = genes_hijo
        # Guarda en `origenes[cromosoma]` el valor fijo `'Padre y Madre'`.
        origenes[cromosoma] = 'Padre y Madre'
    # El cromosoma 23 sigue la regla de sexo definida por este simulador.
    # Guarda en `genoma[23]` el resultado de `padre[23]['genes'] if genero == 'F' else madre[23]['genes']`.
    genoma[23] = padre[23]['genes'] if genero == 'F' else madre[23]['genes']
    # Guarda en `origenes[23]` el resultado de `'Padre' if genero == 'F' else 'Madre'`.
    origenes[23] = 'Padre' if genero == 'F' else 'Madre'
    # Devuelve `(genoma, origenes)` como resultado de la función.
    return (genoma, origenes)

# Declara la función `determinar_rasgos_hijo` y comienza su definición.
def determinar_rasgos_hijo(padre, madre):
    """Calcula el pelo (Cr 15), la piel (Cr 16) y los ojos (Cr 19) según las reglas indicadas"""
    # Guarda en `p_pelo` el resultado de `padre['fenotipo']['pelo']`.
    p_pelo = padre['fenotipo']['pelo']
    # Guarda en `m_pelo` el resultado de `madre['fenotipo']['pelo']`.
    m_pelo = madre['fenotipo']['pelo']
    # Guarda en `p_piel` el resultado de `padre['fenotipo']['piel']`.
    p_piel = padre['fenotipo']['piel']
    # Guarda en `m_piel` el resultado de `madre['fenotipo']['piel']`.
    m_piel = madre['fenotipo']['piel']
    # Guarda en `p_ojos` el resultado de `padre['fenotipo']['ojos']`.
    p_ojos = padre['fenotipo']['ojos']
    # Guarda en `m_ojos` el resultado de `madre['fenotipo']['ojos']`.
    m_ojos = madre['fenotipo']['ojos']
    # Evalúa `p_piel == 'Albino' and m_piel == 'Albino'` y ejecuta el bloque si resulta verdadero.
    if p_piel == 'Albino' and m_piel == 'Albino':
        # Guarda en `rand_val` el resultado de llamar a `random.randint`.
        rand_val = random.randint(1, 100)
        # Evalúa `rand_val <= 40` y ejecuta el bloque si resulta verdadero.
        if rand_val <= 40:
            # Guarda en `piel_hijo` el resultado de llamar a `random.choice`.
            piel_hijo = random.choice(['Blanco', 'Crema'])
        # Evalúa `rand_val <= 65` si las condiciones anteriores fueron falsas.
        elif rand_val <= 65:
            # Guarda en `piel_hijo` el resultado de llamar a `random.choice`.
            piel_hijo = random.choice(['Marron', 'Oscuro'])
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `rand_val <= 75` si las condiciones anteriores fueron falsas.
        elif rand_val <= 75:
            # Guarda en `piel_hijo` el valor fijo `'Albino'`.
            piel_hijo = 'Albino'
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `piel_hijo` el valor fijo `'Mestizo'`.
            piel_hijo = 'Mestizo'
    # Evalúa `random.randint(1, 100000) == 1` si las condiciones anteriores fueron falsas.
    elif random.randint(1, 100000) == 1:
        # Guarda en `piel_hijo` el valor fijo `'Albino'`.
        piel_hijo = 'Albino'
    # Evalúa `p_piel != m_piel and random.randint(1, 10) == 1` si las condiciones anteriores fueron falsas.
    elif p_piel != m_piel and random.randint(1, 10) == 1:
        # Guarda en `piel_hijo` el valor fijo `'Mestizo'`.
        piel_hijo = 'Mestizo'
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Guarda en `piel_hijo` el resultado de llamar a `random.choice`.
        piel_hijo = random.choice([p_piel, m_piel])
    # Evalúa `piel_hijo == 'Albino'` y ejecuta el bloque si resulta verdadero.
    if piel_hijo == 'Albino':
        # Guarda en `pelo_hijo` el valor fijo `'Blanco'`.
        pelo_hijo = 'Blanco'
        # Guarda en `ojos_hijo` el valor fijo `'Rojo'`.
        ojos_hijo = 'Rojo'
        # Devuelve `(pelo_hijo, piel_hijo, ojos_hijo)` como resultado de la función.
        return (pelo_hijo, piel_hijo, ojos_hijo)
    # Evalúa `p_pelo == 'Albino' and m_pelo == 'Albino'` y ejecuta el bloque si resulta verdadero.
    if p_pelo == 'Albino' and m_pelo == 'Albino':
        # Guarda en `rand_val` el resultado de llamar a `random.randint`.
        rand_val = random.randint(1, 100)
        # Evalúa `rand_val <= 25` y ejecuta el bloque si resulta verdadero.
        if rand_val <= 25:
            # Guarda en `pelo_hijo` el valor fijo `'Castaño'`.
            pelo_hijo = 'Castaño'
        # Evalúa `rand_val <= 50` si las condiciones anteriores fueron falsas.
        elif rand_val <= 50:
            # Guarda en `pelo_hijo` el valor fijo `'Rubio'`.
            pelo_hijo = 'Rubio'
        # Evalúa `rand_val <= 60` si las condiciones anteriores fueron falsas.
        elif rand_val <= 60:
            # Guarda en `pelo_hijo` el valor fijo `'Albino'`.
            pelo_hijo = 'Albino'
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `pelo_hijo` el resultado de llamar a `random.choice`.
            pelo_hijo = random.choice(['Negro', 'Rojo', 'Naranja'])
    # Evalúa `random.randint(1, 10000) == 1` si las condiciones anteriores fueron falsas.
    elif random.randint(1, 10000) == 1:
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `pelo_hijo` el valor fijo `'Rojo'`.
        pelo_hijo = 'Rojo'
    # Evalúa `p_pelo == 'Castaño' and m_pelo == 'Castaño' and (random.randint(1, 5000) <= 1)` si las condiciones anteriores fueron falsas.
    elif p_pelo == 'Castaño' and m_pelo == 'Castaño' and (random.randint(1, 5000) <= 1):
        # Guarda en `pelo_hijo` el valor fijo `'Rubio'`.
        pelo_hijo = 'Rubio'
    # Evalúa `p_pelo == 'Rubio' and m_pelo == 'Rubio' and (random.randint(1, 4000) <= 1)` si las condiciones anteriores fueron falsas.
    elif p_pelo == 'Rubio' and m_pelo == 'Rubio' and (random.randint(1, 4000) <= 1):
        # Guarda en `pelo_hijo` el valor fijo `'Castaño'`.
        pelo_hijo = 'Castaño'
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Guarda en `pelo_hijo` el resultado de llamar a `random.choice`.
        pelo_hijo = random.choice([p_pelo, m_pelo])
    # Evalúa `random.randint(1, 100) == 1` y ejecuta el bloque si resulta verdadero.
    if random.randint(1, 100) == 1:
        # Guarda en `pelo_hijo` el valor fijo `'Naranja'`.
        pelo_hijo = 'Naranja'
    # Guarda en `restringidos` una lista con los elementos indicados.
    restringidos = ['Verde', 'Pardo', 'Azul']
    # Evalúa `p_ojos in restringidos and m_ojos in restringidos` y ejecuta el bloque si resulta verdadero.
    if p_ojos in restringidos and m_ojos in restringidos:
        # Guarda en `opciones_disponibles` una lista con los elementos indicados.
        opciones_disponibles = ['Azul', 'Verde', 'Pardo', 'Rojo', 'Blancos']
        # Guarda en `ojos_hijo` el resultado de llamar a `random.choice`.
        ojos_hijo = random.choice(opciones_disponibles)
    # Evalúa `p_ojos == 'Pardo' and m_ojos == 'Pardo' and (random.randint(1, 5000) <= 1)` si las condiciones anteriores fueron falsas.
    elif p_ojos == 'Pardo' and m_ojos == 'Pardo' and (random.randint(1, 5000) <= 1):
        # Guarda en `ojos_hijo` el valor fijo `'Marron oscuro'`.
        ojos_hijo = 'Marron oscuro'
    # Evalúa `p_ojos in ['Marron oscuro', 'Miel'] or m_ojos in ['Marron oscuro', 'Miel']` si las condiciones anteriores fueron falsas.
    elif p_ojos in ['Marron oscuro', 'Miel'] or m_ojos in ['Marron oscuro', 'Miel']:
        # Evalúa `random.randint(1, 100) <= 10` y ejecuta el bloque si resulta verdadero.
        if random.randint(1, 100) <= 10:
            # Guarda en `r_val` el resultado de llamar a `random.uniform`.
            r_val = random.uniform(0, 10)
            # Evalúa `r_val <= 2` y ejecuta el bloque si resulta verdadero.
            if r_val <= 2:
                # Guarda en `ojos_hijo` el valor fijo `'Azul'`.
                ojos_hijo = 'Azul'
            # Evalúa `r_val <= 5` si las condiciones anteriores fueron falsas.
            elif r_val <= 5:
                # Guarda en `ojos_hijo` el valor fijo `'Verde'`.
                ojos_hijo = 'Verde'
            # Evalúa `r_val <= 8` si las condiciones anteriores fueron falsas.
            elif r_val <= 8:
                # Guarda en `ojos_hijo` el valor fijo `'Pardo'`.
                ojos_hijo = 'Pardo'
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Evalúa `r_val < 9.981` si las condiciones anteriores fueron falsas.
            elif r_val < 9.981:
                # Guarda en `ojos_hijo` el valor fijo `'Rojo'`.
                ojos_hijo = 'Rojo'
            # Evalúa `r_val < 10` si las condiciones anteriores fueron falsas.
            elif r_val < 10:
                # Guarda en `ojos_hijo` el valor fijo `'Blancos'`.
                ojos_hijo = 'Blancos'
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Guarda en `ojos_hijo` el valor fijo `'Ceguera'`.
                ojos_hijo = 'Ceguera'
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `ojos_hijo` el resultado de llamar a `random.choice`.
            ojos_hijo = random.choice([p_ojos, m_ojos])
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Guarda en `ojos_hijo` el resultado de llamar a `random.choice`.
        ojos_hijo = random.choice([p_ojos, m_ojos])
    # Devuelve `(pelo_hijo, piel_hijo, ojos_hijo)` como resultado de la función.
    return (pelo_hijo, piel_hijo, ojos_hijo)

# Declara la función `determinar_nacimiento` y comienza su definición.
def determinar_nacimiento():
    """Calcula el número de hijos y marca los eventos ficticios de gemelos o siameses."""
    # Guarda en `gemelos_identicos` el resultado de `random.randint(1, 2000) in (290, 459)`.
    gemelos_identicos = random.randint(1, 2000) in (290, 459)
    # Guarda en `siameses` el resultado de `random.randint(1, 50000) == 19`.
    siameses = random.randint(1, 50000) == 19
    # Guarda en `numero_hijos` el resultado de `2 if gemelos_identicos or siameses else 1`.
    numero_hijos = 2 if gemelos_identicos or siameses else 1
    # Evalúa `gemelos_identicos` y ejecuta el bloque si resulta verdadero.
    if gemelos_identicos:
        # Recorre `range(3, 10)` y asigna cada elemento a `siguiente_numero`.
        for siguiente_numero in range(3, 10):
            # Evalúa `random.randint(1, 2500) in (6, 9, 2041)` y ejecuta el bloque si resulta verdadero.
            if random.randint(1, 2500) in (6, 9, 2041):
                # Guarda en `numero_hijos` el resultado de `siguiente_numero`.
                numero_hijos = siguiente_numero
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Termina inmediatamente el bucle actual.
                break
        # Evalúa `numero_hijos == 9 and random.randint(1, 7) == 3` y ejecuta el bloque si resulta verdadero.
        if numero_hijos == 9 and random.randint(1, 7) == 3:
            # Guarda en `numero_hijos` el valor fijo `10`.
            numero_hijos = 10
    # Devuelve `(numero_hijos, gemelos_identicos, siameses)` como resultado de la función.
    return (numero_hijos, gemelos_identicos, siameses)
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"

# Declara la función `determinar_dedos_extra` y comienza su definición.
def determinar_dedos_extra():
    """Realiza una tirada independiente para cada mano y pie."""
    # Guarda en `extremidades` una tupla con los elementos indicados.
    extremidades = ('mano izquierda', 'mano derecha', 'pie izquierdo', 'pie derecho')
    # Devuelve `[extremidad for extremidad in extremidades if random.randint(1, 700) == 1]` como resultado de la función.
    return [extremidad for extremidad in extremidades if random.randint(1, 700) == 1]

# Declara la función `determinar_evento_steven` y comienza su definición.
def determinar_evento_steven():
    """Comprueba el evento excepcional de Steven."""
    # Devuelve `random.randint(1, 4934993) == 1` como resultado de la función.
    return random.randint(1, 4934993) == 1

# Declara la función `determinar_piel_al_reves` y comienza su definición.
def determinar_piel_al_reves():
    """Genera la mutación extremadamente rara y comprueba su supervivencia."""
    # Evalúa `random.randint(1, 249294992499) != 1` y ejecuta el bloque si resulta verdadero.
    if random.randint(1, 249294992499) != 1:
        # Devuelve `(False, None, None)` como resultado de la función.
        return (False, None, None)
    # Guarda en `tirada_supervivencia` el resultado de llamar a `random.randint`.
    tirada_supervivencia = random.randint(1, 2000000)
    # Guarda en `sobrevive` el resultado de `tirada_supervivencia == 18`.
    sobrevive = tirada_supervivencia == 18
    # Devuelve `(True, tirada_supervivencia, sobrevive)` como resultado de la función.
    return (True, tirada_supervivencia, sobrevive)

# Declara la función `simular_hijo_interactivo` y comienza su definición.
def simular_hijo_interactivo():
    """Coordina las preguntas, tiradas aleatorias, cálculo de rasgos y creación del informe."""
    # Llama a `print` para mostrar información en la salida.
    print('BIENVENIDO AL SIMULADOR GENÉTICO INTERACTIVO ')
    # Recopila calendario, progenitores y lugar para decidir identidad y nacionalidad.
    # Guarda en `fecha_concepcion` el resultado de llamar a `pedir_fecha_concepcion`.
    fecha_concepcion = pedir_fecha_concepcion()
    # Guarda en `(mes_gestacion, dias_gestacion)` el resultado de llamar a `determinar_gestacion`.
    mes_gestacion, dias_gestacion = determinar_gestacion()
    # Guarda en `fecha_nacimiento` el resultado de la operación `fecha_concepcion + timedelta(days=dias_gestacion)`.
    fecha_nacimiento = fecha_concepcion + timedelta(days=dias_gestacion)
    # Guarda en `minuto_nacimiento` el resultado de llamar a `random.randint`.
    minuto_nacimiento = random.randint(0, 23 * 60 + 59)
    # Guarda en `hora_nacimiento` el resultado de llamar a `hora`.
    hora_nacimiento = hora(minuto_nacimiento // 60, minuto_nacimiento % 60)
    # Guarda en `signo_zodiacal` el resultado de llamar a `determinar_signo_zodiacal`.
    signo_zodiacal = determinar_signo_zodiacal(fecha_nacimiento)
    # Guarda en `pais_padre` el resultado de llamar a `pedir_pais`.
    pais_padre = pedir_pais('padre')
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `pais_madre` el resultado de llamar a `pedir_pais`.
    pais_madre = pedir_pais('madre')
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # La generación determina qué reglas de localidad pueden aplicarse.
        # Guarda en `generacion_input` el resultado de llamar a `input('Generación del bebé (1 = primera generación; golden baby desde la 4): ').strip`.
        generacion_input = input(
            # Completa los argumentos de la llamada a `input('Generación del bebé (1 = primera generación; golden baby desde la 4): ').strip`.
            'Generación del bebé (1 = primera generación; golden baby desde la 4): '
        # Completa los argumentos de la llamada a `input('Generación del bebé (1 = primera generación; golden baby desde la 4): ').strip`.
        ).strip()
        # Evalúa `generacion_input.isdigit() and int(generacion_input) >= 1` y ejecuta el bloque si resulta verdadero.
        if generacion_input.isdigit() and int(generacion_input) >= 1:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce un número entero mayor o igual a 1.')
    # Guarda en `generacion_bebe` el resultado de llamar a `int`.
    generacion_bebe = int(generacion_input)
    # Guarda en `nombre_padre` el resultado de llamar a `pedir_nombre_padre`.
    nombre_padre = pedir_nombre_padre()
    # Guarda en `nombre_madre` el resultado de llamar a `pedir_nombre_madre`.
    nombre_madre = pedir_nombre_madre()
    # Guarda en `apellido_padre` el resultado de llamar a `pedir_apellido`.
    apellido_padre = pedir_apellido('padre')
    # Guarda en `apellido_madre` el resultado de llamar a `pedir_apellido`.
    apellido_madre = pedir_apellido('madre')
    # Guarda en `pais_hijo` el resultado de llamar a `determinar_pais_hijo`.
    pais_hijo = determinar_pais_hijo(pais_padre, pais_madre)
    # Guarda en `localidad_nacimiento` el resultado de llamar a `determinar_localidad_nacimiento`.
    localidad_nacimiento = determinar_localidad_nacimiento(
        # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
        pais_hijo,
        # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
        generacion=generacion_bebe - 1,
        # Completa los argumentos de la llamada a `determinar_localidad_nacimiento`.
        es_primer_personaje=generacion_bebe == 1,
    # Cierra la llamada a `determinar_localidad_nacimiento`.
    # Cierra la llamada a `determinar_localidad_nacimiento`.
    )
    # Guarda en `nace_en_atlantis` el resultado de `localidad_nacimiento == 'Atlantis'`.
    nace_en_atlantis = localidad_nacimiento == 'Atlantis'
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `nacionalidad_hijo` el resultado de `'ATL' if nace_en_atlantis else 'TER' if localidad_nacimiento == 'Espacio' else pais_hijo`.
    nacionalidad_hijo = 'ATL' if nace_en_atlantis else 'TER' if localidad_nacimiento == 'Espacio' else pais_hijo
    # Los datos parentales alimentan la herencia sanguínea, física y genética.
    # Guarda en `padre_base` el resultado de llamar a `pedir_datos_progenitor`.
    padre_base = pedir_datos_progenitor('padre', 'M')
    # Guarda en `madre_base` el resultado de llamar a `pedir_datos_progenitor`.
    madre_base = pedir_datos_progenitor('madre', 'F')
    # Guarda en `genotipo_padre_biologico` el resultado de llamar a `crear_genotipo_biologico_fundador`.
    genotipo_padre_biologico = crear_genotipo_biologico_fundador(
        'M', pais_padre, padre_base['rasgos_biologicos']
    # Cierra la llamada a `crear_genotipo_biologico_fundador`.
    # Cierra la llamada a `crear_genotipo_biologico_fundador`.
    )
    # Guarda en `genotipo_madre_biologico` el resultado de llamar a `crear_genotipo_biologico_fundador`.
    genotipo_madre_biologico = crear_genotipo_biologico_fundador(
        'F', pais_madre, madre_base['rasgos_biologicos']
    # Cierra la llamada a `crear_genotipo_biologico_fundador`.
    # Cierra la llamada a `crear_genotipo_biologico_fundador`.
    )
    # Guarda en `grupo_sanguineo_hijo` el resultado de llamar a `determinar_grupo_sanguineo`.
    grupo_sanguineo_hijo = determinar_grupo_sanguineo(padre_base['sangre']['grupo'], madre_base['sangre']['grupo'])
    # Guarda en `rh_hijo` el resultado de llamar a `determinar_rh_hijo`.
    rh_hijo = determinar_rh_hijo(padre_base['sangre']['rh'], madre_base['sangre']['rh'])
    # Guarda en `tiene_sindrome_padres` el resultado de `len(padre_base['sindromes']) > 0 or len(madre_base['sindromes']) > 0`.
    tiene_sindrome_padres = len(padre_base['sindromes']) > 0 or len(madre_base['sindromes']) > 0
    # Guarda en `genero_hijo` el resultado de llamar a `random.choice`.
    genero_hijo = random.choice(['M', 'F'])
    # Guarda en `sexo_cromosomico_hijo` el resultado de `genero_hijo`.
    sexo_cromosomico_hijo = genero_hijo
    # Guarda en `c23_binario` el resultado de `'Masc 1' if genero_hijo == 'M' else 'Fem 0'`.
    c23_binario = 'Masc 1' if genero_hijo == 'M' else 'Fem 0'
    # Guarda en `(nombre_personaje, pais_origen_nombre, tiene_segundo_nombre)` el resultado de llamar a `generar_nombre_hijo`.
    nombre_personaje, pais_origen_nombre, tiene_segundo_nombre = generar_nombre_hijo(genero_hijo, pais_padre, pais_madre, nombre_padre, apellido_padre, apellido_madre)
    # Guarda en `es_steven` el resultado de llamar a `determinar_evento_steven`.
    es_steven = determinar_evento_steven()
    # Evalúa `es_steven` y ejecuta el bloque si resulta verdadero.
    if es_steven:
        # Guarda en `nombre_personaje` el valor fijo `'Steven Steven Steven'`.
        nombre_personaje = 'Steven Steven Steven'
    # Guarda en `apodo_personaje` el resultado de llamar a `obtener_apodo`.
    apodo_personaje = obtener_apodo(
        # Completa los argumentos de la llamada a `obtener_apodo`.
        nombre_personaje, apellido_padre, f'{apellido_padre} {apellido_madre}'
    # Cierra la llamada a `obtener_apodo`.
    # Cierra la llamada a `obtener_apodo`.
    )
    # Evalúa `apodo_personaje` y ejecuta el bloque si resulta verdadero.
    if apodo_personaje:
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `nombre_personaje` el resultado de `f'{nombre_personaje}, {apodo_personaje}'`.
        nombre_personaje = f'{nombre_personaje}, {apodo_personaje}'
    # Guarda en `(tiene_piel_al_reves, tirada_supervivencia_piel, sobrevive_piel_al_reves)` el resultado de llamar a `determinar_piel_al_reves`.
    tiene_piel_al_reves, tirada_supervivencia_piel, sobrevive_piel_al_reves = determinar_piel_al_reves()
    # Guarda en `(numero_hijos, gemelos_identicos, siameses)` el resultado de llamar a `determinar_nacimiento`.
    numero_hijos, gemelos_identicos, siameses = determinar_nacimiento()
    # Guarda en `entidad_especial_hijo` el resultado de llamar a `determinar_entidad_especial`.
    entidad_especial_hijo = determinar_entidad_especial()
    # Guarda en `entidades_parentales` una tupla con los elementos indicados.
    entidades_parentales = (
        # Añade este elemento a la estructura de datos `entidades_parentales`.
        padre_base['entidad_especial'], madre_base['entidad_especial']
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Guarda en `hay_progenitor_especial` el resultado de llamar a `any`.
    hay_progenitor_especial = any(entidades_parentales)
    # Guarda en `roles_nacimiento` el resultado de `asignar_roles_nacimiento_multiple(numero_hijos, entidades_parentales) if hay_progenitor_especial else [None] * numero_hijos`.
    roles_nacimiento = (
        # Ejecuta `asignar_roles_nacimiento_multiple` con los valores indicados y obtiene su resultado.
        asignar_roles_nacimiento_multiple(numero_hijos, entidades_parentales)
        # Evalúa `hay_progenitor_especial else [None] * numero_hijos` y ejecuta el bloque si resulta verdadero.
        if hay_progenitor_especial else [None] * numero_hijos
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Guarda en `indice_hijo_representado` el resultado de `random.randint(1, numero_hijos) if hay_progenitor_especial else 1`.
    indice_hijo_representado = (
        # Ejecuta `random.randint` con los valores indicados y obtiene su resultado.
        random.randint(1, numero_hijos) if hay_progenitor_especial else 1
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Guarda en `rol_nacimiento` el resultado de `roles_nacimiento[indice_hijo_representado - 1]`.
    rol_nacimiento = roles_nacimiento[indice_hijo_representado - 1]
    # Guarda en `entidad_progenitora` el resultado de `'DIOS' if 'DIOS' in entidades_parentales else next((entidad for entidad in entidades_parentales if entidad), None)`.
    entidad_progenitora = (
        'DIOS' if 'DIOS' in entidades_parentales
        # Ejecuta `next` con los valores indicados y obtiene su resultado.
        else next((entidad for entidad in entidades_parentales if entidad), None)
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Guarda en `rasgos_especiales` una lista vacía.
    rasgos_especiales = []
    # Guarda en `es_inmortal` el valor fijo `False`.
    es_inmortal = False
    # Guarda en `adicciones` el resultado de llamar a `generar_adicciones`.
    adicciones = generar_adicciones((
        # Completa los argumentos de la llamada a `generar_adicciones`.
        padre_base['adicciones'], madre_base['adicciones']
    # Completa los argumentos de la llamada a `generar_adicciones`.
    ))
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `extremidades_con_dedo_extra` el resultado de llamar a `determinar_dedos_extra`.
    extremidades_con_dedo_extra = determinar_dedos_extra()
    # Prepara los 23 cromosomas en el formato que requieren las reglas hereditarias.
    # Guarda en `padre` una colección construida a partir de los elementos que cumplen su condición.
    padre = {i: padre_base[i] for i in range(1, 23)}
    # Guarda en `madre` una colección construida a partir de los elementos que cumplen su condición.
    madre = {i: madre_base[i] for i in range(1, 23)}
    # Guarda en `padre[23]` un diccionario con las entradas indicadas.
    padre[23] = {'genes': 'AB' if genero_hijo == 'M' else 'ab', 'poder': 1 if genero_hijo == 'M' else 0}
    # Guarda en `madre[23]` un diccionario con las entradas indicadas.
    madre[23] = {'genes': 'AB' if genero_hijo == 'F' else 'ab', 'poder': 0 if genero_hijo == 'M' else 1}
    # Guarda en `madre_tiene_poder_global` el resultado de llamar a `any`.
    madre_tiene_poder_global = any((madre[i]['poder'] == 1 for i in range(1, 23)))
    # Calcula el genoma y deriva los rasgos físicos de ambos progenitores.
    # Guarda en `(genoma_hijo, origen_genoma)` el resultado de llamar a `heredar_genoma`.
    genoma_hijo, origen_genoma = heredar_genoma(padre, madre, genero_hijo)
    # Guarda en `(pelo_hijo, piel_hijo, ojos_hijo)` el resultado de llamar a `determinar_rasgos_hijo`.
    pelo_hijo, piel_hijo, ojos_hijo = determinar_rasgos_hijo(padre_base, madre_base)
    # Evalúa `numero_hijos > 1 and random.randint(1, 100) <= 80` y ejecuta el bloque si resulta verdadero.
    if numero_hijos > 1 and random.randint(1, 100) <= 80:
        # Guarda en `rasgo_a_cambiar` el resultado de llamar a `random.choice`.
        rasgo_a_cambiar = random.choice(['pelo', 'piel', 'ojos'])
        # Evalúa `rasgo_a_cambiar == 'pelo'` y ejecuta el bloque si resulta verdadero.
        if rasgo_a_cambiar == 'pelo':
            # Guarda en `pelo_hijo` el resultado de llamar a `random.choice`.
            pelo_hijo = random.choice(COLORES_PELO)
        # Evalúa `rasgo_a_cambiar == 'piel'` si las condiciones anteriores fueron falsas.
        elif rasgo_a_cambiar == 'piel':
            # Guarda en `piel_hijo` el resultado de llamar a `random.choice`.
            piel_hijo = random.choice(TONOS_PIEL)
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `ojos_hijo` el resultado de llamar a `random.choice`.
            ojos_hijo = random.choice(COLORES_OJOS)
    # Guarda en `tiene_segunda_cabeza_siamesa` el resultado de `es_steven`.
    tiene_segunda_cabeza_siamesa = es_steven
    # Evalúa `es_steven` y ejecuta el bloque si resulta verdadero.
    if es_steven:
        # Guarda en `pelo_hijo` el valor fijo `'Negro'`.
        pelo_hijo = 'Negro'
        # Guarda en `piel_hijo` el valor fijo `'Negro'`.
        piel_hijo = 'Negro'
        # Guarda en `ojos_hijo` el valor fijo `'Blancos'`.
        ojos_hijo = 'Blancos'
    # Evalúa `tiene_piel_al_reves` y ejecuta el bloque si resulta verdadero.
    if tiene_piel_al_reves:
        # Guarda en `piel_hijo` el valor fijo `'Al revés'`.
        piel_hijo = 'Al revés'
    # Guarda en `detalles_fenotipo` el resultado de llamar a `generar_detalles_fenotipo`.
    detalles_fenotipo = generar_detalles_fenotipo(padre_base, madre_base)
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Guarda en `poderes_naturales` una lista vacía.
    poderes_naturales = []
    # Guarda en `poderes_activos` el resultado de llamar a `set`.
    poderes_activos = set()
    # Guarda en `cromosomas_mutados_positivos` el resultado de llamar a `set`.
    cromosomas_mutados_positivos = set()
    # Evalúa poderes por cromosoma y mantiene los activos sin duplicados.
    # Recorre `range(1, 24)` y asigna cada elemento a `i`.
    for i in range(1, 24):
        # Evalúa `i == 23` y ejecuta el bloque si resulta verdadero.
        if i == 23:
            # Llama a `poderes_naturales.append` para añadir un elemento a una lista.
            poderes_naturales.append(f'Cromosoma 23: {obtener_nombre_poder(23, genero_hijo)}')
        # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
        else:
            # Guarda en `(tiene_poder, es_poder_nuevo, mutacion_positiva)` el resultado de llamar a `evaluar_poder_cromosomico`.
            tiene_poder, es_poder_nuevo, mutacion_positiva = evaluar_poder_cromosomico(i, padre, madre, genoma_hijo)
            # Evalúa `mutacion_positiva` y ejecuta el bloque si resulta verdadero.
            if mutacion_positiva:
                # Llama a `cromosomas_mutados_positivos.add` para incorporar un elemento a un conjunto.
                cromosomas_mutados_positivos.add(i)
            # Evalúa `tiene_poder` y ejecuta el bloque si resulta verdadero.
            if tiene_poder:
                # Guarda en `detalle_poder` el resultado de `' (poder nuevo, 3%)' if es_poder_nuevo else ''`.
                detalle_poder = ' (poder nuevo, 3%)' if es_poder_nuevo else ''
                # Llama a `poderes_naturales.append` para añadir un elemento a una lista.
                poderes_naturales.append(f'Cromosoma {i}: {obtener_nombre_poder(i, genero_hijo)}{detalle_poder}')
                # Llama a `poderes_activos.add` para incorporar un elemento a un conjunto.
                poderes_activos.add(i)
    # Evalúa `nace_en_atlantis` y ejecuta el bloque si resulta verdadero.
    if nace_en_atlantis:
        # Llama a `poderes_naturales.append` para añadir un elemento a una lista.
        poderes_naturales.append('Poder de nacimiento: POSEIDÓN')
    # Evalúa `rol_nacimiento in {'Singularidad', 'Arcángel', 'Rey Divino Infernal'}` y ejecuta el bloque si resulta verdadero.
    if rol_nacimiento in {'Singularidad', 'Arcángel', 'Rey Divino Infernal'}:
        # Guarda en `poderes_activos` el resultado de llamar a `set`.
        poderes_activos = set(range(1, 23))
        # Guarda en `poderes_naturales` una colección construida a partir de los elementos que cumplen su condición.
        poderes_naturales = [
            # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
            f'Cromosoma {numero}: {obtener_nombre_poder(numero, genero_hijo)}'
            # Recorre `range(1, 23)` y asigna cada elemento a `numero`.
            for numero in range(1, 23)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
    # Evalúa `rol_nacimiento == 'Singularidad'` y ejecuta el bloque si resulta verdadero.
    if rol_nacimiento == 'Singularidad':
        # Guarda en `rasgos_especiales` una lista con los elementos indicados.
        rasgos_especiales = ['Singularidad', 'Inmortalidad']
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `es_inmortal` el valor fijo `True`.
        es_inmortal = True
        # Guarda en `tiene_segunda_cabeza_siamesa` el valor fijo `False`.
        tiene_segunda_cabeza_siamesa = False
        # Evalúa `tiene_piel_al_reves` y ejecuta el bloque si resulta verdadero.
        if tiene_piel_al_reves:
            # Guarda en `piel_hijo` el resultado de llamar a `random.choice`.
            piel_hijo = random.choice((
                # Completa los argumentos de la llamada a `random.choice`.
                padre_base['fenotipo']['piel'], madre_base['fenotipo']['piel']
            # Completa los argumentos de la llamada a `random.choice`.
            ))
            # Guarda en `tiene_piel_al_reves` el valor fijo `False`.
            tiene_piel_al_reves = False
    # Evalúa `rol_nacimiento == 'Arcángel'` si las condiciones anteriores fueron falsas.
    elif rol_nacimiento == 'Arcángel':
        # Guarda en `rasgos_especiales` una lista con los elementos indicados.
        rasgos_especiales = ['Arcángel']
    # Evalúa `rol_nacimiento == 'Rey Divino Infernal'` si las condiciones anteriores fueron falsas.
    elif rol_nacimiento == 'Rey Divino Infernal':
        # Guarda en `rasgos_especiales` una lista con los elementos indicados.
        rasgos_especiales = ['Rey Divino Infernal']
    # Guarda en `(mutaciones, poderes_mutantes)` el resultado de llamar a `evaluar_mutaciones`.
    mutaciones, poderes_mutantes = evaluar_mutaciones(
        # Completa los argumentos de la llamada a `evaluar_mutaciones`.
        genero_hijo, tiene_sindrome_padres
    # Cierra la llamada a `evaluar_mutaciones`.
    # Cierra la llamada a `evaluar_mutaciones`.
    )
    # Guarda en `(genero_hijo, es_intersexual, cambio_genero_simulado)` el resultado de llamar a `aplicar_reglas_genero_simulado`.
    genero_hijo, es_intersexual, cambio_genero_simulado = (
        # Ejecuta `aplicar_reglas_genero_simulado` con los valores indicados y obtiene su resultado.
        aplicar_reglas_genero_simulado(genero_hijo, mutaciones)
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Guarda en `c23_binario` el resultado de `{'M': 'Masc 1', 'F': 'Fem 0', 'N': 'Neutro (simulación)'}[genero_hijo]`.
    c23_binario = {
        # Registra `'M'` junto con el valor asociado a esa clave en `c23_binario`.
        'M': 'Masc 1',
        # Registra `'F'` junto con el valor asociado a esa clave en `c23_binario`.
        'F': 'Fem 0',
        # Registra `'N'` junto con el valor asociado a esa clave en `c23_binario`.
        'N': 'Neutro (simulación)',
    # Añade este elemento a la estructura de datos `c23_binario`.
    }[genero_hijo]
    # Guarda en `poderes_naturales[-1]` el resultado de `f'Cromosoma 23: {obtener_nombre_poder(23, genero_hijo)}'`.
    poderes_naturales[-1] = (
        # Ejecuta `obtener_nombre_poder` con los valores indicados y obtiene su resultado.
        f'Cromosoma 23: {obtener_nombre_poder(23, genero_hijo)}'
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Guarda en `genotipo_biologico_hijo` el resultado de llamar a `heredar_genotipo_biologico`.
    genotipo_biologico_hijo = heredar_genotipo_biologico(
        # Completa los argumentos de la llamada a `heredar_genotipo_biologico`.
        sexo_cromosomico_hijo, genotipo_padre_biologico,
        # Completa los argumentos de la llamada a `heredar_genotipo_biologico`.
        genotipo_madre_biologico,
        # Completa los argumentos de la llamada a `heredar_genotipo_biologico`.
        pais_hijo, {pais_padre: 0.5, pais_madre: 0.5}
    # Cierra la llamada a `heredar_genotipo_biologico`.
    # Cierra la llamada a `heredar_genotipo_biologico`.
    )
    # Guarda en `(rasgos_biologicos, poderes_biologicos)` el resultado de llamar a `evaluar_rasgos_biologicos`.
    rasgos_biologicos, poderes_biologicos = evaluar_rasgos_biologicos(
        # Completa los argumentos de la llamada a `evaluar_rasgos_biologicos`.
        sexo_cromosomico_hijo, genotipo_biologico_hijo
    # Cierra la llamada a `evaluar_rasgos_biologicos`.
    # Cierra la llamada a `evaluar_rasgos_biologicos`.
    )
    # Llama a `mutaciones.extend` para añadir varios elementos a una lista.
    mutaciones.extend(rasgos_biologicos)
    # Llama a `poderes_mutantes.extend` para añadir varios elementos a una lista.
    poderes_mutantes.extend(poderes_biologicos)
    # Repite el bloque mientras se cumpla la condición `True`.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` siga siendo verdadera.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    # Repite el bloque mientras `True` sea verdadero.
    while True:
        # Confirma si el árbol conocido de ambos progenitores es español.
        # Guarda en `respuesta_pedigri` el resultado de llamar a `input('¿Todo el árbol genealógico conocido de ambos progenitores es español? (0 = No/No se sabe, 1 = Sí): ').strip`.
        respuesta_pedigri = input(
            # Completa los argumentos de la llamada a `input('¿Todo el árbol genealógico conocido de ambos progenitores es español? (0 = No/No se sabe, 1 = Sí): ').strip`.
            '¿Todo el árbol genealógico conocido de ambos progenitores es español? '
            # Completa los argumentos de la llamada a `input('¿Todo el árbol genealógico conocido de ambos progenitores es español? (0 = No/No se sabe, 1 = Sí): ').strip`.
            '(0 = No/No se sabe, 1 = Sí): '
        # Completa los argumentos de la llamada a `input('¿Todo el árbol genealógico conocido de ambos progenitores es español? (0 = No/No se sabe, 1 = Sí): ').strip`.
        ).strip()
        # Evalúa `respuesta_pedigri in {'0', '1'}` y ejecuta el bloque si resulta verdadero.
        if respuesta_pedigri in {'0', '1'}:
            # Termina inmediatamente el bucle actual.
            break
        # Llama a `print` para mostrar información en la salida.
        print('Entrada inválida. Introduce 0 o 1.')
    # Guarda en `tiene_pedigri_espanol` el resultado de `respuesta_pedigri == '1' and generacion_bebe >= 4`.
    tiene_pedigri_espanol = (
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Completa la expresión con `respuesta_pedigri == '1' and generacion_bebe >= 4` para calcular el valor que necesita la instrucción.
        respuesta_pedigri == '1' and generacion_bebe >= 4
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Evalúa `tiene_pedigri_espanol` y ejecuta el bloque si resulta verdadero.
    if tiene_pedigri_espanol:
        # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
        poderes_mutantes.append('Golden baby')
    # Evalúa `es_steven` y ejecuta el bloque si resulta verdadero.
    if es_steven:
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append('Evento excepcional de Steven')
        # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
        poderes_mutantes.append('Steven')
    # Evalúa `tiene_piel_al_reves` y ejecuta el bloque si resulta verdadero.
    if tiene_piel_al_reves:
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append('Piel al revés')
    # Guarda en `(mutaciones_especiales, poderes_especiales, tiene_omnisciencia)` el resultado de llamar a `determinar_variantes_especiales`.
    mutaciones_especiales, poderes_especiales, tiene_omnisciencia = determinar_variantes_especiales(sexo_cromosomico_hijo, padre_base, madre_base)
    # Llama a `mutaciones.extend` para añadir varios elementos a una lista.
    mutaciones.extend(mutaciones_especiales)
    # Llama a `poderes_mutantes.extend` para añadir varios elementos a una lista.
    poderes_mutantes.extend(poderes_especiales)
    # Guarda en `tipo_cancer` el resultado de llamar a `determinar_tipo_cancer`.
    tipo_cancer = determinar_tipo_cancer(genero_hijo)
    # Evalúa `tipo_cancer` y ejecuta el bloque si resulta verdadero.
    if tipo_cancer:
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append(tipo_cancer)
    # Guarda en `(trastorno_tid, poder_tid)` el resultado de llamar a `determinar_tid`.
    trastorno_tid, poder_tid = determinar_tid()
    # Guarda en `personalidades_tid` una lista vacía.
    personalidades_tid = []
    # Evalúa `trastorno_tid` y ejecuta el bloque si resulta verdadero.
    if trastorno_tid:
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append(trastorno_tid)
        # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
        poderes_mutantes.append(poder_tid)
        # Guarda en `personalidades_tid` el resultado de llamar a `generar_personalidades_tid`.
        personalidades_tid = generar_personalidades_tid(
            # Completa los argumentos de la llamada a `generar_personalidades_tid`.
            poderes_activos, genero_hijo
        # Cierra la llamada a `generar_personalidades_tid`.
        # Cierra la llamada a `generar_personalidades_tid`.
        )
    # Guarda en `condiciones_salud` el resultado de llamar a `generar_condiciones_salud`.
    condiciones_salud = generar_condiciones_salud((
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Completa los argumentos de la llamada a `generar_condiciones_salud`.
        padre_base['condiciones_salud'],
        # Completa los argumentos de la llamada a `generar_condiciones_salud`.
        madre_base['condiciones_salud'],
    # Completa los argumentos de la llamada a `generar_condiciones_salud`.
    ))
    # Guarda en `(_, _, resumen_vista)` el resultado de llamar a `determinar_dioptrias`.
    _, _, resumen_vista = determinar_dioptrias(padre_base, madre_base, ojos_hijo)
    # Evalúa `tiene_enfermedad_genetica(mes_gestacion)` y ejecuta el bloque si resulta verdadero.
    if tiene_enfermedad_genetica(mes_gestacion):
        # Llama a `mutaciones.append` para añadir un elemento a una lista.
        mutaciones.append('Posible enfermedad genética (probabilidad adicional del 5% por gestación no novemesina)')
    # Evalúa `rol_nacimiento == 'Singularidad'` y ejecuta el bloque si resulta verdadero.
    if rol_nacimiento == 'Singularidad':
        # Guarda en `mutaciones` una lista vacía.
        mutaciones = []
        # Guarda en `poderes_mutantes` el resultado de llamar a `sorted`.
        poderes_mutantes = sorted(
            # Completa los argumentos de la llamada a `sorted`.
            PODERES_MUTANTES_CONOCIDOS | {'Singularidad', 'Inmortalidad'}
        # Cierra la llamada a `sorted`.
        # Cierra la llamada a `sorted`.
        )
        # Llama a `genoma_hijo.update` para actualizar las entradas de una estructura.
        genoma_hijo.update({numero: 'AB' for numero in range(1, 23)})
        # Ejecuta `cromosomas_mutados_positivos.clear` con los valores indicados y obtiene su resultado.
        cromosomas_mutados_positivos.clear()
        # Guarda en `rasgos_biologicos` una lista vacía.
        rasgos_biologicos = []
        # Guarda en `adicciones` una lista vacía.
        adicciones = []
        # Guarda en `tipo_cancer` el valor fijo `None`.
        tipo_cancer = None
        # Guarda en `resumen_vista` el valor fijo `'Vista perfecta'`.
        resumen_vista = 'Vista perfecta'
    # Evalúa `rol_nacimiento == 'Arcángel'` si las condiciones anteriores fueron falsas.
    elif rol_nacimiento == 'Arcángel':
        # Llama a `poderes_mutantes.append` para añadir un elemento a una lista.
        poderes_mutantes.append('Arcángel')
    # Evalúa `rol_nacimiento == 'Rey Divino Infernal'` si las condiciones anteriores fueron falsas.
    elif rol_nacimiento == 'Rey Divino Infernal':
        # Guarda en `poderes_mutantes` el resultado de llamar a `sorted`.
        poderes_mutantes = sorted(
            # Completa los argumentos de la llamada a `sorted`.
            TODOS_LOS_PODERES
            # Completa los argumentos de la llamada a `sorted`.
            | {'Rey Divino Infernal', 'Nulificación de cromosomas'}
        # Cierra la llamada a `sorted`.
        # Cierra la llamada a `sorted`.
        )
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `entidad_progenitora == 'DIOS'` y ejecuta el bloque si resulta verdadero.
        if entidad_progenitora == 'DIOS':
            # Llama a `poderes_mutantes.extend` para añadir varios elementos a una lista.
            poderes_mutantes.extend(('Cristo', 'Convertir agua en vino'))
            # Guarda en `adicciones` el resultado de llamar a `sorted`.
            adicciones = sorted({*adicciones, 'alcohol'})
    # Guarda en `reconocimientos` el resultado de llamar a `determinar_reconocimientos`.
    reconocimientos = determinar_reconocimientos(genero_hijo, fecha_nacimiento, poderes_activos, genoma_hijo, tiene_autismo_y_tea='Autismo' in mutaciones_especiales and 'TEA' in mutaciones_especiales)
    # Genera el documento de identidad según la nacionalidad ya resuelta.
    # Calcula el documento del bebé usando su nacionalidad ya determinada.
    # Guarda en `(tipo_documento, numero_documento)` el resultado de llamar a `generar_documento`.
    tipo_documento, numero_documento = generar_documento(nacionalidad_hijo)
    # Evalúa `tiene_omnisciencia` y ejecuta el bloque si resulta verdadero.
    if tiene_omnisciencia:
        # Llama a `reconocimientos.append` para añadir un elemento a una lista.
        reconocimientos.append('Vegetta GOD: omnisciencia')
    # Guarda en `texto_guardar` una lista vacía.
    texto_guardar = []
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'FICHA GENÉTICA: {nombre_personaje}')
    # Guarda en `genero_texto` el resultado de `{'M': 'Masculino', 'F': 'Femenino', 'N': 'Neutro (intersexual)'}[genero_hijo]`.
    genero_texto = {
        # Registra `'M'` junto con el valor asociado a esa clave en `genero_texto`.
        'M': 'Masculino',
        # Registra `'F'` junto con el valor asociado a esa clave en `genero_texto`.
        'F': 'Femenino',
        # Registra `'N'` junto con el valor asociado a esa clave en `genero_texto`.
        'N': 'Neutro (intersexual)',
    # Añade este elemento a la estructura de datos `genero_texto`.
    }[genero_hijo]
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Género obtenido: {genero_texto}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        'Capacidad reproductiva en esta simulación: '
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        + ('No' if es_intersexual or cambio_genero_simulado else 'Sí')
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # Evalúa `cambio_genero_simulado` y ejecuta el bloque si resulta verdadero.
    if cambio_genero_simulado:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            'Cambio de género simulado (1 entre 1.000.000; sin reproducción)'
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Evalúa `es_intersexual` y ejecuta el bloque si resulta verdadero.
    if es_intersexual:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            'Género neutro por condición intersexual simulada; '
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            'sin reproducción en el motor.'
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Configuración Cromosoma 23: {c23_binario}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        f"Rasgos físicos -> Pelo: {pelo_hijo} "
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        f"({detalles_fenotipo['textura_pelo']}) | Piel: {piel_hijo} | "
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        f"Ojos: {ojos_hijo} ({detalles_fenotipo['forma_ojos']}) | "
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        f"Heterocromía: {'Sí' if detalles_fenotipo['heterocromia'] else 'No'}"
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        'Pecas: ' + (', '.join(detalles_fenotipo['pecas']) or 'Ninguna')
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        'Lunares: ' + (', '.join(detalles_fenotipo['lunares']) or 'Ninguno')
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        'Marcas de nacimiento: '
        # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
        + (', '.join(detalles_fenotipo['marcas_nacimiento']) or 'Ninguna')
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Evalúa `tiene_piel_al_reves` y ejecuta el bloque si resulta verdadero.
    if tiene_piel_al_reves:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(f"Evento de piel al revés: dado de 2.000.000 caras = {tirada_supervivencia_piel}; {('sobrevive' if sobrevive_piel_al_reves else 'no sobrevive')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('Dedos extra: ' + (', '.join(extremidades_con_dedo_extra) if extremidades_con_dedo_extra else 'ninguno'))
    # Evalúa `tiene_segunda_cabeza_siamesa` y ejecuta el bloque si resulta verdadero.
    if tiene_segunda_cabeza_siamesa:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('Rasgo especial: segunda cabeza siamesa')
    # Evalúa `es_steven` y ejecuta el bloque si resulta verdadero.
    if es_steven:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('Evento especial: Steven (probabilidad 1 entre 4.934.993)')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Vista: {resumen_vista}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"Fecha de concepción: {fecha_concepcion.strftime('%d/%m/%Y')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Gestación: {mes_gestacion} meses ({dias_gestacion} días)')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"Fecha estimada de nacimiento: {fecha_nacimiento.strftime('%d/%m/%Y')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"Hora de nacimiento: {hora_nacimiento.strftime('%H:%M')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Signo zodiacal: {signo_zodiacal}')
    # Guarda en `lugar_nacimiento` el resultado de `localidad_nacimiento if localidad_nacimiento in {'Atlantis', 'Espacio', 'EDEN'} else f'{localidad_nacimiento}, {formatear_pais(pais_hijo)}'`.
    lugar_nacimiento = (
        # Completa la expresión con `localidad_nacimiento` para calcular el valor que necesita la instrucción.
        localidad_nacimiento
        # Evalúa `localidad_nacimiento in {'Atlantis', 'Espacio', 'EDEN'}` y ejecuta el bloque si resulta verdadero.
        if localidad_nacimiento in {'Atlantis', 'Espacio', 'EDEN'}
        # Ejecuta `formatear_pais` con los valores indicados y obtiene su resultado.
        else f'{localidad_nacimiento}, {formatear_pais(pais_hijo)}'
    # Cierra la estructura compuesta que se inició en las líneas anteriores.
    )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Lugar de nacimiento: {lugar_nacimiento}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'País del padre: {formatear_pais(pais_padre)}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'País de la madre: {formatear_pais(pais_madre)}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Nacionalidad del hijo/a: {formatear_pais(nacionalidad_hijo)}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Documento: {tipo_documento} | Número: {numero_documento}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"Origen del nombre: {formatear_pais(pais_origen_nombre)} ({('segundo nombre incluido' if tiene_segundo_nombre else 'sin segundo nombre')})")
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'Grupo sanguíneo y Rh: {grupo_sanguineo_hijo} ({rh_hijo})')
    # Guarda en `nombres_nacimiento` un diccionario con las entradas indicadas.
    nombres_nacimiento = {1: 'hijo/a único/a', 2: 'gemelos', 3: 'trillizos idénticos', 4: 'cuatrillizos idénticos', 5: 'quintillizos idénticos', 6: 'sextillizos idénticos', 7: 'septillizos idénticos', 8: 'octillizos idénticos', 9: 'nonellizos idénticos', 10: 'decillizos idénticos'}
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"Número de hijos: {numero_hijos} ({(nombres_nacimiento[numero_hijos] if numero_hijos in nombres_nacimiento else 'múltiples')})")
    # Evalúa `hay_progenitor_especial` y ejecuta el bloque si resulta verdadero.
    if hay_progenitor_especial:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f'Bebé representado: {indice_hijo_representado} de {numero_hijos}'
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            'Roles de la camada: '
            # Ejecuta `'; '.join` con los valores indicados y obtiene su resultado.
            + '; '.join(
                # Completa los argumentos de la llamada a `'; '.join`.
                f'{indice}: {rol}'
                # Recorre `enumerate(roles_nacimiento, 1)` y asigna cada elemento a `indice, rol`.
                for indice, rol in enumerate(roles_nacimiento, 1)
            # Cierra la llamada a `'; '.join`.
            # Cierra la llamada a `'; '.join`.
            )
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Evalúa `entidad_especial_hijo` y ejecuta el bloque si resulta verdadero.
    if entidad_especial_hijo:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(f'Entidad especial: {entidad_especial_hijo}')
    # Evalúa `rasgos_especiales` y ejecuta el bloque si resulta verdadero.
    if rasgos_especiales:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(f'Rasgo especial: {", ".join(rasgos_especiales)}')
    # Evalúa `es_inmortal` y ejecuta el bloque si resulta verdadero.
    if es_inmortal:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('Inmortal: Sí')
    # Evalúa `adicciones` y ejecuta el bloque si resulta verdadero.
    if adicciones:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            f'Conductas/adicciones simuladas (no diagnóstico): {", ".join(adicciones)}'
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Evalúa `gemelos_identicos` y ejecuta el bloque si resulta verdadero.
    if gemelos_identicos:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('Nacimiento: gemelos idénticos')
    # Evalúa `siameses` y ejecuta el bloque si resulta verdadero.
    if siameses:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('Nacimiento: siameses')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"¿Algún padre aportó historial de síndromes?: {('Sí (+12% mutación)' if tiene_sindrome_padres else 'No')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        'Rasgos biológicos heredados: '
        # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
        + (', '.join(rasgos_biologicos) or 'Ninguno')
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # Evalúa `tiene_pedigri_espanol` y ejecuta el bloque si resulta verdadero.
    if tiene_pedigri_espanol:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f'Poder especial por ascendencia: Golden baby '
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f'(generación {generacion_bebe})'
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(
        # Completa los argumentos de la llamada a `texto_guardar.append`.
        'Condiciones de salud simuladas (no diagnóstico): '
        # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
        + (', '.join(condiciones_salud) or 'Ninguna')
    # Cierra la llamada a `texto_guardar.append`.
    # Cierra la llamada a `texto_guardar.append`.
    )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"¿La madre tenía poder base activo?: {('Sí' if madre_tiene_poder_global else 'No')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('\n[DATOS DEL PADRE]')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Rasgos: Pelo={padre_base['fenotipo']['pelo']}, Piel={padre_base['fenotipo']['piel']}, Ojos={padre_base['fenotipo']['ojos']}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'  Nombre: {nombre_padre}')
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'  Apellido: {apellido_padre}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Síndromes del Padre: {(', '.join(padre_base['sindromes']) if padre_base['sindromes'] else 'Ninguno')}")
    # Evalúa `padre_base['entidad_especial']` y ejecuta el bloque si resulta verdadero.
    if padre_base['entidad_especial']:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f"  Entidad especial del Padre: {padre_base['entidad_especial']}"
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Evalúa `padre_base['adicciones']` y ejecuta el bloque si resulta verdadero.
    if padre_base['adicciones']:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f"  Conductas/adicciones simuladas (no diagnóstico): "
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            f"{', '.join(padre_base['adicciones'])}"
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Variantes del Padre: {', '.join(padre_base['variantes']['neurovariantes']) or 'Ninguna'}; ludopathy={('Sí' if padre_base['variantes']['ludopathy'] else 'No')}; diabetes={padre_base['variantes']['diabetes'] or 'No'}; dioptrías={padre_base['variantes']['dioptria'] or 'Ninguna'}; gafas={('Sí' if padre_base['variantes']['gafas'] else 'No')}; omnisciencia={('Sí' if padre_base['variantes']['omnisciencia'] else 'No')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Grupo sanguíneo y Rh: {padre_base['sangre']['grupo']} ({padre_base['sangre']['rh']})")
    # Recorre `range(1, 24)` y asigna cada elemento a `i`.
    for i in range(1, 24):
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(f"  Cr {i:02d}: Genes=[{padre[i]['genes']}] Poder=[{padre[i]['poder']}]")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('\n[DATOS DE LA MADRE]')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Rasgos: Pelo={madre_base['fenotipo']['pelo']}, Piel={madre_base['fenotipo']['piel']}, Ojos={madre_base['fenotipo']['ojos']}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'  Nombre: {nombre_madre}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f'  Apellido: {apellido_madre}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Síndromes de la Madre: {(', '.join(madre_base['sindromes']) if madre_base['sindromes'] else 'Ninguna')}")
    # Evalúa `madre_base['entidad_especial']` y ejecuta el bloque si resulta verdadero.
    if madre_base['entidad_especial']:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f"  Entidad especial de la Madre: {madre_base['entidad_especial']}"
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Evalúa `madre_base['adicciones']` y ejecuta el bloque si resulta verdadero.
    if madre_base['adicciones']:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            f"  Conductas/adicciones simuladas (no diagnóstico): "
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            f"{', '.join(madre_base['adicciones'])}"
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Variantes de la Madre: {', '.join(madre_base['variantes']['neurovariantes']) or 'Ninguna'}; ludopathy={('Sí' if madre_base['variantes']['ludopathy'] else 'No')}; diabetes={madre_base['variantes']['diabetes'] or 'No'}; dioptrías={madre_base['variantes']['dioptria'] or 'Ninguna'}; gafas={('Sí' if madre_base['variantes']['gafas'] else 'No')}")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append(f"  Grupo sanguíneo y Rh: {madre_base['sangre']['grupo']} ({madre_base['sangre']['rh']})")
    # Recorre `range(1, 24)` y asigna cada elemento a `i`.
    for i in range(1, 24):
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(f"  Cr {i:02d}: Genes=[{madre[i]['genes']}] Poder=[{madre[i]['poder']}]")
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('\n[GENOMA FINAL DEL HIJO (Mezcla de Alelos)]')
    # Recorre `range(1, 24)` y asigna cada elemento a `i`.
    for i in range(1, 24):
        # Guarda en `detalle_mutacion` el resultado de `' (+ por mutación, 6%)' if i in cromosomas_mutados_positivos else ''`.
        detalle_mutacion = ' (+ por mutación, 6%)' if i in cromosomas_mutados_positivos else ''
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(f'  Cr {i:02d}: [{genoma_hijo[i]}] (Alelo cruzado, origen parental: {origen_genoma[i]}){detalle_mutacion}')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('\n[PODERES Y AFINIDADES NATURALES]')
    # Evalúa `poderes_naturales` y ejecuta el bloque si resulta verdadero.
    if poderes_naturales:
        # Recorre `poderes_naturales` y asigna cada elemento a `poder`.
        for poder in poderes_naturales:
            # Llama a `texto_guardar.append` para añadir un elemento a una lista.
            texto_guardar.append(f'  - [ACTIVO] {poder}')
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append("  - [NINGUNO] No se cumplieron requisitos binarios o la madre es 'ab'.")
    # Añade mutaciones y eventos especiales a las colecciones del informe final.
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('\n[MUTACIONES Y SÍNDROMES]')
    # Evalúa `mutaciones` y ejecuta el bloque si resulta verdadero.
    if mutaciones:
        # Recorre `mutaciones` y asigna cada elemento a `mut`.
        for mut in mutaciones:
            # Llama a `texto_guardar.append` para añadir un elemento a una lista.
            texto_guardar.append(f'  - {mut}')
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Evalúa `poderes_mutantes` y ejecuta el bloque si resulta verdadero.
        if poderes_mutantes:
            # Llama a `texto_guardar.append` para añadir un elemento a una lista.
            texto_guardar.append('  - PODERES MUTANTES DESPERTADOS:')
            # Recorre `poderes_mutantes` y asigna cada elemento a `pm`.
            for pm in poderes_mutantes:
                # Llama a `texto_guardar.append` para añadir un elemento a una lista.
                texto_guardar.append(f'    * [DESPIERTO] {pm}')
    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
    else:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('  - Genoma estable sin mutaciones.')
    # Evalúa `personalidades_tid` y ejecuta el bloque si resulta verdadero.
    if personalidades_tid:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            '\n[PERSONALIDADES ALTERNATIVAS — MECÁNICA FICTICIA]'
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append(
            # Completa los argumentos de la llamada a `texto_guardar.append`.
            'Cada poder cromosómico se invierte si el D100 da 1, 6, 7, 95 o 99.'
        # Cierra la llamada a `texto_guardar.append`.
        # Cierra la llamada a `texto_guardar.append`.
        )
        # Recorre `personalidades_tid` y asigna cada elemento a `personalidad`.
        for personalidad in personalidades_tid:
            # Llama a `texto_guardar.append` para añadir un elemento a una lista.
            texto_guardar.append(
                # Completa los argumentos de la llamada a `texto_guardar.append`.
                f"  {personalidad['nombre']} "
                # Completa los argumentos de la llamada a `texto_guardar.append`.
                f"(género simulado: {personalidad['genero_simulado']})"
            # Cierra la llamada a `texto_guardar.append`.
            # Cierra la llamada a `texto_guardar.append`.
            )
            # Llama a `texto_guardar.append` para añadir un elemento a una lista.
            texto_guardar.append(
                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                f"    Poderes: {', '.join(personalidad['poderes']) or 'Ninguno'}"
            # Cierra la llamada a `texto_guardar.append`.
            # Cierra la llamada a `texto_guardar.append`.
            )
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('__________')
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
    # Llama a `texto_guardar.extend` para añadir varios elementos a una lista.
    texto_guardar.extend(reconocimientos)
    # Evalúa `fecha_nacimiento == date.today()` y ejecuta el bloque si resulta verdadero.
    if fecha_nacimiento == date.today():
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('¡Feliz cumpleaños!')
    # Evalúa `tipo_cancer` y ejecuta el bloque si resulta verdadero.
    if tipo_cancer:
        # Llama a `texto_guardar.append` para añadir un elemento a una lista.
        texto_guardar.append('tienes cáncer Andy...')
    # Llama a `texto_guardar.append` para añadir un elemento a una lista.
    texto_guardar.append('')
    # Llama a `texto_guardar.extend` para añadir varios elementos a una lista.
    texto_guardar.extend(MENSAJE_CIERRE_FICHA)
    # Guarda en `informe` el resultado de llamar a `'\n'.join`.
    informe = '\n'.join(texto_guardar)
    # Llama a `print` para mostrar información en la salida.
    print(informe)
    # Devuelve `informe` como resultado de la función.
    return informe
# Evalúa `__name__ == '__main__'` y ejecuta el bloque si resulta verdadero.
if __name__ == '__main__':
    # Guarda en `informe_generado` el resultado de llamar a `simular_hijo_interactivo`.
    informe_generado = simular_hijo_interactivo()
    # Guarda en `ruta_home` el resultado de llamar a `os.path.expanduser`.
    ruta_home = os.path.expanduser('~')
    # Guarda en `ruta_escritorio` el resultado de llamar a `os.path.join`.
    ruta_escritorio = os.path.join(ruta_home, 'Desktop', 'personajes_genetica.txt')
    # Inicia el bloque cuyo posible error se gestionará en los manejadores siguientes.
    try:
        # Ejecuta `os.makedirs` con los valores indicados y obtiene su resultado.
        os.makedirs(os.path.dirname(ruta_escritorio), exist_ok=True)
        # Ejecuta el bloque dentro del contexto `open(ruta_escritorio, 'a', encoding='utf-8') as f`.
        with open(ruta_escritorio, 'a', encoding='utf-8') as f:
            # Ejecuta `f.write` con los valores indicados y obtiene su resultado.
            f.write(informe_generado + '\n')
        # Llama a `print` para mostrar información en la salida.
        print(f'\n-Jugando con la genetica, eh?-')
        # Llama a `print` para mostrar información en la salida.
        print(f' ¡1 de casi infinitas de combinaciones posibles! \n')
        # Llama a `print` para mostrar información en la salida.
        print(f'El archivo se ha actualizado correctamente en tu Escritorio.')
        # Llama a `print` para mostrar información en la salida.
        print(f"Ruta: '{ruta_escritorio}'")
        # Llama a `print` para mostrar información en la salida.
        print(f'-Sabes que eres un monstruo? Dr. A. Beanies?-\n')
    # Captura `OSError` y la asigna a `e` para gestionar ese error.
    except OSError as e:
        # Llama a `print` para mostrar información en la salida.
        print(f'\n Error al guardar el archivo: {e}\n')
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
