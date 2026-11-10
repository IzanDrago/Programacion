import random
import string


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
    decimo = (
        (sum(digitos[::2]) * 7 - sum(digitos[1::2])) % 10
    )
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


def generar_documento(pais, semilla=None):
    """Genera un identificador sintético; nunca representa una identidad real."""
    pais = pais.upper()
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
    return _generar_identificador_sintetico(
        rng, "Identificador sintético (formato no oficial)"
    )
