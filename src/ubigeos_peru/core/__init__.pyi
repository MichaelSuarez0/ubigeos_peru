from typing import Any, Literal, overload

from narwhals.typing import IntoSeriesT

# ----------------------------------------------------------------------
# VALIDADORES Y GETTERS UBIGEOS
# ----------------------------------------------------------------------

@overload
def get_departamento(
    ubigeo: str,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    divide_lima: bool = False,
    normalize: bool = False,
) -> str: ...
@overload
def get_departamento(
    ubigeo: int,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    divide_lima: bool = False,
    normalize: bool = False,
) -> str: ...
@overload
def get_departamento(
    ubigeo: IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    divide_lima: bool = False,
    normalize: bool = False,
) -> IntoSeriesT: ...
def get_departamento(
    ubigeo: str | int | IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    divide_lima: bool = False,
    normalize: bool = False,
) -> str | IntoSeriesT: ...
@overload
def get_provincia(
    ubigeo: str,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    normalize: bool = False,
) -> str: ...
@overload
def get_provincia(
    ubigeo: int,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    normalize: bool = False,
) -> str: ...
@overload
def get_provincia(
    ubigeo: IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    normalize: bool = False,
) -> IntoSeriesT: ...
def get_provincia(
    ubigeo: str | int | IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
    normalize: bool = False,
) -> str | IntoSeriesT: ...
@overload
def get_distrito(
    ubigeo: str,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "coerce", "ignore", "capitalize"] = "raise",
    normalize: bool = False,
) -> str: ...
@overload
def get_distrito(
    ubigeo: int,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "coerce", "ignore", "capitalize"] = "raise",
    normalize: bool = False,
) -> str: ...
@overload
def get_distrito(
    ubigeo: IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "coerce", "ignore", "capitalize"] = "raise",
    normalize: bool = False,
) -> IntoSeriesT: ...
def get_distrito(
    ubigeo: str | int | IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    on_error: Literal["raise", "warn", "coerce", "ignore", "capitalize"] = "raise",
    normalize: bool = False,
) -> str | IntoSeriesT: ...
@overload
def get_macrorregion(
    departamento_o_ubigeo: str,
    institucion: Literal["inei", "minsa", "ceplan"] = "inei",
    normalize: bool = False,
) -> str: ...
@overload
def get_macrorregion(
    departamento_o_ubigeo: int,
    institucion: Literal["inei", "minsa", "ceplan"] = "inei",
    normalize: bool = False,
) -> str: ...
@overload
def get_macrorregion(
    departamento_o_ubigeo: IntoSeriesT,
    institucion: Literal["inei", "minsa", "ceplan"] = "inei",
    normalize: bool = False,
) -> IntoSeriesT: ...
def get_macrorregion(
    departamento_o_ubigeo: str | int | IntoSeriesT,
    institucion: Literal["inei", "minsa", "ceplan"] = "inei",
    normalize: bool = False,
) -> str | IntoSeriesT: ...
@overload
def get_ubigeo(
    ubicacion: str,
    level: Literal["departamentos", "provincias", "distritos"] = "departamentos",
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
) -> str: ...
@overload
def get_ubigeo(
    ubicacion: IntoSeriesT,
    level: Literal["departamentos", "provincias", "distritos"] = "departamentos",
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
) -> IntoSeriesT: ...
def get_ubigeo(
    ubicacion: str | IntoSeriesT,
    level: Literal["departamentos", "provincias", "distritos"] = "departamentos",
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
) -> str | IntoSeriesT: ...
@overload
def validate_departamento(
    departamento: str,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> str: ...
@overload
def validate_departamento(
    departamento: IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> IntoSeriesT: ...
def validate_departamento(
    departamento: str | IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> str | IntoSeriesT: ...
@overload
def validate_provincia(
    provincia: str,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> str: ...
@overload
def validate_provincia(
    provincia: IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> IntoSeriesT: ...
def validate_provincia(
    provincia: str | IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> str | IntoSeriesT: ...
@overload
def validate_distrito(
    distrito: str,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> str: ...
@overload
def validate_distrito(
    distrito: IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> IntoSeriesT: ...
def validate_distrito(
    distrito: str | IntoSeriesT,
    institucion: Literal["inei", "reniec", "sunat"] = "inei",
    normalize: bool = False,
    fuzzy_match: bool = False,
    on_error: Literal["raise", "warn", "ignore", "capitalize", "coerce"] = "raise",
) -> str | IntoSeriesT: ...
def cargar_diccionario(
    resource_name: Literal[
        "departamentos",
        "provincias",
        "distritos",
        "macrorregiones",
        "equivalencias",
        "otros",
        "inverted",
    ],
) -> dict[str, Any]: ...
