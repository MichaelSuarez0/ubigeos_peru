# Justfile para formateo y limpieza del código

# Usa shell bash en sistemas Windows/WSL/Unix
set shell := ["powershell.exe", "-Command"]

format-all:
    uv run ruff check --fix . --exit-zero
    uv run ruff format .
    uv run pydocstringformatter --write src/

# Revisa (sin escribir) si los docstrings necesitan formato
format-docs-check:
    uv run pydocstringformatter --exit-code src/

# Levanta el sitio de documentación en modo desarrollo
docs-serve:
    uv run --group docs zensical serve

# Compila el sitio de documentación
docs-build:
    uv run --group docs zensical build --clean

test:
    uv run pytest
