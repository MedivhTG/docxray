# mypy: disable-error-code="assignment"
from __future__ import annotations

from datetime import datetime
from decimal import Decimal

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import SHARED_DPVT_SCHEMAS
from docxray2.serializers import (
    xs_base64_binary,
    xs_boolean,
    xs_datetime,
    xs_decimal,
    xs_double,
    xs_float,
)
from docxray2.xmlchemy import AttrOpt, AttrReq, Content, Nsmap

from .parser import Oxml

NSMAP: Nsmap = {None: NAMESPACE.VARIANT_TYPES}


class OxmlNSDocumentPropertiesVariantTypes(
    Oxml, nsmap=NSMAP, schemas=SHARED_DPVT_SCHEMAS
):
    pass


# -------------------- CACHED --------------------

_XML_BASE64 = (NAMESPACE.XML_SCHEMA, "base64Binary")
_XML_STRING = (NAMESPACE.XML_SCHEMA, "string")

# -------------------- COMPLEX TYPES --------------------


class CT_Empty(OxmlNSDocumentPropertiesVariantTypes):
    pass


class CT_Null(OxmlNSDocumentPropertiesVariantTypes):
    pass


class CT_Vector(OxmlNSDocumentPropertiesVariantTypes):
    baseType = AttrReq()
    size = AttrReq[int]()

    @property
    def vectors(self) -> list[Vector]:
        return self.many(
            E_Variant,
            E_I1,
            E_I2,
            E_I4,
            E_I8,
            E_Ui1,
            E_Ui2,
            E_Ui4,
            E_Ui8,
            E_R4,
            E_R8,
            E_Lpstr,
            E_Lpwstr,
            E_Bstr,
            E_Date,
            E_Filetime,
            E_Bool,
            E_Cy,
            E_Error,
            E_Clsid,
        )


class CT_Array(OxmlNSDocumentPropertiesVariantTypes):
    lBounds = AttrReq[int]()
    uBounds = AttrReq[int]()
    baseType = AttrReq()

    @property
    def arrays(self) -> list[Array]:
        return self.many(
            E_Variant,
            E_I1,
            E_I2,
            E_I4,
            E_Int,
            E_Ui1,
            E_Ui2,
            E_Ui4,
            E_Uint,
            E_R4,
            E_R8,
            E_Decimal,
            E_Bstr,
            E_Date,
            E_Bool,
            E_Error,
            E_Cy,
        )


class CT_Variant(OxmlNSDocumentPropertiesVariantTypes):
    @property
    def variant(self) -> Variant:
        return self.one_of(
            E_Variant,
            E_Vector,
            E_Array,
            E_Blob,
            E_Oblob,
            E_Empty,
            E_Null,
            E_I1,
            E_I2,
            E_I4,
            E_I8,
            E_Int,
            E_Ui1,
            E_Ui2,
            E_Ui4,
            E_Ui8,
            E_Uint,
            E_R4,
            E_R8,
            E_Decimal,
            E_Lpstr,
            E_Lpwstr,
            E_Bstr,
            E_Date,
            E_Filetime,
            E_Bool,
            E_Cy,
            E_Error,
            E_Stream,
            E_Ostream,
            E_Storage,
            E_Ostorage,
            E_Vstream,
            E_Clsid,
        )  # type: ignore[return-value]


class CT_Vstream(OxmlNSDocumentPropertiesVariantTypes):
    version = AttrOpt()


# -------------------- ELEMENTS --------------------


class E_Variant(CT_Variant, tag="variant"):
    pass


class E_Vector(CT_Vector, tag="vector"):
    pass


class E_Array(CT_Array, tag="array"):
    pass


class E_Blob(
    OxmlNSDocumentPropertiesVariantTypes, tag="blob", schema_type=_XML_BASE64
):
    content = Content[bytes](xs_base64_binary)


class E_Oblob(
    OxmlNSDocumentPropertiesVariantTypes, tag="oblob", schema_type=_XML_BASE64
):
    content = Content[bytes](xs_base64_binary)


class E_Empty(CT_Empty, tag="empty"):
    pass


class E_Null(CT_Null, tag="null"):
    pass


class E_I1(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="i1",
    schema_type=(NAMESPACE.XML_SCHEMA, "byte"),
):
    content = Content[int]()


class E_I2(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="i2",
    schema_type=(NAMESPACE.XML_SCHEMA, "short"),
):
    content = Content[int]()


class E_I4(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="i4",
    schema_type=(NAMESPACE.XML_SCHEMA, "int"),
):
    content = Content[int]()


class E_I8(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="i8",
    schema_type=(NAMESPACE.XML_SCHEMA, "long"),
):
    content = Content[int]()


class E_Int(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="int",
    schema_type=(NAMESPACE.XML_SCHEMA, "int"),
):
    content = Content[int]()


