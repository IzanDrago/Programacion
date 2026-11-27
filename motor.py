"""Motor de simulación, emparejamiento y exportación del árbol familiar."""

# El informe generado se guarda en ~/Escritorio/genoma_familiar_completo.txt
# (en GitHub Codespaces: /home/codespace/Desktop/genoma_familiar_completo.txt).

# Importa `os` para usar ese módulo en este archivo.
import os
# Importa `random` para usar ese módulo en este archivo.
import random
# Importa `textwrap` para usar ese módulo en este archivo.
import textwrap
# Inicia la importación de nombres desde `edeninfinity`.
from edeninfinity import (
    # Incluye `MENSAJE_CIERRE_FICHA` en la importación desde `edeninfinity`.
    MENSAJE_CIERRE_FICHA,
    # Incluye `PAISES_POR_REGION` en la importación desde `edeninfinity`.
    PAISES_POR_REGION,
    # Incluye `formatear_pais` en la importación desde `edeninfinity`.
    formatear_pais,
    # Incluye `obtener_region` en la importación desde `edeninfinity`.
    obtener_region,
# Cierra la lista de nombres importados desde `edeninfinity`.
)
# Importa los nombres de `Personaje` desde `generador`.
from generador import Personaje


# Declara la clase `MotorSimulacion` para agrupar sus datos y operaciones.
class MotorSimulacion:
    """Coordina generaciones, participantes, descendencia y su informe de texto."""

    # Define la constante `POBLACION_INICIAL` con el valor fijo `1024`.
    POBLACION_INICIAL = 1024
    # Define la constante `PROBABILIDAD_MISMO_PAIS_PROTAGONISTA` con el valor fijo `0.33`.
    PROBABILIDAD_MISMO_PAIS_PROTAGONISTA = 0.33
    # Define la constante `PROBABILIDAD_MISMA_REGION_PROTAGONISTA` con el valor fijo `0.33`.
    PROBABILIDAD_MISMA_REGION_PROTAGONISTA = 0.33
    # Define la constante `PROBABILIDAD_MARRUECOS_EXTRA` con el valor fijo `0.03`.
    PROBABILIDAD_MARRUECOS_EXTRA = 0.03
    # Define la constante `ANIOS_POR_PAREJA` con el valor fijo `4`.
    ANIOS_POR_PAREJA = 4
    # Define la constante `PROBABILIDAD_HIJO_ANUAL` con el valor fijo `0.35`.
    PROBABILIDAD_HIJO_ANUAL = 0.35
    # Define la constante `DESCENSO_FERTILIDAD_POR_GENERACION` con el valor fijo `0.01`.
    DESCENSO_FERTILIDAD_POR_GENERACION = 0.01
    # Define la constante `PROBABILIDAD_HIJO_ANUAL_MINIMA` con el valor fijo `0.03`.
    PROBABILIDAD_HIJO_ANUAL_MINIMA = 0.03

    # Declara la función `__init__` y comienza su definición.
    def __init__(self):
    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        """Crea el estado vacío de la partida."""
        # Inicializa el atributo `poblacion` con una lista vacía.
        self.poblacion = []
        # Inicializa el atributo `generacion` con el valor fijo `0`.
        self.generacion = 0
        # Inicializa el atributo `historial_generaciones` con una lista vacía.
        self.historial_generaciones = []  # Guarda listas de personajes por generación
        # Inicializa el atributo `registro_parejas` con una lista vacía.
        self.registro_parejas = []        # Guarda tuplas: (padre, madre, hijo)

    # Declara la función `inicializar_mundo` y comienza su definición.
    def inicializar_mundo(self):
        """Crea la Generación 0 con 1024 personajes de género aleatorio."""
        # Llama a `print` para mostrar información en la salida.
        print("=== INICIALIZANDO SIMULADOR EN EDEN INFINITY ===")
        
        # La primera persona empieza como protagonista; si no es apta se reemplaza.
        # Guarda en `pj_principal` el resultado de llamar a `Personaje`.
        pj_principal = Personaje()
        # Llama a `self.poblacion.append` para añadir un elemento a una lista.
        self.poblacion.append(pj_principal)
        
        # Recorre `range(self.POBLACION_INICIAL - 1)` y asigna cada elemento a `_`.
        for _ in range(self.POBLACION_INICIAL - 1):
            # Guarda en `pais` el resultado de llamar a `self._pais_para_fundador`.
            pais = self._pais_para_fundador(
                # Llama a `random.random` para generar un valor aleatorio.
                pj_principal.pais, random.random()
            # Cierra la llamada a `self._pais_para_fundador`.
            # Cierra la llamada a `self._pais_para_fundador`.
            )
            # Llama a `self.poblacion.append` para añadir un elemento a una lista.
            self.poblacion.append(Personaje(pais=pais))

        # Llama a `self.historial_generaciones.append` para añadir un elemento a una lista.
        self.historial_generaciones.append(list(self.poblacion))
        # Llama a `print` para mostrar información en la salida.
        print(f"\n¡Población inicial fundada! ({len(self.poblacion)} integrantes)")
        # Ejecuta `self.mostrar_poblacion` con los valores indicados y obtiene su resultado.
        self.mostrar_poblacion(self.poblacion)

    # Aplica `@classmethod` a la definición que aparece a continuación.
    @classmethod
    # Declara la función `_pais_para_fundador` y comienza su definición.
    def _pais_para_fundador(cls, pais_protagonista, tirada):
        """Asigna cuotas de país, región y Marruecos al resto de fundadores."""
        # Guarda en `limite_mismo_pais` el resultado de `cls.PROBABILIDAD_MISMO_PAIS_PROTAGONISTA`.
        limite_mismo_pais = cls.PROBABILIDAD_MISMO_PAIS_PROTAGONISTA
        # Guarda en `limite_misma_region` el resultado de la operación `limite_mismo_pais + cls.PROBABILIDAD_MISMA_REGION_PROTAGONISTA`.
        limite_misma_region = (
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Completa la expresión con `limite_mismo_pais + cls.PROBABILIDAD_MISMA_REGION_PROTAGONISTA` para calcular el valor que necesita la instrucción.
            limite_mismo_pais + cls.PROBABILIDAD_MISMA_REGION_PROTAGONISTA
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Evalúa `tirada < limite_mismo_pais` y ejecuta el bloque si resulta verdadero.
        if tirada < limite_mismo_pais:
            # Devuelve `pais_protagonista` como resultado de la función.
            return pais_protagonista
        # Evalúa `tirada < limite_misma_region` y ejecuta el bloque si resulta verdadero.
        if tirada < limite_misma_region:
            # Guarda en `paises_region` el resultado de `PAISES_POR_REGION[obtener_region(pais_protagonista)]`.
            paises_region = PAISES_POR_REGION[obtener_region(pais_protagonista)]
            # Guarda en `opciones_region` el resultado de llamar a `sorted`.
            opciones_region = sorted(paises_region - {pais_protagonista})
            # Devuelve `random.choice(opciones_region) if opciones_region else None` como resultado de la función.
            return random.choice(opciones_region) if opciones_region else None
        # Inicia una condición que continúa en las líneas siguientes.
        # Inicia una condición que continúa en las líneas siguientes.
        if (
            # Comprueba si `pais_protagonista in {'FR', 'ES'}` cumple la condición de pertenencia.
            pais_protagonista in {'FR', 'ES'}
            # Completa la condición de control con `and tirada < limite_misma_region + cls.PROBABILIDAD_MARRUECOS_EXTRA`.
            # Añade este criterio a la condición de control: `and tirada < limite_misma_region + cls.PROBABILIDAD_MARRUECOS_EXTRA`.
            and tirada < limite_misma_region + cls.PROBABILIDAD_MARRUECOS_EXTRA
        # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
        ):
            # Devuelve `'MA'` como resultado de la función.
            return 'MA'
        # Devuelve `None` como resultado de la función.
        return None

    # Aplica `@staticmethod` a la definición que aparece a continuación.
    @staticmethod
    # Declara la función `ordenar_por_genero` y comienza su definición.
    def ordenar_por_genero(personajes):
        """Ordena de forma estable por género e identificador."""
        # Declara el parámetro `personaje` que recibirá la función.
        return sorted(personajes, key=lambda personaje: (personaje.genero, personaje.id))

    # Aplica `@staticmethod` a la definición que aparece a continuación.
    @staticmethod
    # Declara la función `mostrar_poblacion` y comienza su definición.
    def mostrar_poblacion(personajes):
        """Muestra el listado numerado de una generación."""
        # Recorre `enumerate(` y asigna cada elemento a `indice, personaje`.
        for indice, personaje in enumerate(
            # Ejecuta `MotorSimulacion.ordenar_por_genero` con los valores indicados y obtiene su resultado.
            MotorSimulacion.ordenar_por_genero(personajes), 1
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
        ):
            # Guarda en `genero` el resultado de `{'M': 'Masculino', 'F': 'Femenino', 'N': 'Neutro (intersexual)'}[personaje.genero]`.
            genero = {
                # Registra `'M'` junto con el valor asociado a esa clave en `genero`.
                'M': 'Masculino',
                # Registra `'F'` junto con el valor asociado a esa clave en `genero`.
                'F': 'Femenino',
                # Registra `'N'` junto con el valor asociado a esa clave en `genero`.
                'N': 'Neutro (intersexual)',
            # Añade este elemento a la estructura de datos `genero`.
            }[personaje.genero]
            # Llama a `print` para mostrar información en la salida.
            print(
                # Completa los argumentos de la llamada a `print`.
                f"  [{indice:03d}] {genero} | {personaje.nombre_visible} | "
                # Ejecuta `formatear_pais` con los valores indicados y obtiene su resultado.
                f"País: {formatear_pais(personaje.pais)}"
            # Cierra la llamada a `print`.
            # Cierra la llamada a `print`.
            )

    # Declara la función `obtener_candidatos_anteriores` y comienza su definición.
    def obtener_candidatos_anteriores(self):
        """Incluye con un 10% de probabilidad mayores sin descendencia."""
        # Los progenitores con hijos no vuelven a participar como candidatos anteriores.
        # Guarda en `progenitores_con_descendencia` una colección construida a partir de los elementos que cumplen su condición.
        progenitores_con_descendencia = {
            # Completa la expresión con `progenitor.id` para calcular el valor que necesita la instrucción.
            progenitor.id
            # Recorre `self.registro_parejas` y asigna cada elemento a `padre, madre, _`.
            for padre, madre, _ in self.registro_parejas
            # Recorre `(padre, madre)` y asigna cada elemento a `progenitor`.
            for progenitor in (padre, madre)
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # El ID elimina duplicados cuando una persona aparece en varias generaciones.
        # Guarda en `personajes_conocidos` una colección construida a partir de los elementos que cumplen su condición.
        personajes_conocidos = {
            # Define el dato `personaje.id` y su valor o anotación `: personaje`.
            # Completa la expresión con `personaje.id: personaje` para calcular el valor que necesita la instrucción.
            personaje.id: personaje
            # Recorre `self.historial_generaciones` y asigna cada elemento a `generacion`.
            for generacion in self.historial_generaciones
            # Recorre `generacion` y asigna cada elemento a `personaje`.
            for personaje in generacion
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Guarda en `candidatos` una lista vacía.
        candidatos = []
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"

        # Recorre `personajes_conocidos.values()` y asigna cada elemento a `personaje`.
        for personaje in personajes_conocidos.values():
            # Inicia una condición que continúa en las líneas siguientes.
            # Inicia una condición que continúa en las líneas siguientes.
            if (
                # Comprueba este criterio de la condición de control: `personaje.generacion <= self.generacion - 2`.
                personaje.generacion <= self.generacion - 2
                # Completa la condición de control con `and personaje.id not in progenitores_con_descendencia`.
                # Añade este criterio a la condición de control: `and personaje.id not in progenitores_con_descendencia`.
                and personaje.id not in progenitores_con_descendencia
                # Completa la condición de control con `and personaje.vivo`.
                # Añade este criterio a la condición de control: `and personaje.vivo`.
                and personaje.vivo
                # Completa la condición de control con `and random.random() < 0.1`.
                # Añade este criterio a la condición de control: `and random.random() < 0.1`.
                and random.random() < 0.1
            # Cierra la condición entre paréntesis y abre el bloque que depende de ella.
            ):
                # Llama a `candidatos.append` para añadir un elemento a una lista.
                candidatos.append(personaje)

        # Devuelve `candidatos` como resultado de la función.
        return candidatos

    # Declara la función `crear_descendiente` y comienza su definición.
    def crear_descendiente(self, padre, madre):
        """Calcula el posible bono generacional y registra el nuevo hijo."""
        # Guarda en `generacion_antigua` el resultado de llamar a `min`.
        generacion_antigua = min(padre.generacion, madre.generacion)
        # Guarda en `probabilidad_adicional` el resultado de `0.05 if self.generacion - generacion_antigua >= 2 else 0.0`.
        probabilidad_adicional = (
            # Completa la expresión con `0.05 if self.generacion - generacion_antigua >= 2 else 0.0` para calcular el valor que necesita la instrucción.
            0.05 if self.generacion - generacion_antigua >= 2 else 0.0
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        )
        # Guarda en `hijo` el resultado de llamar a `padre.reproducir`.
        hijo = padre.reproducir(
            # Completa los argumentos de la llamada a `padre.reproducir`.
            madre, generacion=self.generacion,
            # Completa los argumentos de la llamada a `padre.reproducir`.
            probabilidad_adicional=probabilidad_adicional
        # Cierra la llamada a `padre.reproducir`.
        # Cierra la llamada a `padre.reproducir`.
        )
        # Llama a `self.registro_parejas.append` para añadir un elemento a una lista.
        self.registro_parejas.append((padre, madre, hijo))
        # Devuelve `hijo` como resultado de la función.
        return hijo
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"

    # Declara la función `simular_descendencia_pareja` y comienza su definición.
    def simular_descendencia_pareja(self, padre, madre):
        """Simula cuatro años, reduciendo la fertilidad hasta un mínimo del 3%."""
        # Guarda en `hijos` una lista vacía.
        hijos = []
        # Guarda en `generaciones_transcurridas` el resultado de llamar a `max`.
        generaciones_transcurridas = max(0, self.generacion - 1)
        # Guarda en `probabilidad_hijo_anual` el resultado de llamar a `max`.
        probabilidad_hijo_anual = max(
            # Completa los argumentos de la llamada a `max`.
            self.PROBABILIDAD_HIJO_ANUAL_MINIMA,
            # Completa los argumentos de la llamada a `max`.
            self.PROBABILIDAD_HIJO_ANUAL
            # Completa los argumentos de la llamada a `max`.
            - generaciones_transcurridas
            # Completa los argumentos de la llamada a `max`.
            * self.DESCENSO_FERTILIDAD_POR_GENERACION,
        # Cierra la llamada a `max`.
        # Cierra la llamada a `max`.
        )
        # Recorre `range(1, self.ANIOS_POR_PAREJA + 1)` y asigna cada elemento a `anio`.
        for anio in range(1, self.ANIOS_POR_PAREJA + 1):
            # Evalúa `random.random() < probabilidad_hijo_anual` y ejecuta el bloque si resulta verdadero.
            if random.random() < probabilidad_hijo_anual:
                # Guarda en `hijo` el resultado de llamar a `self.crear_descendiente`.
                hijo = self.crear_descendiente(padre, madre)
                # Guarda en `hijo.edad` el resultado de la operación `self.ANIOS_POR_PAREJA - anio`.
                hijo.edad = self.ANIOS_POR_PAREJA - anio
                # Guarda en `hijo.anio_nacimiento_pareja` el resultado de `anio`.
                hijo.anio_nacimiento_pareja = anio
                # Llama a `hijos.append` para añadir un elemento a una lista.
                hijos.append(hijo)
        # Devuelve `hijos` como resultado de la función.
        return hijos

    # Aplica `@staticmethod` a la definición que aparece a continuación.
    @staticmethod
    # Declara la función `_elegir_protagonista_generacion` y comienza su definición.
    def _elegir_protagonista_generacion(generacion):
        """Busca en la generación un personaje apto con una pareja de esa generación."""
        # Guarda en `candidatos` una colección construida a partir de los elementos que cumplen su condición.
        candidatos = [
            # Completa la expresión con `personaje` para calcular el valor que necesita la instrucción.
            personaje
            # Recorre `generacion` y asigna cada elemento a `personaje`.
            for personaje in generacion
            # Evalúa `personaje.vivo and personaje.puede_reproducirse` y ejecuta el bloque si resulta verdadero.
            if personaje.vivo and personaje.puede_reproducirse
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Ejecuta `any` con los valores indicados y obtiene su resultado.
            and any(
                # Completa los argumentos de la llamada a `any`.
                candidato.id != personaje.id
                # Completa los argumentos de la llamada a `any`.
                and candidato.genero != personaje.genero
                # Completa los argumentos de la llamada a `any`.
                and candidato.vivo
                # Completa los argumentos de la llamada a `any`.
                and candidato.puede_reproducirse
                # Recorre `generacion` y asigna cada elemento a `candidato`.
                for candidato in generacion
            # Cierra la llamada a `any`.
            # Cierra la llamada a `any`.
            )
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Devuelve `random.choice(candidatos) if candidatos else None` como resultado de la función.
        return random.choice(candidatos) if candidatos else None

    # Declara la función `elegir_pareja_interactiva` y comienza su definición.
    def elegir_pareja_interactiva(self, jugador, opciones_totales):
        """Muestra a todos los integrantes de la generación y gestiona la elección de pareja."""
        # Llama a `print` para mostrar información en la salida.
        print(f"\n==================================================")
        # Guarda en `pais_jugador` el resultado de llamar a `formatear_pais`.
        pais_jugador = formatear_pais(jugador.pais)
        # Llama a `print` para mostrar información en la salida.
        print(
            # Completa los argumentos de la llamada a `print`.
            f" TÚ ERES: {jugador.nombre_visible} | ID: {jugador.id} | "
            # Completa los argumentos de la llamada a `print`.
            f"Género: {jugador.genero_visible} | "
            # Completa los argumentos de la llamada a `print`.
            f"País: {pais_jugador}"
        # Cierra la llamada a `print`.
        # Cierra la llamada a `print`.
        )
        # Llama a `print` para mostrar información en la salida.
        print(f"==================================================")
        # Llama a `print` para mostrar información en la salida.
        print(
            # Completa los argumentos de la llamada a `print`.
            "Integrantes disponibles (primero por género y después por país):"
        # Cierra la llamada a `print`.
        # Cierra la llamada a `print`.
        )

        # Declara la función `es_opcion_valida` y comienza su definición.
        def es_opcion_valida(personaje):
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Devuelve `(` como resultado de la función.
            return (
                # Completa la expresión con `personaje.puede_reproducirse` para calcular el valor que necesita la instrucción.
                personaje.puede_reproducirse
                # Completa la expresión con `and personaje.genero != jugador.genero` para calcular el valor que necesita la instrucción.
                and personaje.genero != jugador.genero
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )

        # Declara la función `clave_orden` y comienza su definición.
        def clave_orden(personaje):
            # Guarda en `pais` el resultado de llamar a `formatear_pais(personaje.pais).casefold`.
            pais = formatear_pais(personaje.pais).casefold()
            # Devuelve `(` como resultado de la función.
            return (
                # Añade este elemento a la estructura de datos `actual`.
                personaje.genero == jugador.genero,
                # Añade este elemento a la estructura de datos `actual`.
                pais,
                # Añade este elemento a la estructura de datos `actual`.
                personaje.id,
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )

        # Guarda en `candidatos_lista` el resultado de llamar a `sorted`.
        candidatos_lista = sorted(
            # Completa los argumentos de la llamada a `sorted`.
            (
                # Completa los argumentos de la llamada a `sorted`.
                personaje for personaje in opciones_totales
                # Evalúa `personaje.id != jugador.id` y ejecuta el bloque si resulta verdadero.
                if personaje.id != jugador.id
            # Completa los argumentos de la llamada a `sorted`.
            ),
            # Completa los argumentos de la llamada a `sorted`.
            key=clave_orden,
        # Cierra la llamada a `sorted`.
        # Cierra la llamada a `sorted`.
        )

        # Guarda en `indices_genero_contrario` una lista vacía.
        indices_genero_contrario = []
        # Guarda en `indices_pais_jugador` una lista vacía.
        indices_pais_jugador = []
        # Guarda en `indices_validos` el resultado de llamar a `set`.
        indices_validos = set()
        # Recorre `enumerate(candidatos_lista, 1)` y asigna cada elemento a `idx, p`.
        for idx, p in enumerate(candidatos_lista, 1):
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Evalúa `p.genero != jugador.genero` y ejecuta el bloque si resulta verdadero.
            if p.genero != jugador.genero:
                # Llama a `indices_genero_contrario.append` para añadir un elemento a una lista.
                indices_genero_contrario.append(idx)
                # Evalúa `formatear_pais(p.pais).casefold() == pais_jugador.casefold()` y ejecuta el bloque si resulta verdadero.
                if formatear_pais(p.pais).casefold() == pais_jugador.casefold():
                    # Llama a `indices_pais_jugador.append` para añadir un elemento a una lista.
                    indices_pais_jugador.append(idx)
            # Evalúa `es_opcion_valida(p)` y ejecuta el bloque si resulta verdadero.
            if es_opcion_valida(p):
                # Llama a `indices_validos.add` para incorporar un elemento a un conjunto.
                indices_validos.add(idx)
            # Guarda en `etiquetas` una lista vacía.
            etiquetas = []
            # Evalúa `p.genero == jugador.genero` y ejecuta el bloque si resulta verdadero.
            if p.genero == jugador.genero:
                # Llama a `etiquetas.append` para añadir un elemento a una lista.
                etiquetas.append('MISMO GÉNERO; no elegible')
            # Evalúa `not p.puede_reproducirse` y ejecuta el bloque si resulta verdadero.
            if not p.puede_reproducirse:
                # Llama a `etiquetas.append` para añadir un elemento a una lista.
                etiquetas.append('sin capacidad reproductiva')
            # Evalúa `Personaje._son_parientes_cercanos(jugador, p)` y ejecuta el bloque si resulta verdadero.
            if Personaje._son_parientes_cercanos(jugador, p):
                # Llama a `etiquetas.append` para añadir un elemento a una lista.
                etiquetas.append('parentesco cercano; riesgo de mutación aumentado')
            # Guarda en `sufijo` el resultado de `f" ({'; '.join(etiquetas)})" if etiquetas else ''`.
            sufijo = f" ({'; '.join(etiquetas)})" if etiquetas else ''
            # Llama a `print` para mostrar información en la salida.
            print(
                # Completa los argumentos de la llamada a `print`.
                f"  [{idx}] Gen. {p.generacion} | {p.nombre_visible} | "
                # Ejecuta `formatear_pais` con los valores indicados y obtiene su resultado.
                f"País: {formatear_pais(p.pais)}{sufijo}"
            # Cierra la llamada a `print`.
            # Cierra la llamada a `print`.
            )

        # Evalúa `not indices_validos` y ejecuta el bloque si resulta verdadero.
        if not indices_validos:
            # Lanza `ValueError('No hay parejas válidas para el personaje seleccionado.')` para comunicar el error.
            raise ValueError('No hay parejas válidas para el personaje seleccionado.')

        # Declara la función `formatear_rango` y comienza su definición.
        def formatear_rango(indices):
            # Devuelve `(` como resultado de la función.
            return (
                # Ejecuta `str` con los valores indicados y obtiene su resultado.
                str(indices[0])
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Evalúa `len(indices) == 1` y ejecuta el bloque si resulta verdadero.
                if len(indices) == 1
                # Completa la expresión con `else f'{indices[0]}-{indices[-1]}'` para calcular el valor que necesita la instrucción.
                else f'{indices[0]}-{indices[-1]}'
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )

        # Guarda en `rangos` una lista con los elementos indicados.
        rangos = [
            # Ejecuta `formatear_rango` con los valores indicados y obtiene su resultado.
            f'({formatear_rango(indices_genero_contrario)}) género contrario'
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Evalúa `indices_pais_jugador` y ejecuta el bloque si resulta verdadero.
        if indices_pais_jugador:
            # Llama a `rangos.append` para añadir un elemento a una lista.
            rangos.append(
                # Ejecuta `formatear_rango` con los valores indicados y obtiene su resultado.
                f'({formatear_rango(indices_pais_jugador)} {pais_jugador})'
            # Cierra la llamada a `rangos.append`.
            # Cierra la llamada a `rangos.append`.
            )
        # Llama a `print` para mostrar información en la salida.
        print('Rangos mostrados: ' + '; '.join(rangos))

        # Repite el bloque mientras se cumpla la condición `True`.
        # Repite el bloque mientras `True` siga siendo verdadera.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        # Repite el bloque mientras `True` sea verdadero.
        while True:
            # Inicia el bloque cuyo posible error se gestionará en los manejadores siguientes.
            try:
                # Elige uno de los números válidos resumidos por país.
                # Llama a `print` para mostrar información en la salida.
                print("\nIntroduce el número de la pareja que deseas elegir.")
                # Guarda en `eleccion` el resultado de llamar a `int`.
                eleccion = int(input("> "))
                # Evalúa `eleccion in indices_validos` y ejecuta el bloque si resulta verdadero.
                if eleccion in indices_validos:
                    # Guarda en `seleccionado` el resultado de `candidatos_lista[eleccion - 1]`.
                    seleccionado = candidatos_lista[eleccion - 1]
                    # Llama a `print` para mostrar información en la salida.
                    print(f"\n¡Has elegido a {seleccionado.nombre_visible} como pareja!")
                    # Devuelve `seleccionado` como resultado de la función.
                    return seleccionado
                    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Evalúa `1 <= eleccion <= len(candidatos_lista)` y ejecuta el bloque si resulta verdadero.
                if 1 <= eleccion <= len(candidatos_lista):
                    # Guarda en `seleccionado` el resultado de `candidatos_lista[eleccion - 1]`.
                    seleccionado = candidatos_lista[eleccion - 1]
                    # Evalúa `seleccionado.genero == jugador.genero` y ejecuta el bloque si resulta verdadero.
                    if seleccionado.genero == jugador.genero:
                        # Llama a `print` para mostrar información en la salida.
                        print("Esa persona es de tu mismo género; elige un rango válido.")
                    # Evalúa `not seleccionado.puede_reproducirse` si las condiciones anteriores fueron falsas.
                    elif not seleccionado.puede_reproducirse:
                        # Llama a `print` para mostrar información en la salida.
                        print("Esa persona no puede reproducirse; elige un rango válido.")
                    # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
                    else:
                        # Llama a `print` para mostrar información en la salida.
                        print("Ese número no pertenece a los rangos válidos mostrados.")
                # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
                else:
                    # Llama a `print` para mostrar información en la salida.
                    print("Número fuera de los candidatos listados. Inténtalo de nuevo.")
            # Captura `ValueError` para gestionar ese error.
            except ValueError:
                # Llama a `print` para mostrar información en la salida.
                print("Por favor, introduce un número entero válido.")

    # Declara la función `ejecutar_simulacion` y comienza su definición.
    def ejecutar_simulacion(self):
        """Avanza las generaciones hasta que no queden parejas posibles de distinto género."""
        # La población inicial se copia para que el historial conserve cada generación.
        # Guarda en `jugador_actual` el resultado de `self.poblacion[0]`.
        jugador_actual = self.poblacion[0]
        # Guarda en `poblacion_actual` el resultado de llamar a `list`.
        poblacion_actual = list(self.poblacion)

        # Repite el bloque mientras se cumpla la condición `len(poblacion_actual) > 1`.
        # Repite el bloque mientras `len(poblacion_actual) > 1` siga siendo verdadera.
        # Repite el bloque mientras `len(poblacion_actual) > 1` sea verdadero.
        # Repite el bloque mientras `len(poblacion_actual) > 1` sea verdadero.
        # Repite el bloque mientras `len(poblacion_actual) > 1` sea verdadero.
        # Repite el bloque mientras `len(poblacion_actual) > 1` sea verdadero.
        # Repite el bloque mientras `len(poblacion_actual) > 1` sea verdadero.
        while len(poblacion_actual) > 1:
            # Actualiza `self.generacion` aplicándole `` y el valor indicado.
            self.generacion += 1
            # Llama a `print` para mostrar información en la salida.
            print(f"\n==================================================")
            # Llama a `print` para mostrar información en la salida.
            print(f"       GENERACIÓN {self.generacion - 1} -> Creando Generación {self.generacion}")
            # Llama a `print` para mostrar información en la salida.
            print(f"==================================================")
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"

            # El diccionario fusiona generaciones y evita contar dos veces a cada persona.
            # Guarda en `participantes` una colección construida a partir de los elementos que cumplen su condición.
            participantes = {
                # Define el dato `personaje.id` y su valor o anotación `: personaje`.
                # Completa la expresión con `personaje.id: personaje` para calcular el valor que necesita la instrucción.
                personaje.id: personaje
                # Recorre `(` y asigna cada elemento a `personaje`.
                for personaje in (
                    # Ejecuta `self.obtener_candidatos_anteriores` con los valores indicados y obtiene su resultado.
                    *poblacion_actual, *self.obtener_candidatos_anteriores()
                # Cierra la estructura compuesta que se inició en las líneas anteriores.
                )
                # Evalúa `personaje.vivo` y ejecuta el bloque si resulta verdadero.
                if personaje.vivo
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            }
            # Guarda en `hombres` una colección construida a partir de los elementos que cumplen su condición.
            hombres = [
                # Ejecuta `participantes.values` con los valores indicados y obtiene su resultado.
                p for p in participantes.values()
                # Evalúa `p.genero == 'M' and p.puede_reproducirse` y ejecuta el bloque si resulta verdadero.
                if p.genero == 'M' and p.puede_reproducirse
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            ]
            # Guarda en `mujeres` una colección construida a partir de los elementos que cumplen su condición.
            mujeres = [
                # Ejecuta `participantes.values` con los valores indicados y obtiene su resultado.
                p for p in participantes.values()
                # Evalúa `p.genero == 'F' and p.puede_reproducirse` y ejecuta el bloque si resulta verdadero.
                if p.genero == 'F' and p.puede_reproducirse
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            ]

            # Evalúa `not hombres or not mujeres` y ejecuta el bloque si resulta verdadero.
            if not hombres or not mujeres:
                # Llama a `print` para mostrar información en la salida.
                print("(NO SE HA PODIDO REPRODUCIR)")
                # Llama a `print` para mostrar información en la salida.
                print("\n⚠️ Ya no hay integrantes de ambos géneros para continuar la reproducción.")
                # Termina inmediatamente el bucle actual.
                break

            # Los hijos se acumulan aparte; pasan a ser la población del siguiente ciclo.
            # Guarda en `siguiente_generacion` una lista vacía.
            siguiente_generacion = []
            
            # --- TURNO DEL JUGADOR ---
            # Guarda en `jugador_puede_elegir` el resultado de `jugador_actual is not None and jugador_actual.id in participantes and jugador_actual.puede_reproducirse and any((candidato.id != jugador_actual.id and candidato.genero != jugador_actual.genero and candidato.puede_reproducirse for candidato in participantes.values()))`.
            jugador_puede_elegir = (
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Completa la expresión con `jugador_actual is not None` para calcular el valor que necesita la instrucción.
                jugador_actual is not None
                # Completa la expresión con `and jugador_actual.id in participantes` para calcular el valor que necesita la instrucción.
                and jugador_actual.id in participantes
                # Completa la expresión con `and jugador_actual.puede_reproducirse` para calcular el valor que necesita la instrucción.
                and jugador_actual.puede_reproducirse
                # Ejecuta `any` con los valores indicados y obtiene su resultado.
                and any(
                    # Completa los argumentos de la llamada a `any`.
                    candidato.id != jugador_actual.id
                    # Completa los argumentos de la llamada a `any`.
                    and candidato.genero != jugador_actual.genero
                    # Completa los argumentos de la llamada a `any`.
                    and candidato.puede_reproducirse
                    # Recorre `participantes.values()` y asigna cada elemento a `candidato`.
                    for candidato in participantes.values()
                # Cierra la llamada a `any`.
                # Cierra la llamada a `any`.
                )
            # Cierra la estructura compuesta que se inició en las líneas anteriores.
            )
            # Evalúa `not jugador_puede_elegir` y ejecuta el bloque si resulta verdadero.
            if not jugador_puede_elegir:
                # Evalúa `jugador_actual is not None` y ejecuta el bloque si resulta verdadero.
                if jugador_actual is not None:
                    # Llama a `print` para mostrar información en la salida.
                    print("(NO SE HA PODIDO REPRODUCIR)")
                # Guarda en `jugador_actual` el resultado de llamar a `self._elegir_protagonista_generacion`.
                jugador_actual = self._elegir_protagonista_generacion(
                    # Completa los argumentos de la llamada a `self._elegir_protagonista_generacion`.
                    poblacion_actual
                # Cierra la llamada a `self._elegir_protagonista_generacion`.
                # Cierra la llamada a `self._elegir_protagonista_generacion`.
                )
                # Evalúa `jugador_actual is not None` y ejecuta el bloque si resulta verdadero.
                if jugador_actual is not None:
                    # Llama a `print` para mostrar información en la salida.
                    print(
                        # Completa los argumentos de la llamada a `print`.
                        f"Se elige a {jugador_actual.nombre_visible} "
                        # Completa los argumentos de la llamada a `print`.
                        "de esta generación para continuar."
                    # Cierra la llamada a `print`.
                    # Cierra la llamada a `print`.
                    )
                    # Guarda en `opciones_jugador` una colección construida a partir de los elementos que cumplen su condición.
                    opciones_jugador = [
                    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                        # Completa la expresión con `personaje` para calcular el valor que necesita la instrucción.
                        personaje
                        # Recorre `poblacion_actual` y asigna cada elemento a `personaje`.
                        for personaje in poblacion_actual
                        # Evalúa `personaje.vivo` y ejecuta el bloque si resulta verdadero.
                        if personaje.vivo
                    # Cierra la estructura compuesta que se inició en las líneas anteriores.
                    ]
                # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
                else:
                    # Guarda en `opciones_jugador` una lista vacía.
                    opciones_jugador = []
            # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
            else:
                # Guarda en `opciones_jugador` el resultado de llamar a `list`.
                opciones_jugador = list(participantes.values())

            # Evalúa `jugador_actual is not None` y ejecuta el bloque si resulta verdadero.
            if jugador_actual is not None:
                # Guarda en `pareja_jugador` el resultado de llamar a `self.elegir_pareja_interactiva`.
                pareja_jugador = self.elegir_pareja_interactiva(
                    # Completa los argumentos de la llamada a `self.elegir_pareja_interactiva`.
                    jugador_actual, opciones_jugador
                # Cierra la llamada a `self.elegir_pareja_interactiva`.
                # Cierra la llamada a `self.elegir_pareja_interactiva`.
                )
                
                # Remover a ambos de las listas de emparejamiento
                # Evalúa `jugador_actual.genero == 'M'` y ejecuta el bloque si resulta verdadero.
                if jugador_actual.genero == 'M':
                    # Ejecuta `hombres.remove` con los valores indicados y obtiene su resultado.
                    hombres.remove(jugador_actual)
                    # Ejecuta `mujeres.remove` con los valores indicados y obtiene su resultado.
                    mujeres.remove(pareja_jugador)
                    # Guarda en `(padre, madre)` una tupla con los elementos indicados.
                    padre, madre = jugador_actual, pareja_jugador
                # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
                else:
                    # Ejecuta `mujeres.remove` con los valores indicados y obtiene su resultado.
                    mujeres.remove(jugador_actual)
                    # Ejecuta `hombres.remove` con los valores indicados y obtiene su resultado.
                    hombres.remove(pareja_jugador)
                    # Guarda en `(padre, madre)` una tupla con los elementos indicados.
                    padre, madre = pareja_jugador, jugador_actual

                # Guarda en `hijos_jugador` el resultado de llamar a `self.simular_descendencia_pareja`.
                hijos_jugador = self.simular_descendencia_pareja(padre, madre)
                # Llama a `siguiente_generacion.extend` para añadir varios elementos a una lista.
                siguiente_generacion.extend(hijos_jugador)
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Evalúa `hijos_jugador` y ejecuta el bloque si resulta verdadero.
                if hijos_jugador:
                    # Guarda en `jugador_actual` el resultado de `hijos_jugador[-1]`.
                    jugador_actual = hijos_jugador[-1]
                    # Llama a `print` para mostrar información en la salida.
                    print(
                        # Completa los argumentos de la llamada a `print`.
                        f"✨ Durante {self.ANIOS_POR_PAREJA} años nacieron "
                        # Ejecuta `len` con los valores indicados y obtiene su resultado.
                        f"{len(hijos_jugador)} descendiente(s). "
                        # Completa los argumentos de la llamada a `print`.
                        f"Continúas como el menor: "
                        # Completa los argumentos de la llamada a `print`.
                        f"{jugador_actual.nombre_visible}."
                    # Cierra la llamada a `print`.
                    # Cierra la llamada a `print`.
                    )
                    # Recorre `hijos_jugador` y asigna cada elemento a `hijo`.
                    for hijo in hijos_jugador:
                        # Evalúa `hijo.mutaciones or hijo.condiciones_salud` y ejecuta el bloque si resulta verdadero.
                        if hijo.mutaciones or hijo.condiciones_salud:
                            # Guarda en `condiciones` una lista con los elementos indicados.
                            condiciones = [
                                # Añade este elemento a la estructura de datos `condiciones`.
                                *hijo.mutaciones, *hijo.condiciones_salud
                            # Cierra la estructura compuesta que se inició en las líneas anteriores.
                            ]
                            # Llama a `print` para mostrar información en la salida.
                            print(
                                # Completa los argumentos de la llamada a `print`.
                                f"  {hijo.nombre_visible}: "
                                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                                f"{', '.join(condiciones)}"
                            # Cierra la llamada a `print`.
                            # Cierra la llamada a `print`.
                            )
                # Abre la rama alternativa, ejecutada cuando no se cumple la condición anterior.
                else:
                    # Llama a `print` para mostrar información en la salida.
                    print(
                        # Completa los argumentos de la llamada a `print`.
                        "(NO SE HA PODIDO REPRODUCIR) "
                        # Completa los argumentos de la llamada a `print`.
                        f"No hubo descendencia durante los "
                        # Completa los argumentos de la llamada a `print`.
                        f"{self.ANIOS_POR_PAREJA} intentos."
                    # Cierra la llamada a `print`.
                    # Cierra la llamada a `print`.
                    )
                    # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                    # Guarda en `jugador_actual` el valor fijo `None`.
                    jugador_actual = None

            # --- EMPAREJAMIENTO AUTOMÁTICO DE OTRAS PAREJAS ---
            # Ejecuta `random.shuffle` con los valores indicados y obtiene su resultado.
            random.shuffle(hombres)
            # Ejecuta `random.shuffle` con los valores indicados y obtiene su resultado.
            random.shuffle(mujeres)
            # Guarda en `parejas_restantes` el resultado de llamar a `min`.
            parejas_restantes = min(len(hombres), len(mujeres))

            # Recorre `range(parejas_restantes)` y asigna cada elemento a `i`.
            for i in range(parejas_restantes):
                # Guarda en `p_m` el resultado de `hombres[i]`.
                p_m = hombres[i]
                # Guarda en `p_f` el resultado de `mujeres[i]`.
                p_f = mujeres[i]
                # Guarda en `hijos_bot` el resultado de llamar a `self.simular_descendencia_pareja`.
                hijos_bot = self.simular_descendencia_pareja(p_m, p_f)
                # Llama a `siguiente_generacion.extend` para añadir varios elementos a una lista.
                siguiente_generacion.extend(hijos_bot)
                # Llama a `print` para mostrar información en la salida.
                print(f"\nPareja automática: {p_m.nombre_visible} + {p_f.nombre_visible}")
                # Evalúa `not hijos_bot` y ejecuta el bloque si resulta verdadero.
                if not hijos_bot:
                    # Llama a `print` para mostrar información en la salida.
                    print("  Sin descendencia en los ocho años.")
                # Recorre `hijos_bot` y asigna cada elemento a `hijo_bot`.
                for hijo_bot in hijos_bot:
                    # Llama a `print` para mostrar información en la salida.
                    print(
                        # Completa los argumentos de la llamada a `print`.
                        f"  Descendencia: {hijo_bot.nombre_visible} "
                        # Completa los argumentos de la llamada a `print`.
                        f"({hijo_bot.genero}) | "
                        # Ejecuta `formatear_pais` con los valores indicados y obtiene su resultado.
                        f"País: {formatear_pais(hijo_bot.pais)}"
                    # Cierra la llamada a `print`.
                    # Cierra la llamada a `print`.
                    )
                    # Guarda en `condiciones` una lista con los elementos indicados.
                    condiciones = [
                        # Añade este elemento a la estructura de datos `condiciones`.
                        *hijo_bot.mutaciones, *hijo_bot.condiciones_salud
                    # Cierra la estructura compuesta que se inició en las líneas anteriores.
                    ]
                    # Evalúa `condiciones` y ejecuta el bloque si resulta verdadero.
                    if condiciones:
                        # Llama a `print` para mostrar información en la salida.
                        print(f"  Mutaciones/condiciones: {', '.join(condiciones)}")
                        # "Cabrón, no me copies el código original de ©IzanDragoMorato"

            # Guarda en `poblacion_actual` el resultado de `siguiente_generacion`.
            poblacion_actual = siguiente_generacion
            # Llama a `self.historial_generaciones.append` para añadir un elemento a una lista.
            self.historial_generaciones.append(
                # Ejecuta `self.ordenar_por_genero` con los valores indicados y obtiene su resultado.
                self.ordenar_por_genero(siguiente_generacion)
            # Cierra la llamada a `self.historial_generaciones.append`.
            # Cierra la llamada a `self.historial_generaciones.append`.
            )
            # Evalúa `not siguiente_generacion` y ejecuta el bloque si resulta verdadero.
            if not siguiente_generacion:
                # Llama a `print` para mostrar información en la salida.
                print(
                    # Completa los argumentos de la llamada a `print`.
                    "No nació nadie en la generación siguiente; "
                    # Completa los argumentos de la llamada a `print`.
                    "la simulación ha terminado."
                # Cierra la llamada a `print`.
                # Cierra la llamada a `print`.
                )
                # Termina inmediatamente el bucle actual.
                break

        # Ejecuta `self.guardar_informe_completo` con los valores indicados y obtiene su resultado.
        self.guardar_informe_completo()

    # Declara la función `generar_arbol_ascii` y comienza su definición.
    def generar_arbol_ascii(self):
        """Construye el esquema en árbol genealógico conectando cada pareja con su descendiente."""
        # Guarda en `lineas_arbol` una lista vacía.
        lineas_arbol = []
        # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
        lineas_arbol.append("\n=========================================================================")
        # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
        lineas_arbol.append("                       ESQUEMA DEL ÁRBOL GENEALÓGICO")
        # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
        lineas_arbol.append("=========================================================================\n")

        # Cada entrada del registro representa una relación parental y un nacimiento.
        # Recorre `self.registro_parejas` y asigna cada elemento a `padre, madre, hijo`.
        for padre, madre, hijo in self.registro_parejas:
            # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
            lineas_arbol.append(
                # Completa los argumentos de la llamada a `lineas_arbol.append`.
                f"  {padre.nombre_visible} ({padre.genero_visible})  <--->  "
                # Completa los argumentos de la llamada a `lineas_arbol.append`.
                f"{madre.nombre_visible} ({madre.genero_visible})"
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Cierra la llamada a `lineas_arbol.append`.
            # Cierra la llamada a `lineas_arbol.append`.
            )
            # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
            lineas_arbol.append(f"                                 |")
            # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
            lineas_arbol.append(f"                                 v")
            # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
            lineas_arbol.append(
                # Completa los argumentos de la llamada a `lineas_arbol.append`.
                f"                      [Hijo/a]: {hijo.nombre_visible} "
                # Completa los argumentos de la llamada a `lineas_arbol.append`.
                f"({hijo.genero_visible})\n"
            # Cierra la llamada a `lineas_arbol.append`.
            # Cierra la llamada a `lineas_arbol.append`.
            )
            # Llama a `lineas_arbol.append` para añadir un elemento a una lista.
            lineas_arbol.append("-------------------------------------------------------------------------")

        # Devuelve `lineas_arbol` como resultado de la función.
        return lineas_arbol

    # Aplica `@staticmethod` a la definición que aparece a continuación.
    @staticmethod
    # Declara la función `referencia_personaje` y comienza su definición.
    def referencia_personaje(personaje):
        """Crea una referencia compacta que permite localizar otra ficha."""
        # Evalúa `personaje is None` y ejecuta el bloque si resulta verdadero.
        if personaje is None:
            # Devuelve `'No registrado (fundador/a)'` como resultado de la función.
            return 'No registrado (fundador/a)'
        # Guarda en `documento` el resultado de llamar a `getattr`.
        documento = getattr(personaje, 'numero_documento', 'Sin documento')
        # Devuelve `f"{personaje.nombre_visible} (ID: {personaje.id}; documento: {documento})"` como resultado de la función.
        return f"{personaje.nombre_visible} (ID: {personaje.id}; documento: {documento})"

    # Declara la función `generar_tabla_personaje` y comienza su definición.
    def generar_tabla_personaje(self, personaje, hijos_por_progenitor):
        """Formatea una ficha tabular con datos personales, familiares y genéticos."""
        # Se construyen primero las relaciones para mantenerlas juntas en la misma ficha.
        # Guarda en `descendientes` el resultado de llamar a `hijos_por_progenitor.get`.
        descendientes = hijos_por_progenitor.get(personaje.id, [])
        # Guarda en `parejas` el resultado de llamar a `list`.
        parejas = list({
            # Define el dato `pareja.id` y su valor o anotación `: self.referencia_personaje(pareja)`.
            # Ejecuta `self.referencia_personaje` con los valores indicados y obtiene su resultado.
            pareja.id: self.referencia_personaje(pareja)
            # Recorre `descendientes` y asigna cada elemento a `_, pareja`.
            for _, pareja in descendientes
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Completa los argumentos de la llamada a `list`.
        }.values())
        # Guarda en `hijos` una colección construida a partir de los elementos que cumplen su condición.
        hijos = [
            # Ejecuta `self.referencia_personaje` con los valores indicados y obtiene su resultado.
            f"{hijo.nombre_visible} (ID: {hijo.id}; con {self.referencia_personaje(pareja)})"
            # Recorre `descendientes` y asigna cada elemento a `hijo, pareja`.
            for hijo, pareja in descendientes
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Guarda en `hermanos_por_id` un diccionario con las entradas indicadas.
        hermanos_por_id = {}
        # Recorre `(personaje.padre, personaje.madre)` y asigna cada elemento a `progenitor`.
        for progenitor in (personaje.padre, personaje.madre):
            # Evalúa `progenitor is not None` y ejecuta el bloque si resulta verdadero.
            if progenitor is not None:
                # Llama a `hermanos_por_id.update` para actualizar las entradas de una estructura.
                hermanos_por_id.update({
                    # Define el dato `hermano.id` y su valor o anotación `: hermano`.
                    # Completa los argumentos de la llamada a `hermanos_por_id.update`.
                    hermano.id: hermano
                    # Recorre `progenitor.hijos` y asigna cada elemento a `hermano`.
                    for hermano in progenitor.hijos
                    # Evalúa `hermano.id != personaje.id` y ejecuta el bloque si resulta verdadero.
                    if hermano.id != personaje.id
                    # Completa los argumentos de la llamada a `hermanos_por_id.update`.
                    and hermano.padre is personaje.padre
                    # Completa los argumentos de la llamada a `hermanos_por_id.update`.
                    and hermano.madre is personaje.madre
                # Completa los argumentos de la llamada a `hermanos_por_id.update`.
                })
        # Guarda en `hermanos` una colección construida a partir de los elementos que cumplen su condición.
        hermanos = [
            # Ejecuta `self.referencia_personaje` con los valores indicados y obtiene su resultado.
            self.referencia_personaje(hermano)
            # Recorre `hermanos_por_id.values()` y asigna cada elemento a `hermano`.
            for hermano in hermanos_por_id.values()
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Guarda en `variantes` el resultado de `'; '.join((f'{nombre}: {valor}' for nombre, valor in personaje.variantes.items())) or 'Ninguna'`.
        variantes = '; '.join(
            # Ejecuta `personaje.variantes.items` con los valores indicados y obtiene su resultado.
            f"{nombre}: {valor}" for nombre, valor in personaje.variantes.items()
        # Completa los argumentos de la llamada a `'; '.join`.
        ) or 'Ninguna'
        # Guarda en `fenotipo` el resultado de llamar a `'; '.join`.
        fenotipo = '; '.join(
            # Ejecuta `isinstance` con los valores indicados y obtiene su resultado.
            f"{nombre}: {', '.join(valor) if isinstance(valor, list) else valor}"
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Recorre `personaje.fenotipo.items()` y asigna cada elemento a `nombre, valor`.
            for nombre, valor in personaje.fenotipo.items()
        # Cierra la llamada a `'; '.join`.
        # Cierra la llamada a `'; '.join`.
        )
        # Guarda en `personalidades` el resultado de `'Personalidad | Género simulado | Poderes cromosómicos\n' + '\n'.join((f"{personalidad['nombre']} | {personalidad['genero_simulado']} | {', '.join(personalidad['poderes']) or 'Ninguno'}" for personalidad in personaje.personalidades)) if personaje.personalidades else ''`.
        personalidades = (
            # Completa la expresión con `'Personalidad | Género simulado | Poderes cromosómicos\n'` para calcular el valor que necesita la instrucción.
            'Personalidad | Género simulado | Poderes cromosómicos\n'
            # Ejecuta `'\n'.join` con los valores indicados y obtiene su resultado.
            + '\n'.join(
                # Completa los argumentos de la llamada a `'\n'.join`.
                f"{personalidad['nombre']} | "
                # Completa los argumentos de la llamada a `'\n'.join`.
                f"{personalidad['genero_simulado']} | "
                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                f"{', '.join(personalidad['poderes']) or 'Ninguno'}"
                # Recorre `personaje.personalidades` y asigna cada elemento a `personalidad`.
                for personalidad in personaje.personalidades
            # Cierra la llamada a `'\n'.join`.
            # Cierra la llamada a `'\n'.join`.
            )
        # Completa la expresión con `) if personaje.personalidades else ''` para calcular el valor que necesita la instrucción.
        ) if personaje.personalidades else ''
        # Los campos se declaran en un orden fijo para que todas las fichas sean legibles.
        # Guarda en `filas` una lista con los elementos indicados.
        filas = [
            # Ejecuta `str` con los valores indicados y obtiene su resultado.
            ('ID de personaje', str(personaje.id)),
            # Añade este elemento a la estructura de datos `filas`.
            ('Documento', f"{personaje.tipo_documento}: {personaje.numero_documento}"),
            # Ejecuta `str` con los valores indicados y obtiene su resultado.
            ('Generación', str(personaje.generacion)),
            # Añade este elemento a la estructura de datos `filas`.
            ('Nombre', personaje.nombre_visible),
            # Añade este elemento a la estructura de datos `filas`.
            ('Apellidos', personaje.apellidos or 'No registrados'),
            # Añade este elemento a la estructura de datos `filas`.
            ('Género', {
                # Registra `'M'` junto con el valor asociado a esa clave en `filas`.
                'M': 'Masculino',
                # Registra `'F'` junto con el valor asociado a esa clave en `filas`.
                'F': 'Femenino',
                # Registra `'N'` junto con el valor asociado a esa clave en `filas`.
                'N': 'Neutro (intersexual)',
            # Añade este elemento a la estructura de datos `filas`.
            }[personaje.genero]),
            # Añade este elemento a la estructura de datos `filas`.
            (
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Añade este elemento a la estructura de datos `filas`.
                'Capacidad reproductiva',
                # Añade este elemento a la estructura de datos `filas`.
                'Sí' if personaje.puede_reproducirse else 'No',
            # Añade este elemento a la estructura de datos `filas`.
            ),
            # Añade este elemento a la estructura de datos `filas`.
            (
                # Añade este elemento a la estructura de datos `filas`.
                'Cambio de género simulado (1/1.000.000)',
                # Añade este elemento a la estructura de datos `filas`.
                'Sí' if personaje.cambio_genero_simulado else 'No',
            # Añade este elemento a la estructura de datos `filas`.
            ),
            # Ejecuta `formatear_pais` con los valores indicados y obtiene su resultado.
            ('País', formatear_pais(personaje.pais)),
            # Añade este elemento a la estructura de datos `filas`.
            ('Lugar de nacimiento', personaje.localidad_nacimiento),
            # Ejecuta `str` con los valores indicados y obtiene su resultado.
            ('Edad', str(personaje.edad)),
            # Añade este elemento a la estructura de datos `filas`.
            ('Estado', 'Vivo' if personaje.vivo else 'Fallecido'),
            # Ejecuta `self.referencia_personaje` con los valores indicados y obtiene su resultado.
            ('Padre', self.referencia_personaje(personaje.padre)),
            # Ejecuta `self.referencia_personaje` con los valores indicados y obtiene su resultado.
            ('Madre', self.referencia_personaje(personaje.madre)),
            # Añade este elemento a la estructura de datos `filas`.
            (
                # Añade este elemento a la estructura de datos `filas`.
                'Parentesco cercano entre progenitores',
                # Añade este elemento a la estructura de datos `filas`.
                'Sí (+30% herencia por mutación; 10% mutación nueva)'
                # Evalúa `personaje.parentesco_cercano else 'No',` y ejecuta el bloque si resulta verdadero.
                if personaje.parentesco_cercano else 'No',
            # Añade este elemento a la estructura de datos `filas`.
            ),
            # Ejecuta `'\n'.join` con los valores indicados y obtiene su resultado.
            ('Parejas con descendencia', '\n'.join(parejas) or 'Ninguna'),
            # Ejecuta `'\n'.join` con los valores indicados y obtiene su resultado.
            ('Hijos (con quién)', '\n'.join(hijos) or 'Ninguno'),
            # Ejecuta `'\n'.join` con los valores indicados y obtiene su resultado.
            ('Hermanos', '\n'.join(hermanos) or 'Ninguno'),
            # Añade este elemento a la estructura de datos `filas`.
            ('Sangre', f"{personaje.sangre['grupo']} ({personaje.sangre['rh']})"),
            # Añade este elemento a la estructura de datos `filas`.
            ('Fenotipo', fenotipo),
            # Añade este elemento a la estructura de datos `filas`.
            (
                # Añade este elemento a la estructura de datos `filas`.
                'Condiciones de salud simuladas (no diagnóstico)',
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
                ', '.join(personaje.condiciones_salud) or 'Ninguna',
            # Añade este elemento a la estructura de datos `filas`.
            ),
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            ('Síndromes', ', '.join(getattr(personaje, 'sindromes', [])) or 'Ninguno'),
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            ('Rasgos biológicos', ', '.join(
                # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
                getattr(personaje, 'rasgos_biologicos', [])
            # Completa los argumentos de la llamada a `', '.join`.
            ) or 'Ninguno'),
            # Añade este elemento a la estructura de datos `filas`.
            ('Pedigrí íntegramente español', 'Sí' if personaje.nino_de_oro else 'No'),
            # Añade este elemento a la estructura de datos `filas`.
            (
                # Añade este elemento a la estructura de datos `filas`.
                'Golden baby',
                # Añade este elemento a la estructura de datos `filas`.
                'Sí' if personaje.nino_de_oro else 'No',
            # Añade este elemento a la estructura de datos `filas`.
            ),
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            ('Mutaciones', ', '.join(personaje.mutaciones) or 'Ninguna'),
            # Añade este elemento a la estructura de datos `filas`.
            ('Variantes', variantes),
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            ('Poderes activos', ', '.join(
                # Ejecuta `str` con los valores indicados y obtiene su resultado.
                str(numero) for numero in sorted(personaje.poderes_activos)
            # Completa los argumentos de la llamada a `', '.join`.
            ) or 'Ninguno'),
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            ('Poderes naturales', ', '.join(personaje.poderes_naturales) or 'Ninguno'),
            # Ejecuta `', '.join` con los valores indicados y obtiene su resultado.
            ('Poderes mutantes', ', '.join(
                # Ejecuta `getattr` con los valores indicados y obtiene su resultado.
                getattr(personaje, 'poderes_mutantes', [])
            # Completa los argumentos de la llamada a `', '.join`.
            ) or 'Ninguno'),
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # Evalúa `personalidades` y ejecuta el bloque si resulta verdadero.
        if personalidades:
            # Llama a `filas.append` para añadir un elemento a una lista.
            filas.append((
                # Completa los argumentos de la llamada a `filas.append`.
                'Personalidades alternativas (mecánica ficticia)',
                # "Cabrón, no me copies el código original de ©IzanDragoMorato"
                # Completa los argumentos de la llamada a `filas.append`.
                personalidades,
            # Completa los argumentos de la llamada a `filas.append`.
            ))
        # Evalúa `personaje.entidad_especial` y ejecuta el bloque si resulta verdadero.
        if personaje.entidad_especial:
            # Llama a `filas.append` para añadir un elemento a una lista.
            filas.append(('Entidad especial', personaje.entidad_especial))
        # Evalúa `personaje.rasgos_especiales` y ejecuta el bloque si resulta verdadero.
        if personaje.rasgos_especiales:
            # Llama a `filas.append` para añadir un elemento a una lista.
            filas.append((
                'Rasgos especiales', ', '.join(personaje.rasgos_especiales)
            # Completa los argumentos de la llamada a `filas.append`.
            ))
        # Evalúa `personaje.es_inmortal` y ejecuta el bloque si resulta verdadero.
        if personaje.es_inmortal:
            # Llama a `filas.append` para añadir un elemento a una lista.
            filas.append(('Inmortal', 'Sí'))
        # Evalúa `personaje.adicciones` y ejecuta el bloque si resulta verdadero.
        if personaje.adicciones:
            # Llama a `filas.append` para añadir un elemento a una lista.
            filas.append((
                # Completa los argumentos de la llamada a `filas.append`.
                'Conductas/adicciones simuladas (no diagnóstico)',
                ', '.join(personaje.adicciones),
            # Completa los argumentos de la llamada a `filas.append`.
            ))
        # Los cromosomas se añaden después de los atributos generales.
        # Llama a `filas.extend` para añadir varios elementos a una lista.
        filas.extend(
            # Completa los argumentos de la llamada a `filas.extend`.
            (
                # Completa los argumentos de la llamada a `filas.extend`.
                f"Cromosoma {numero:02d}",
                # Completa los argumentos de la llamada a `filas.extend`.
                f"Genes: {datos['genes']} | Poder: {datos['poder']}",
            # Cierra la llamada a `filas.extend`.
            # Cierra la llamada a `filas.extend`.
            )
            # Recorre `sorted(personaje.cromosomas.items())` y asigna cada elemento a `numero, datos`.
            for numero, datos in sorted(personaje.cromosomas.items())
        # Cierra la llamada a `filas.extend`.
        # Cierra la llamada a `filas.extend`.
        )

        # Guarda en `ancho_campo` el resultado de llamar a `max`.
        ancho_campo = max(len(campo) for campo, _ in filas)
        # Guarda en `ancho_dato` el valor fijo `84`.
        ancho_dato = 84
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Guarda en `borde` el resultado de `f"+-{'-' * ancho_campo}-+-{'-' * ancho_dato}-+"`.
        borde = f"+-{'-' * ancho_campo}-+-{'-' * ancho_dato}-+"
        # Guarda en `lineas` una lista con los elementos indicados.
        lineas = [
            # Añade este elemento a la estructura de datos `lineas`.
            f"FICHA DE {personaje.nombre_visible} (ID: {personaje.id})",
            # Añade este elemento a la estructura de datos `lineas`.
            borde,
            # Añade este elemento a la estructura de datos `lineas`.
            f"| {'CAMPO':<{ancho_campo}} | {'INFORMACIÓN':<{ancho_dato}} |",
            # Añade este elemento a la estructura de datos `lineas`.
            borde,
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        ]
        # El ajuste de línea mantiene la tabla dentro de un ancho fijo.
        # Recorre `filas` y asigna cada elemento a `campo, valor`.
        for campo, valor in filas:
            # Guarda en `renglones` una lista vacía.
            renglones = []
            # Recorre `str(valor).splitlines() or ['']` y asigna cada elemento a `fragmento`.
            for fragmento in str(valor).splitlines() or ['']:
                # Llama a `renglones.extend` para añadir varios elementos a una lista.
                renglones.extend(
                    # Ejecuta `textwrap.wrap` con los valores indicados y obtiene su resultado.
                    textwrap.wrap(
                        # Completa los argumentos de la llamada a `textwrap.wrap`.
                        fragmento, width=ancho_dato, break_long_words=True,
                        # Completa los argumentos de la llamada a `textwrap.wrap`.
                        break_on_hyphens=False
                    # Completa los argumentos de la llamada a `textwrap.wrap`.
                    ) or ['']
                # Cierra la llamada a `renglones.extend`.
                # Cierra la llamada a `renglones.extend`.
                )
            # Recorre `enumerate(renglones)` y asigna cada elemento a `indice, renglón`.
            for indice, renglón in enumerate(renglones):
                # Guarda en `etiqueta` el resultado de `campo if indice == 0 else ''`.
                etiqueta = campo if indice == 0 else ''
                # Llama a `lineas.append` para añadir un elemento a una lista.
                lineas.append(
                    # Completa los argumentos de la llamada a `lineas.append`.
                    f"| {etiqueta:<{ancho_campo}} | {renglón:<{ancho_dato}} |"
                # Cierra la llamada a `lineas.append`.
                # Cierra la llamada a `lineas.append`.
                )
        # Llama a `lineas.append` para añadir un elemento a una lista.
        lineas.append(borde)
        # Llama a `lineas.extend` para añadir varios elementos a una lista.
        lineas.extend(MENSAJE_CIERRE_FICHA)
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Devuelve `lineas` como resultado de la función.
        return lineas

    # Declara la función `guardar_informe_completo` y comienza su definición.
    def guardar_informe_completo(self):
        """Escribe las fichas genéticas desglosadas por generación y el árbol genealógico final."""
        # Guarda en `ruta_home` el resultado de llamar a `os.path.expanduser`.
        ruta_home = os.path.expanduser('~')
        # Guarda en `ruta_escritorio` el resultado de llamar a `os.path.join`.
        ruta_escritorio = os.path.join(ruta_home, 'Desktop', 'genoma_familiar_completo.txt')

        # Guarda en `contenido` una lista vacía.
        contenido = []
        # Llama a `contenido.append` para añadir un elemento a una lista.
        contenido.append("=========================================================================")
        # Llama a `contenido.append` para añadir un elemento a una lista.
        contenido.append("         REGISTRO GENÉTICO DE LA FAMILIA Y DESCENDENCIA (EDEN INFINITY)")
        # Llama a `contenido.append` para añadir un elemento a una lista.
        contenido.append("=========================================================================\n")

        # El índice evita recorrer todas las parejas por cada ficha de progenitor.
        # Guarda en `hijos_por_progenitor` un diccionario con las entradas indicadas.
        hijos_por_progenitor = {}
        # Recorre `self.registro_parejas` y asigna cada elemento a `padre, madre, hijo`.
        for padre, madre, hijo in self.registro_parejas:
            # Llama a `hijos_por_progenitor.setdefault(padre.id, []).append` para añadir un elemento a una lista.
            hijos_por_progenitor.setdefault(padre.id, []).append((hijo, madre))
            # Llama a `hijos_por_progenitor.setdefault(madre.id, []).append` para añadir un elemento a una lista.
            hijos_por_progenitor.setdefault(madre.id, []).append((hijo, padre))

        # Se reúnen fundadores, generaciones y nacimientos para no omitir personas
        # aunque ya no formen parte de la población activa.
        # Guarda en `personajes_por_id` una colección construida a partir de los elementos que cumplen su condición.
        personajes_por_id = {
            # Define el dato `personaje.id` y su valor o anotación `: personaje`.
            # Completa la expresión con `personaje.id: personaje` para calcular el valor que necesita la instrucción.
            personaje.id: personaje
            # Recorre `self.poblacion` y asigna cada elemento a `personaje`.
            for personaje in self.poblacion
        # Cierra la estructura compuesta que se inició en las líneas anteriores.
        }
        # Recorre `self.historial_generaciones` y asigna cada elemento a `generacion`.
        for generacion in self.historial_generaciones:
            # Llama a `personajes_por_id.update` para actualizar las entradas de una estructura.
            personajes_por_id.update(
                # Completa los argumentos de la llamada a `personajes_por_id.update`.
                (personaje.id, personaje) for personaje in generacion
            # Cierra la llamada a `personajes_por_id.update`.
            # Cierra la llamada a `personajes_por_id.update`.
            )
            # "Cabrón, no me copies el código original de ©IzanDragoMorato"
        # Recorre `self.registro_parejas` y asigna cada elemento a `padre, madre, hijo`.
        for padre, madre, hijo in self.registro_parejas:
            # Recorre `(padre, madre, hijo)` y asigna cada elemento a `personaje`.
            for personaje in (padre, madre, hijo):
                # Guarda en `personajes_por_id[personaje.id]` el resultado de `personaje`.
                personajes_por_id[personaje.id] = personaje

        # Guarda en `personajes_por_generacion` un diccionario con las entradas indicadas.
        personajes_por_generacion = {}
        # Recorre `personajes_por_id.values()` y asigna cada elemento a `personaje`.
        for personaje in personajes_por_id.values():
            # Llama a `personajes_por_generacion.setdefault(personaje.generacion, []).append` para añadir un elemento a una lista.
            personajes_por_generacion.setdefault(
                # Completa los argumentos de la llamada a `personajes_por_generacion.setdefault(personaje.generacion, []).append`.
                personaje.generacion, []
            # Completa los argumentos de la llamada a `personajes_por_generacion.setdefault(personaje.generacion, []).append`.
            ).append(personaje)

        # Se conserva el orden por género dentro de cada generación.
        # Recorre `sorted(personajes_por_generacion)` y asigna cada elemento a `gen_num`.
        for gen_num in sorted(personajes_por_generacion):
            # Guarda en `integrantes` el resultado de `personajes_por_generacion[gen_num]`.
            integrantes = personajes_por_generacion[gen_num]
            # Llama a `contenido.append` para añadir un elemento a una lista.
            contenido.append(f"\n=========================================================================")
            # Llama a `contenido.append` para añadir un elemento a una lista.
            contenido.append(f"   GENERACIÓN {gen_num} ({len(integrantes)} Integrantes)")
            # Llama a `contenido.append` para añadir un elemento a una lista.
            contenido.append(f"=========================================================================\n")

            # Recorre `self.ordenar_por_genero(integrantes)` y asigna cada elemento a `p`.
            for p in self.ordenar_por_genero(integrantes):
                # Llama a `contenido.extend` para añadir varios elementos a una lista.
                contenido.extend(
                    # Ejecuta `self.generar_tabla_personaje` con los valores indicados y obtiene su resultado.
                    self.generar_tabla_personaje(p, hijos_por_progenitor)
                # Cierra la llamada a `contenido.extend`.
                # Cierra la llamada a `contenido.extend`.
                )
                # Llama a `contenido.append` para añadir un elemento a una lista.
                contenido.append('')

        # El esquema ASCII complementa las relaciones incluidas en cada ficha.
        # Llama a `contenido.extend` para añadir varios elementos a una lista.
        contenido.extend(self.generar_arbol_ascii())

        # Solo los errores de escritura del sistema operativo se traducen en un aviso.
        # Inicia el bloque cuyo posible error se gestionará en los manejadores siguientes.
        try:
        # "Cabrón, no me copies el código original de ©IzanDragoMorato"
            # Ejecuta `os.makedirs` con los valores indicados y obtiene su resultado.
            os.makedirs(os.path.dirname(ruta_escritorio), exist_ok=True)
            # Ejecuta el bloque dentro del contexto `open(ruta_escritorio, 'w', encoding='utf-8') as f`.
            with open(ruta_escritorio, 'w', encoding='utf-8') as f:
                # Ejecuta `f.write` con los valores indicados y obtiene su resultado.
                f.write('\n'.join(contenido))
            
            # Llama a `print` para mostrar información en la salida.
            print(f"\n📄 Archivo con todas las generaciones y el árbol genealógico guardado con éxito.")
            # Llama a `print` para mostrar información en la salida.
            print(f"Ruta completa: '{ruta_escritorio}'")
        # Captura `OSError` y la asigna a `e` para gestionar ese error.
        except OSError as e:
            # Llama a `print` para mostrar información en la salida.
            print(f"\n Error al guardar el archivo en el Escritorio: {e}")

# Evalúa `__name__ == '__main__'` y ejecuta el bloque si resulta verdadero.
if __name__ == '__main__':
    # Inicia el mundo y ejecuta la simulación interactiva de generaciones.
    # Guarda en `motor` el resultado de llamar a `MotorSimulacion`.
    motor = MotorSimulacion()
    # Ejecuta `motor.inicializar_mundo` con los valores indicados y obtiene su resultado.
    motor.inicializar_mundo()
    # Ejecuta `motor.ejecutar_simulacion` con los valores indicados y obtiene su resultado.
    motor.ejecutar_simulacion()