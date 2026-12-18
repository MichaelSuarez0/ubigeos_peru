<div class="ug-hero" markdown>

<div class="ug-hero__head" markdown>

Open source · MIT · Python 3.10+
{: .ug-hero__badge }

# ubigeos-peru { .ug-hero__title }

</div>

<div class="ug-hero__content" markdown>

Convierte códigos de ubigeo del Perú en **departamentos**, **provincias** y
**distritos** —y viceversa— desde Python, pandas o polars.
{: .ug-hero__lead }

<div class="ug-hero__actions" markdown>
[Empezar ahora](getting-started.md){ .md-button .md-button--primary }
[Ver la referencia](api.md){ .md-button }
</div>

</div>

<div class="ug-hero__code" markdown>
<div class="ug-codebar" aria-hidden="true"><span></span><span></span><span></span></div>

```python
import ubigeos_peru as ubg

ubg.get_departamento(150140)
# 'Lima'
ubg.get_provincia(150140)
# 'Lima'
ubg.get_distrito(150140)
# 'Santiago de Surco'
```

</div>

</div>

<div class="ug-stats" aria-label="Cobertura de la base de datos INEI 2025">
  <div class="ug-stat">
    <span class="ug-stat__value">25</span>
    <span class="ug-stat__label">departamentos</span>
  </div>
  <div class="ug-stat">
    <span class="ug-stat__value">196</span>
    <span class="ug-stat__label">provincias</span>
  </div>
  <div class="ug-stat">
    <span class="ug-stat__value">1 891</span>
    <span class="ug-stat__label">distritos</span>
  </div>
</div>

<div class="ug-chips">
  <span class="ug-chip"><strong>pandas</strong> &amp; <strong>polars</strong></span>
  <span class="ug-chip"><strong>INEI</strong> · RENIEC · SUNAT</span>
  <span class="ug-chip"><strong>normalize=True</strong></span>
  <span class="ug-chip"><strong>tipos</strong> incluidos (.pyi)</span>
</div>

`ubigeos_peru` es una librería de código abierto (MIT) que facilita el trabajo con
los códigos de ubigeo peruanos: consulta departamentos, provincias y distritos,
normaliza nombres oficiales y cruza información geográfica con bases de datos
como la **ENAHO**.

## Explora la documentación

<div class="grid cards" markdown>

-   :material-map-marker-radius:{ .xl .middle } __¿Qué es ubigeos_peru?__

    ---

    Conoce la librería, para qué sirve, y las bases de datos que la alimentan.

    [:octicons-arrow-right-24: Leer la introducción](que-es-ubigeos-peru.md)

-   :material-rocket-launch:{ .xl .middle } __Getting started__

    ---

    Aprende a usar `ubigeos_peru` en 15 minutos con un caso práctico
    sobre un DataFrame de la ENAHO.

    [:octicons-arrow-right-24: Comenzar](getting-started.md)

-   :material-book-open-variant:{ .xl .middle } __API reference__

    ---

    Consulta la referencia completa de las funciones públicas, sus parámetros y los valores que devuelven.

    [:octicons-arrow-right-24: Ver la referencia](api.md)

</div>

## Instalación

<div class="ug-install" markdown>

<div class="ug-install__text" markdown>

### Listo en un comando

Instala la librería desde PyPI y empieza a convertir ubigeos en tu siguiente
análisis. Compatible con **pandas** y **polars**.

</div>

```shell
pip install ubigeos-peru
```

</div>

<div class="ug-links" markdown>
[PyPI](https://pypi.org/project/ubigeos-peru) ·
[Repositorio](https://github.com/MichaelSuarez0/ubigeos_peru) ·
[Issues](https://github.com/MichaelSuarez0/ubigeos_peru/issues) ·
[Changelog](https://github.com/MichaelSuarez0/ubigeos_peru/blob/main/CHANGELOG.md)
</div>
