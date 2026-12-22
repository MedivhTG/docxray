import math
import struct
from base64 import b16encode, b64encode
from collections.abc import Callable
from decimal import Decimal
from typing import Any

from .w3cdtf import W3CDTFDateTime


class UnionSerializer:
    def __init__(self, *serializers: Callable[[Any], str]) -> None:
        if not serializers:
            raise ValueError("Must be passed min 1 serializer")
        self.serializers = serializers

    def __call__(self, value: Any) -> Any:
        if value is None:
            return None
        exc = None
        for ser in self.serializers:
            try:
                return ser(value)
            except Exception as e:  # noqa: BLE001
                exc = e
        if exc is not None:
            raise exc
        raise ValueError("Unreachable code")


def w3cdtf(value: W3CDTFDateTime) -> str:
    sers = [xs_datetime, xs_date, xs_gyear_month, xs_gyear]
    serialized = None
    exc = None
    for ser in sers:
        try:
            serialized = ser(value)
            break
        except Exception as e:  # noqa: BLE001
            exc = e
    if serialized is not None:
        return serialized
    if exc:
        raise exc
    raise ValueError("Unreachable code")


# XSD


def xs_any(value: Any) -> str:
    return str(value)


def xs_datetime(value: W3CDTFDateTime) -> str:
    if isinstance(value, W3CDTFDateTime):
        return value.str_datetime()
    return W3CDTFDateTime.from_datetime_python(value).str_datetime()


def xs_date(value: W3CDTFDateTime) -> str:
    if isinstance(value, W3CDTFDateTime):
        return value.str_date()
    return W3CDTFDateTime.from_datetime_python(value).str_date()


def xs_gyear_month(value: W3CDTFDateTime) -> str:
    if isinstance(value, W3CDTFDateTime):
        return value.str_gyearmonth()
    return W3CDTFDateTime.from_datetime_python(value).str_gyearmonth()


def xs_gyear(value: W3CDTFDateTime) -> str:
    if isinstance(value, W3CDTFDateTime):
        return value.str_gyear()
    return W3CDTFDateTime.from_datetime_python(value).str_gyear()


def xs_boolean(value: bool) -> str:
    if isinstance(value, bool):
        return str(value).lower()
    raise TypeError("Not an bool")


def xs_float(value: float) -> str:
    if not isinstance(value, float):
        raise TypeError("Not an float")
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "INF" if value > 0 else "-INF"
    try:
        v32 = struct.unpack(">f", struct.pack(">f", value))[0]
    except OverflowError:
        return "INF" if value > 0 else "-INF"
    s = repr(v32)
    if s == "-0.0":
        return "-0"
    if s == "0.0":
        return "0"
    if "e" in s:
        mantissa, exp = s.split("e")
        s = f"{mantissa}E{exp}"
    return s


def xs_double(value: float) -> str:
    if not isinstance(value, float):
        raise TypeError("Not an float")
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "INF" if value > 0 else "-INF"
    s = repr(value)
    if s == "-0.0":
        return "-0"
    if s == "0.0":
        return "0"
    if "e" in s:
        mantissa, exp = s.split("e")
        s = f"{mantissa}E{exp}"
    return s


def xs_decimal(value: Decimal) -> str:
    return str(value)


def xs_hex_binary(value: bytes) -> str:
    return b16encode(value).decode()


def xs_base64_binary(value: bytes) -> str:
    if isinstance(value, bytes):
        return b64encode(value).decode("ascii")
    raise TypeError("Not an bytes")
