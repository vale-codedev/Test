# Test

Proyecto Python minimo para realizar consultas a un agente con acceso a internet.

## Requisitos

- Python 3.10 o superior
- Una clave de API de OpenAI en la variable de entorno `OPENAI_API_KEY`

## Instalacion

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Uso

```bash
python internet_agent.py "Resume las noticias mas recientes sobre inteligencia artificial"
```

Tambien puedes iniciar el modo interactivo:

```bash
python internet_agent.py
```

El agente usa la API de Responses de OpenAI con una herramienta de busqueda web para responder con informacion actual.
