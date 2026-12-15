# API reference

Referencia generada automáticamente desde los docstrings de todas las funciones
con [mkdocstrings](https://mkdocstrings.github.io/). Útil para agentes.

Importa la librería de la siguiente forma:

```py
import ubigeos_peru as ubg
```

## Resumen

| Función | Descripción |
|---|---|
| [`get_departamento`][ubigeos_peru.get_departamento] | Devuelve el departamento de un ubigeo. |
| [`get_provincia`][ubigeos_peru.get_provincia] | Devuelve la provincia de un ubigeo. |
| [`get_distrito`][ubigeos_peru.get_distrito] | Devuelve el distrito de un ubigeo. |
| [`get_ubigeo`][ubigeos_peru.get_ubigeo] | Devuelve el ubigeo de una ubicación. |
| [`validate_departamento`][ubigeos_peru.validate_departamento] | Valida y normaliza un departamento. |
| [`validate_provincia`][ubigeos_peru.validate_provincia] | Valida y normaliza una provincia. |
| [`validate_distrito`][ubigeos_peru.validate_distrito] | Valida y normaliza un distrito. |
| [`get_macrorregion`][ubigeos_peru.get_macrorregion] | Devuelve la macrorregión de un departamento o ubigeo. |
| [`cargar_diccionario`][ubigeos_peru.cargar_diccionario] | Carga un diccionario de recursos. |

## Conversión de ubigeo a ubicación

Obtienen el nombre del departamento, la provincia o el distrito a partir de un
código de ubigeo. Aceptan un valor individual (`str` o `int`) o una serie de
`pandas`/`polars`, y devuelven el mismo tipo de entrada.

::: ubigeos_peru.get_departamento
    options:
      heading_level: 3

::: ubigeos_peru.get_provincia
    options:
      heading_level: 3

::: ubigeos_peru.get_distrito
    options:
      heading_level: 3

## Conversión de ubicación a ubigeo

::: ubigeos_peru.get_ubigeo
    options:
      heading_level: 3

## Validación y normalización

::: ubigeos_peru.validate_departamento
    options:
      heading_level: 3

::: ubigeos_peru.validate_provincia
    options:
      heading_level: 3

::: ubigeos_peru.validate_distrito
    options:
      heading_level: 3

## Macrorregiones

::: ubigeos_peru.get_macrorregion
    options:
      heading_level: 3

## Utilidades

::: ubigeos_peru.cargar_diccionario
    options:
      heading_level: 3
