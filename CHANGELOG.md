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