class E_Ui1(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="ui1",
    schema_type=(NAMESPACE.XML_SCHEMA, "unsignedByte"),
):
    content = Content[int]()


class E_Ui2(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="ui2",
    schema_type=(NAMESPACE.XML_SCHEMA, "unsignedShort"),
):
    content = Content[int]()


class E_Ui4(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="ui4",
    schema_type=(NAMESPACE.XML_SCHEMA, "unsignedInt"),
):
    content = Content[int]()


class E_Ui8(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="ui8",
    schema_type=(NAMESPACE.XML_SCHEMA, "unsignedLong"),
):
    content = Content[int]()


class E_Uint(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="uint",
    schema_type=(NAMESPACE.XML_SCHEMA, "unsignedInt"),
):
    content = Content[int]()


class E_R4(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="r4",
    schema_type=(NAMESPACE.XML_SCHEMA, "float"),
):
    content = Content[float](xs_float)


class E_R8(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="r8",
    schema_type=(NAMESPACE.XML_SCHEMA, "double"),
):
    content = Content[float](xs_double)


class E_Decimal(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="decimal",
    schema_type=(NAMESPACE.XML_SCHEMA, "decimal"),
):
    content = Content[Decimal](xs_decimal)


class E_Lpstr(
    OxmlNSDocumentPropertiesVariantTypes, tag="lpstr", schema_type=_XML_STRING
):
    pass


class E_Lpwstr(
    OxmlNSDocumentPropertiesVariantTypes, tag="lpwstr", schema_type=_XML_STRING
):
    pass


class E_Bstr(
    OxmlNSDocumentPropertiesVariantTypes, tag="bstr", schema_type=_XML_STRING
):
    pass


class E_Date(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="date",
    schema_type=(NAMESPACE.XML_SCHEMA, "date"),
):
    content = Content[datetime](xs_datetime)


class E_Filetime(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="filetime",
    schema_type=(NAMESPACE.XML_SCHEMA, "dateTime"),
):
    content = Content[datetime](xs_datetime)


class E_Bool(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="bool",
    schema_type=(NAMESPACE.XML_SCHEMA, "boolean"),
):
    content = Content[bool](xs_boolean)


class E_Cy(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="cy",
    schema_type=(NAMESPACE.VARIANT_TYPES, "ST_Cy"),
):
    pass


class E_Error(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="error",
    schema_type=(NAMESPACE.VARIANT_TYPES, "ST_Error"),
):
    pass


class E_Stream(
    OxmlNSDocumentPropertiesVariantTypes, tag="stream", schema_type=_XML_BASE64
):
    content = Content[bytes](xs_base64_binary)


class E_Ostream(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="ostream",
    schema_type=_XML_BASE64,
):
    content = Content[bytes](xs_base64_binary)


class E_Storage(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="storage",
    schema_type=_XML_BASE64,
):
    content = Content[bytes](xs_base64_binary)


class E_Ostorage(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="ostorage",
    schema_type=_XML_BASE64,
):
    content = Content[bytes](xs_base64_binary)


class E_Vstream(CT_Vstream, tag="vstream"):
    pass


class E_Clsid(
    OxmlNSDocumentPropertiesVariantTypes,
    tag="clsid",
    schema_type=(NAMESPACE.SHARED_TYPES, "ST_Guid"),
):
    pass


type Variant = (
    E_Variant
    | E_Vector
    | E_Array
    | E_Blob
    | E_Oblob
    | E_Empty
    | E_Null
    | E_I1
    | E_I2
    | E_I4
    | E_I8
    | E_Int
    | E_Ui1
    | E_Ui2
    | E_Ui4
    | E_Ui8
    | E_Uint
    | E_R4
    | E_R8
    | E_Decimal
    | E_Lpstr
    | E_Lpwstr
    | E_Bstr
    | E_Date
    | E_Filetime
    | E_Bool
    | E_Cy
    | E_Error
    | E_Stream
    | E_Ostream
    | E_Storage
    | E_Ostorage
    | E_Vstream
    | E_Clsid
)


type Vector = (
    E_Variant
    | E_I1
    | E_I2
    | E_I4
    | E_I8
    | E_Ui1
    | E_Ui2
    | E_Ui4
    | E_Ui8
    | E_R4
    | E_R8
    | E_Lpstr
    | E_Lpwstr
    | E_Bstr
    | E_Date
    | E_Filetime
    | E_Bool
    | E_Cy
    | E_Error
    | E_Clsid
)


type Array = (
    E_Variant
    | E_I1
    | E_I2
    | E_I4
    | E_Int
    | E_Ui1
    | E_Ui2
    | E_Ui4
    | E_Uint
    | E_R4
    | E_R8
    | E_Decimal
    | E_Bstr
    | E_Date
    | E_Bool
    | E_Error
    | E_Cy
)
