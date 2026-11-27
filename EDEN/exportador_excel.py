"""Helpers compartidos para crear libros XLSX con tablas y nombres únicos."""

import os
import random
import tempfile
from pathlib import Path

from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.filters import AutoFilter
from openpyxl.worksheet.table import Table, TableStyleInfo


MAX_FILAS_EXCEL = 1_048_576
MAX_NUMERO_ARCHIVO = 8_723_943_728_827


def agregar_hoja_tabla(
    libro,
    nombre_hoja,
    encabezados,
    filas,
    nombre_tabla,
    grupos=None,
):
    """Crea una hoja ordenada y añade filtros desplegables a su encabezado."""
    if libro.sheetnames == ["Sheet"] and libro.active.max_row == 1 and libro.active["A1"].value is None:
        hoja = libro.active
        hoja.title = nombre_hoja[:31]
    else:
        hoja = libro.create_sheet(title=nombre_hoja[:31])

    fila_encabezado = 1
    if grupos:
        fila_encabezado = 2
        inicio = 1
        grupo_actual = grupos[0]
        for columna in range(2, len(grupos) + 2):
            grupo_siguiente = grupos[columna - 1] if columna <= len(grupos) else None
            if grupo_siguiente != grupo_actual:
                if columna - inicio > 1:
                    hoja.merge_cells(
                        start_row=1,
                        start_column=inicio,
                        end_row=1,
                        end_column=columna - 1,
                    )
                celda = hoja.cell(row=1, column=inicio, value=grupo_actual)
                celda.font = Font(bold=True, color="FFFFFF")
                celda.fill = PatternFill("solid", fgColor="1F4E78")
                celda.alignment = Alignment(horizontal="center")
                inicio = columna
                grupo_actual = grupo_siguiente

    for columna, encabezado in enumerate(encabezados, 1):
        celda = hoja.cell(row=fila_encabezado, column=columna, value=encabezado)
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="4472C4")
        celda.alignment = Alignment(wrap_text=True, vertical="center")

    for indice, fila in enumerate(filas, fila_encabezado + 1):
        for columna, valor in enumerate(fila, 1):
            if isinstance(valor, str) and len(valor) > 32_767:
                raise ValueError(
                    f"El valor de la fila {indice}, columna {columna} supera "
                    "el máximo de 32.767 caracteres de una celda de Excel."
                )
            celda = hoja.cell(row=indice, column=columna, value=valor)
            if isinstance(valor, str) and valor.startswith("="):
                celda.data_type = "s"
            celda.alignment = Alignment(vertical="top", wrap_text=True)

    ultima_columna = get_column_letter(len(encabezados))
    ultima_fila = max(hoja.max_row, fila_encabezado)
    if filas:
        tabla = Table(
            displayName=nombre_tabla,
            ref=f"A{fila_encabezado}:{ultima_columna}{ultima_fila}",
        )
        tabla.autoFilter = AutoFilter(ref=tabla.ref)
        tabla.tableStyleInfo = TableStyleInfo(
            name="TableStyleMedium2",
            showFirstColumn=False,
            showLastColumn=False,
            showRowStripes=True,
            showColumnStripes=False,
        )
        hoja.add_table(tabla)
    else:
        hoja.auto_filter.ref = f"A{fila_encabezado}:{ultima_columna}{fila_encabezado}"

    hoja.freeze_panes = f"A{fila_encabezado + 1}"
    hoja.sheet_view.showGridLines = False
    hoja.row_dimensions[fila_encabezado].height = 30
    muestras = filas[:100]
    for columna, encabezado in enumerate(encabezados, 1):
        muestra = max(
            len(str(encabezado)),
            min(
                max((len(str(fila[columna - 1])) for fila in muestras), default=0),
                40,
            ),
        )
        hoja.column_dimensions[get_column_letter(columna)].width = min(muestra + 2, 42)
    return hoja


def guardar_libro_unico(libro, prefijo, directorio=None):
    """Guarda el libro con un número aleatorio y reserva el nombre sin sobrescribir."""
    carpeta = Path(directorio) if directorio else Path.home() / "Desktop"
    carpeta.mkdir(parents=True, exist_ok=True)

    temporal = None
    try:
        with tempfile.NamedTemporaryFile(
            prefix=f".{prefijo}_",
            suffix=".xlsx",
            dir=carpeta,
            delete=False,
        ) as archivo_temporal:
            temporal = Path(archivo_temporal.name)
        libro.save(temporal)

        for _ in range(1000):
            numero = random.randint(1, MAX_NUMERO_ARCHIVO)
            destino = carpeta / f"{prefijo}_{numero}.xlsx"
            try:
                os.link(temporal, destino)
            except FileExistsError:
                continue
            return destino

        raise FileExistsError(
            f"No se encontró un nombre XLSX libre para el prefijo {prefijo!r}."
        )
    finally:
        if temporal is not None:
            temporal.unlink(missing_ok=True)
