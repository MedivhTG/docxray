import math
import struct
from base64 import b64encode
from decimal import Decimal

from .xsd.w3cdtf import W3CDTFDateTime


def xs_any(value: str) -> str:
    return str(value)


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


def xs_unsigned_byte(value: int) -> str:
    if isinstance(value, int):
        if 0 > value > 255:
            raise ValueError(f"Not in ranges XsdUnsignedByte value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_unsigned_short(value: int) -> str:
    if isinstance(value, int):
        if 0 > value > 65535:
            raise ValueError(f"Not in ranges XsdUnsignedShort value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_unsigned_int(value: int) -> str:
    if isinstance(value, int):
        if 0 > value > 4294967295:
            raise ValueError(f"Not in ranges XsdUnsignedInt value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_unsigned_long(value: int) -> str:
    if isinstance(value, int):
        if 0 > value > 18446744073709551615:
            raise ValueError(f"Not in ranges XsdUnsignedLong value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_byte(value: int) -> str:
    if isinstance(value, int):
        if -128 > value > 127:
            raise ValueError(f"Not in ranges XsdByte value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_short(value: int) -> str:
    if isinstance(value, int):
        if -32768 > value > 32767:
            raise ValueError(f"Not in ranges XsdShort value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_int(value: int) -> str:
    if isinstance(value, int):
        if -2147483648 > value > 2147483647:
            raise ValueError(f"Not in ranges XsdInt value: {value}")
        return str(value)
    raise TypeError("Not an int")


def xs_long(value: int) -> str:
    if isinstance(value, int):
        if -9223372036854775808 > value > 9223372036854775807:
            raise ValueError(f"Not in ranges XsdLong value: {value}")
        return str(value)
    raise TypeError("Not an int")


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


def xs_base64binary(value: bytes) -> str:
    if isinstance(value, bytes):
        return b64encode(value).decode("ascii")
    raise TypeError("Not an bytes")
