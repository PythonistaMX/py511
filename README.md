# py511 · Ollama programático con Python

Taller compacto de 8 horas. En 8 horas escribes un módulo en Python que, con un modelo local en Ollama, clasifica una solicitud, consulta el documento pertinente y devuelve una respuesta validada.

Autor: José Luis Chiquete Valdivieso.

Esta obra está bajo una [Licencia Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/). Véase el archivo `LICENSE`.

## Qué se construye

Siete *notebooks* (00 a 06) que recorren, en este orden, la prueba del servidor, un cliente HTTP de la API de Ollama, la biblioteca oficial `ollama-python`, una salida JSON validada, una llamada a herramientas de una ronda, una búsqueda por *embeddings* en memoria y el módulo integrador `responder(pregunta) -> Respuesta`.

El caso de las carpetas `data/` (la organización de ejemplo «Taller Norte» y sus tres documentos) **no es el objetivo del taller**. Une los ejemplos. Cada técnica se presenta primero de forma general, se aplica después a esos documentos y se cierra con una nota sobre cómo usarla en otros dominios. Para cambiar de dominio basta con sustituir el contenido de `data/` y, si acaso, el esquema de `asistente/salida.py`.

## Requisitos previos

- Python 3.11 o posterior (el material se verificó con Python 3.13.5).
- Un servidor de *Ollama* en marcha, con los modelos ya descargados (no se bajan en clase).
- Las bibliotecas de `requirements.txt`.

## Entorno de trabajo

El repositorio incluye `.devcontainer/` para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*, con *Python* 3.12 y las dependencias de `requirements.txt`. *Jupyter* corre dentro del contenedor. No se usa una máquina virtual.

*Ollama* no se instala dentro del contenedor: hay que tenerlo en el anfitrión (en *VS Code* local el contenedor usa `host.docker.internal:11434`) o, en *Codespaces*, apuntar `OLLAMA_HOST` a un servidor alcanzable (secreto de Codespaces o archivo `.env`, que no se confirma).

## Preparación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En otra terminal, arranca el servidor en el bucle local y descarga los modelos (una sola vez, antes del taller):

```bash
ollama serve
ollama pull qwen3:1.7b
ollama pull qwen3-embedding:0.6b
```

La dirección por omisión es `http://localhost:11434`. Si el servidor está en otra dirección, define la variable de entorno `OLLAMA_HOST` (con o sin el esquema `http://`). Los nombres de los modelos se pueden cambiar con `PY511_MODELO_CHAT` y `PY511_MODELO_EMBEDDINGS`. El directorio del corpus se puede cambiar con `PY511_DATA_DIR`.

Abre Jupyter Lab en la raíz de este repositorio:

```bash
jupyter lab
```

## Versiones verificadas

Consultadas el **27-nov-2026** (America/Mexico_City).

| Componente | Versión | Fuente |
| --- | --- | --- |
| Ollama (servidor) | v0.40.18 (publicada el 24-nov-2026) | https://github.com/ollama/ollama/releases/tag/v0.40.18 |
| `ollama` (biblioteca de Python) | 0.6.3 | https://pypi.org/pypi/ollama/json |
| `httpx` | 0.29.0 | https://pypi.org/pypi/httpx/json |
| `pydantic` | 2.14.4 | https://pypi.org/pypi/pydantic/json |
| `numpy` | 2.5.5 | https://pypi.org/pypi/numpy/json |
| `openai` | 3.60.0 | https://pypi.org/pypi/openai/json |
| `jupyterlab` | 4.6.6 | https://pypi.org/pypi/jupyterlab/json |
| `ipykernel` | 7.4.0 | https://pypi.org/pypi/ipykernel/json |
| `python-dotenv` | 1.2.4 | https://pypi.org/pypi/python-dotenv/json |

Documentación de la API de *Ollama* consultada el 27-nov-2026: https://docs.ollama.com/api y https://github.com/ollama/ollama/blob/main/docs/api.md. Documentación de la biblioteca: https://github.com/ollama/ollama-python.

## Modelos del taller

Se eligieron etiquetas ligeras de la familia *qwen3*, coherentes con las demos de py521, y se confirmó el 27-nov-2026, contra *Ollama* v0.40.18, que cubren lo que enseña esta compacta:

| Etiqueta | Uso en el taller | Capacidades comprobadas |
| --- | --- | --- |
| `qwen3:1.7b` | Chat, salida estructurada y herramientas de una ronda | `completion`, `tools`, `thinking` (el valor por omisión de `think` es `true` en este modelo; en el taller se envía `think=False` cuando no se quiere la cadena de razonamiento) |
| `qwen3-embedding:0.6b` | *Embeddings* y búsqueda en memoria | `embedding` (vectores de 1024 dimensiones en la comprobación) |

Si en otro equipo `qwen3:1.7b` no ofreciera herramientas o salida estructurada, la alternativa de la misma familia es `qwen3:8b`, que exige más memoria.

## *Notebooks*

| Archivo | Contenido |
| --- | --- |
| `00_prueba_minima_del_servidor.ipynb` | Prueba mínima del servidor y fijación de los modelos |
| `01_api_http_nativa.ipynb` | Cliente HTTP de la API: chat, flujo y tokens por segundo |
| `02_biblioteca_ollama_python.ipynb` | Biblioteca oficial, semilla y tabla de clientes |
| `03_salida_estructurada.ipynb` | Salida JSON validada con un esquema |
| `04_llamada_a_herramientas.ipynb` | Función de una ronda para consultar una sección |
| `05_embeddings_y_busqueda_semantica.ipynb` | *Embeddings* y búsqueda en memoria |
| `06_modulo_integrador.ipynb` | Módulo `responder(pregunta) -> Respuesta` |

Las soluciones para la persona instructora están en `soluciones/`, con el mismo nombre y el sufijo `_soluciones`. Los *notebooks* se entregan **sin salidas** ejecutadas.

## El módulo `asistente/`

El paquete contiene la implementación de referencia del proyecto final. En el *notebook* 06 se integra `responder()` a partir de las piezas de los *notebooks* 03 a 05; después se puede comparar con `asistente/responder.py` o con la carpeta `soluciones/`.

| Módulo | Responsabilidad |
| --- | --- |
| `config.py` | Servidor, nombres de modelo y directorio `data/` |
| `corpus.py` | Lectura genérica de documentos Markdown por secciones |
| `salida.py` | Esquema Pydantic `Respuesta` |
| `herramientas.py` | Función `consultar_seccion(archivo, seccion)` |
| `embeddings.py` | *Embeddings*, normalización, similitud coseno y búsqueda |
| `responder.py` | Integración: busca, llama al modelo, valida y reintenta una vez |

Las pruebas unitarias que no necesitan un modelo están en `tests/`. Desde la raíz del repositorio:

```bash
python -m unittest discover -s tests -v
```

## Cómo cambiar de dominio

1. Sustituye los archivos de `data/` por los documentos del nuevo dominio, en Markdown con secciones de segundo nivel (`## título`).
2. Si el contrato de salida cambia, ajusta `asistente/salida.py`.
3. No hace falta editar la lógica de búsqueda ni la de la herramienta: ambas reciben el directorio y los nombres de sección como parámetros.

## Qué no entra en esta compacta

No se usa `AsyncClient` ni se exige `asyncio` como prerrequisito. Quedan fuera de las sesiones de clase la gestión avanzada de modelos y el *Modelfile*, la entrada con imágenes y las bibliotecas de orquestación. Esas ampliaciones pertenecen a una edición más larga, no a este taller de 8 horas.
