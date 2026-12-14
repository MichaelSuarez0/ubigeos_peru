# API reference

Referencia de las funciones públicas de `ubigeos_peru`. Puedes importar todas
ellas directamente desde el paquete:

```py
import ubigeos_peru as ubg
```

!!! note "En construcción"
    Esta sección irá creciendo con la referencia detallada de cada función,
    incluyendo ejemplos y el detalle de todos sus parámetros.

## Conversión de ubigeo a ubicación

Obtienen el nombre del departamento, la provincia o el distrito a partir de un
código de ubigeo. Aceptan un valor individual (`str` o `int`) o una serie de
`pandas`/`polars`, y devuelven el mismo tipo de entrada.

| Función | Descripción |
|---|---|
| [`get_departamento`](#get_departamento) | Devuelve el departamento de un ubigeo. |
| [`get_provincia`](#get_provincia) | Devuelve la provincia de un ubigeo. |
| [`get_distrito`](#get_distrito) | Devuelve el distrito de un ubigeo. |

### `get_departamento`

```py
ubg.get_departamento(
    ubigeo,
    institucion="inei",
    divide_lima=False,
    normalize=False,
    on_error="raise",
)
```

**Parámetros**

| Parámetro | Tipo | Descripción |
|---|---|---|
| `ubigeo` | `str`, `int` o serie | Código de ubigeo (también acepta una columna de pandas o polars). |
| `institucion` | `"inei"`, `"reniec"` o `"sunat"` | Base de datos a usar. Por defecto, `"inei"`. |
| `divide_lima` | `bool` | Separa Lima Metropolitana de Lima Región. Por defecto, `False`. |
| `normalize` | `bool` | Devuelve el nombre en mayúsculas y sin acentos. Por defecto, `False`. |
| `on_error` | `"raise"`, `"warn"`, `"ignore"`, `"capitalize"` o `"coerce"` | Comportamiento ante ubigeos inválidos. Por defecto, `"raise"`. |

**Ejemplo**

```py
ubg.get_departamento("010101")              # "Amazonas"
ubg.get_departamento(150140, divide_lima=True)  # "Lima Metropolitana"
ubg.get_departamento("150140", normalize=True)  # "LIMA"
```

### `get_provincia`

```py
ubg.get_provincia(
    ubigeo,
    institucion="inei",
    normalize=False,
    on_error="raise",
)
```

Acepta los mismos parámetros que `get_departamento`, excepto `divide_lima`.

```py
ubg.get_provincia("1201")   # "Huancayo"
```

### `get_distrito`

```py
ubg.get_distrito(
    ubigeo,
    institucion="inei",
    normalize=False,
    on_error="raise",
)
```

Acepta los mismos parámetros que `get_provincia`.

```py
ubg.get_distrito("150110")  # "Comas"
```

## Conversión de ubicación a ubigeo

### `get_ubigeo`

```py
ubg.get_ubigeo(
    ubicacion,
    level="departamentos",
    institucion="inei",
    on_error="raise",
)
```

Obtiene el código de ubigeo a partir del nombre de una ubicación.

| Parámetro | Tipo | Descripción |
|---|---|---|
| `ubicacion` | `str` o serie | Nombre de la ubicación. |
| `level` | `"departamentos"`, `"provincias"` o `"distritos"` | Nivel de la ubicación buscada. Por defecto, `"departamentos"`. |
| `institucion` | `"inei"`, `"reniec"` o `"sunat"` | Base de datos a usar. Por defecto, `"inei"`. |
| `on_error` | `"raise"`, `"warn"`, `"ignore"`, `"capitalize"` o `"coerce"` | Comportamiento ante ubicaciones inválidas. Por defecto, `"raise"`. |

```py
ubg.get_ubigeo("Madre de dios", "departamentos")  # "17"
ubg.get_ubigeo("Lince", "distritos")              # "150116"
```

## Validación y normalización

### `validate_departamento`

```py
ubg.validate_departamento(
    departamento,
    normalize=False,
    fuzzy_match=True,
    on_error="raise",
)
```

Valida y devuelve el nombre oficial de un departamento. Si `fuzzy_match` es
`True`, corrige errores de escritura y variaciones de acentos o mayúsculas.

```py
ubg.validate_departamento("HUANUCO")  # "Huánuco"
```

### `validate_provincia`

```py
ubg.validate_provincia(
    provincia,
    normalize=False,
    fuzzy_match=True,
    on_error="raise",
)
```

Valida y devuelve el nombre oficial de una provincia.

### `validate_distrito`

```py
ubg.validate_distrito(
    distrito,
    normalize=False,
    fuzzy_match=True,
    on_error="raise",
)
```

Valida y devuelve el nombre oficial de un distrito.

## Macrorregiones

### `get_macrorregion`

```py
ubg.get_macrorregion(
    departamento_o_ubigeo,
    institucion="inei",
    normalize=False,
    on_error="raise",
)
```

Devuelve la macrorregión a la que pertenece un departamento (o un ubigeo). Las
instituciones disponibles son `"inei"`, `"minsa"` y `"ceplan"`.

## Utilidades

### `cargar_diccionario`

```py
ubg.cargar_diccionario(resource_name)
```

Carga uno de los diccionarios de recursos incluidos en la librería. Los valores
admitidos son `"departamentos"`, `"provincias"`, `"distritos"`,
`"macrorregiones"`, `"equivalencias"`, `"otros"` e `"inverted"`.

```py
departamentos = ubg.cargar_diccionario("departamentos")
```
