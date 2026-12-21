# docxray stuff
from docxray2.enums import (
    SE_BORDER,
    SE_HEX_COLOR_AUTO,
    SE_HIGHLIGHT_COLOR,
    SE_ON_OFF_1,
    SE_TEXT_EFFECT,
    SE_THEME_COLOR,
    SE_UNDERLINE,
)
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import WML_SCHEMAS
from docxray2.serializers import UnionSerializer, xs_hex_binary
from docxray2.xmlchemy import AttrOpt, AttrReq, Nsmap

from .parser import Oxml

NSMAP: Nsmap = {
    "m": NAMESPACE.MATH,
    "r": NAMESPACE.RELATIOSHIPS,
    "sl": NAMESPACE.SCHEMA_LIBRARY,
    "wp": NAMESPACE.DRAWING,
    "w": NAMESPACE.MAIN_DOCUMENT,
}


class OxmlNSWml(Oxml, ns="w", nsmap=NSMAP, schemas=WML_SCHEMAS):
    pass


class CT_Empty(OxmlNSWml):
    pass


class CT_OnOff(OxmlNSWml):
    val = AttrOpt[bool | SE_ON_OFF_1]()


class CT_LongHexNumber(OxmlNSWml):
    val = AttrReq[bytes](serializer=xs_hex_binary)


class CT_Charset(OxmlNSWml):
    val = AttrOpt[bytes](serializer=xs_hex_binary)
    characterSet = AttrOpt("characterSet", default="ISO-8859-1")


class CT_DocumentBase(OxmlNSWml):
    pass


class CT_Document(CT_DocumentBase):
    pass


class CT_DecimalNumber(OxmlNSWml):
    val = AttrReq[int]()


class CT_UnsignedDecimalNumber(OxmlNSWml):
    val = AttrReq[int]()


class CT_DecimalNumberOrPrecent(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_TwipsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_SignedTwipsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_PixelsMeasure(OxmlNSWml):
    val = AttrReq[int]()


class CT_HpsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_SignedHpsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_MacroName(OxmlNSWml):
    val = AttrReq()


class CT_String(OxmlNSWml):
    val = AttrReq()


class CT_TextScale(OxmlNSWml):
    val = AttrOpt[str | int]()


class CT_Highlight(OxmlNSWml):
    val = AttrReq[SE_HIGHLIGHT_COLOR]()


class CT_Color(OxmlNSWml):
    val = AttrReq[SE_HEX_COLOR_AUTO | bytes](
        serializer=UnionSerializer(SE_HEX_COLOR_AUTO, xs_hex_binary)
    )
    themeColor = AttrOpt[SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_Lang(OxmlNSWml):
    val = AttrReq()


class CT_Guid(OxmlNSWml):
    val = AttrReq()


class CT_Underline(OxmlNSWml):
    val = AttrOpt[SE_UNDERLINE]()
    color = AttrOpt[SE_HEX_COLOR_AUTO | bytes](
        serializer=UnionSerializer(SE_HEX_COLOR_AUTO, xs_hex_binary),
        default="auto",
    )
    themeColor = AttrOpt[SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_TextEffect(OxmlNSWml):
    val = AttrReq[SE_TEXT_EFFECT]()


class CT_Border(OxmlNSWml):
    val = AttrReq[SE_BORDER]()
    color = AttrOpt[SE_HEX_COLOR_AUTO | bytes](
        serializer=UnionSerializer(SE_HEX_COLOR_AUTO, xs_hex_binary),
        default="auto",
    )
    themeColor = AttrOpt[SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)
    sz = AttrOpt[int]()
    space = AttrOpt[int]()
    shadow = AttrOpt[bool | SE_ON_OFF_1]()
    frame = AttrOpt[bool | SE_ON_OFF_1]()


# -------------------- ELEMENTS --------------------
class E_Document(CT_Document, tag="document"):
    pass
