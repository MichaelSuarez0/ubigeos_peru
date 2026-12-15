## [0.2.6] - 2026-12-15

### 🐛 Bug Fixes

- Añadir 'on_error' para get_departamento - ([4a96cd4](https://github.com/MichaelSuarez0/ubigeos-peru/commit/4a96cd419b1bb93cf5cdb603f925c527b1e36308))

### 📚 Documentation

- Añadir zensical para documentación estática - ([599ef2d](https://github.com/MichaelSuarez0/ubigeos-peru/commit/599ef2d1a104821eaf0897b3e59cbccaa52bc3eb))
- Crear grupo de dependencias para docs - ([f6b2c39](https://github.com/MichaelSuarez0/ubigeos-peru/commit/f6b2c39a6e824c1ba24b9106ac0961715f6a13f7))
- Añade mkdocstrings - ([384f9cc](https://github.com/MichaelSuarez0/ubigeos-peru/commit/384f9cca723ce33ccdf1ac07f08833fc17c6a766))
- Quita usos deprecados en docstrings - ([fb74479](https://github.com/MichaelSuarez0/ubigeos-peru/commit/fb7447983a694b77aa0f4802115bae95b4ccb931))
- Corre formateador incluyendo pydocstringformatter - ([63a50f4](https://github.com/MichaelSuarez0/ubigeos-peru/commit/63a50f45171cd4079bb9803a9caf3408576d96c6))
- Mejora entradas de api e introducción - ([4114fb9](https://github.com/MichaelSuarez0/ubigeos-peru/commit/4114fb90b4fe6575f36182cb3a10c48bc4db837b))
- Añade site-url para desplegar a Github Pages - ([bcef697](https://github.com/MichaelSuarez0/ubigeos-peru/commit/bcef69720419b23fd1c4b7d4c3f6374a0b050ea0))

### ⚙️ Miscellaneous Tasks

- Actualiza release.yml y cliff.toml - ([fd6c2b7](https://github.com/MichaelSuarez0/ubigeos-peru/commit/fd6c2b7b0715ee85529761cba245e373b64c4e31))

## [0.2.5] - 2026-12-11

### 🐛 Bug Fixes

- **(security)** Elimina orjson como dependencia y usa json (stdlib)

### ⚙️ Miscellaneous Tasks

- Reemplaza black por ruff para formatear dicts

## [0.2.4] - 2026-12-08

### 📚 Documentation

- Añade bagdes al README, un ejemplo rápido y simplifica documentación posterior
- Añade project.urls a pyproject.toml
- Cambia correo de contacto en pyproject.toml
- Mejora parafraseo en ejemplo rápido

### ⚙️ Miscellaneous Tasks

- Actualizar dependencias en el lock
- Quitar archivos y dependencias dev no utilizadas
- Añade soporte para Python >3.13 y añade palabras clave
- Añade workflow de test para varias versiones de Python
- Borra ci.yml para separar responsabilidades
- Añade grupo de dependencias test
- Test.yml corre con grupo de test
- Añade soporte para Python 3.10

## [0.2.3] - 2026-08-12

### 🐛 Bug Fixes

- Reniec database observations

### 🚜 Refactor

- Cambiar SeriesLike a Narwhals ([#26](https://github.com/MichaelSuarez0/ubigeos_peru/issues/26)):

### 📚 Documentation

- Added some tutorials in docs/

### ⚙️ Miscellaneous Tasks

- Añade workflows para lanzar nueva versión de la librería y para publicar a PyPi
- Borra requirements.txt y otros archivos no utilizados
- Agrega narwhals como dependencia
- Añade CODEOWNERS
- Cambiar url de los issues en el cliff.toml
- Borra carpeta de Rust
- Updates release.yml to use git-cliff
- Agrega bump-my-version y quita commitizen; actualiza dependencias
- Formatea código con ruff

