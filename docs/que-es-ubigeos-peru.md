# ¿Qué es ubigeos-peru?

`ubigeos-peru` es una librería de Python de código abierto (licencia MIT) que
convierte los códigos de ubigeo del Perú en su **departamento**, **provincia** o
**distrito**, y también hace el proceso inverso: a partir del nombre de una
ubicación obtiene su código.

Además, incluye métodos para limpiar y validar nombres oficiales, consultar
macrorregiones y obtener metadatos geográficos como la capital, la superficie o
la altitud.

La librería está pensada para trabajar con bases de datos peruanas como la
**ENAHO**, y se integra de forma nativa con `pandas` y `polars`.

## ¿Por qué esto es necesario?

Dos casos típicos:

### Convertir ubigeos

Tienes un módulo de la ENAHO con una columna `UBIGEO`. No obstante,
la base de datos no te dice a qué departamento y provincia pertenece cada ubigeo.

Esto se puede convertir rápidamente con `ubg.get_departamento` o `ubg.get_provincia` 
o incluso `ubg.get_distrito`, según la necesidad

```py
import pandas as pd
import ubigeos_peru as ubg

df = pd.DataFrame({"UBIGEO": [10101, 150101, 80101, 100101]})

df["DEPARTAMENTO"] = ubg.get_departamento(df["UBIGEO"])
df["PROVINCIA"] = ubg.get_provincia(df["UBIGEO"])

print(df[["UBIGEO", "DEPARTAMENTO", "PROVINCIA"]])
```

```text
   UBIGEO DEPARTAMENTO    PROVINCIA
0   10101     Amazonas  Chachapoyas
1  150101         Lima         Lima
2   80101        Cusco        Cusco
3  100101      Huánuco      Huánuco
```

Sin `ubigeos_peru` tendrías que descargar un diccionario de ubigeos y hacer el
`merge` manualmente, lidiando con inconsistencias entre versiones, nombres no
normalizados y códigos desactualizados.

### Normalizar nombres de lugares

Otro caso típico: tienes una base de datos (por ejemplo SIDPOL) que tiene columnas con los
nombres de los departamentos, provincias y distritos. No obstante, los nombres aparecen
en mayúsculas y sin tildes. Esto afecta la parte del análisis, pues necesitamos que los
nombres aparezcan bien escritos para las visualizaciones.


```py
import pandas as pd
import ubigeos_peru as ubg

df = pd.DataFrame({"UBIGEO": [10101, 150101, 80101, 100101]})

df["DEPARTAMENTO"] = ubg.get_departamento(df["UBIGEO"])
df["PROVINCIA"] = ubg.get_provincia(df["UBIGEO"])

print(df[["UBIGEO", "DEPARTAMENTO", "PROVINCIA"]])
```


## Características principales

- **Soporte multi-institucional**: consulta códigos de ubigeo del INEI, la
  Reniec y, de forma parcial, la Sunat.
- **Normalización inteligente**: manejo automático de acentos, mayúsculas y
  errores de escritura para validar ubicaciones.
- **Optimizado para datos grandes**: más de 1 000 000 de consultas por segundo.
- **Carga diferida**: los recursos se cargan solo cuando se necesitan, usando
  una única instancia (patrón singleton).

## Bases de datos incluidas

| Base de datos | Fuente | Estado |
|---|---|---|
| `ubigeos_inei_2025` | Directorio Nacional de Gobiernos Regionales, Municipalidades Provinciales, Distritales y de Centros Poblados 2025 | Actualizada |
| `ubigeos_reniec_2025` | Solicitud de acceso a la información pública N.º 1931-2025 | Actualizada |
| `ubigeos_sunat_2019` | Base de datos de la SUNAT | Parcial, no apta para producción |

## Instalación

```shell
pip install ubigeos-peru
```

Con `uv`:

```shell
uv add ubigeos-peru
```

## Siguientes pasos

<div class="grid cards" markdown>

-   :material-rocket-launch:{ .xl .middle } __Getting started__

    ---

    Tutorial de 15 minutos con ejemplos paso a paso.

    [:octicons-arrow-right-24: Comenzar](getting-started.md)

-   :material-book-open-variant:{ .xl .middle } __API reference__

    ---

    Funciones públicas, parámetros y valores de retorno.

    [:octicons-arrow-right-24: Ver la referencia](api.md)

</div>
