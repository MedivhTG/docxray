# mypy: disable-error-code="assignment"


# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.serializers import w3cdtf
from docxray2.w3cdtf import W3CDTFDateTime
from docxray2.xmlchemy import AttrRequired, Content, Nsmap

from .parser import OpcOxml

NSMAP: Nsmap = {
    "dc": NAMESPACE.DUBLIN_CORE,
    "dcterms": NAMESPACE.DUBLIN_CORE_TERMS,
    "xsi": NAMESPACE.XML_SHEMA_INSTANCE,
}


class OpcOxmlNSDublinCore(OpcOxml, ns="dc", nsmap=NSMAP):
    pass


class OpcOxmlNSDublinCoreTerms(OpcOxml, ns="dcterms", nsmap=NSMAP):
    pass


class CT_W3CDTF(OpcOxmlNSDublinCoreTerms):
    content = Content[W3CDTFDateTime](w3cdtf)


# -------------------- ELEMENTS --------------------


class E_Creator(OpcOxmlNSDublinCore, tag="creator"):
    pass


class E_Description(OpcOxmlNSDublinCore, tag="description"):
    pass


class E_Identifier(OpcOxmlNSDublinCore, tag="identifier"):
    pass


class E_Language(OpcOxmlNSDublinCore, tag="language"):
    pass


class E_Subject(OpcOxmlNSDublinCore, tag="subject"):
    pass


class E_Title(OpcOxmlNSDublinCore, tag="title"):
    pass


class E_Created(CT_W3CDTF, tag="created"):
    schemaType = AttrRequired("xsi:type", fixed="dcterms:W3CDTF")


class E_Modified(CT_W3CDTF, tag="modified"):
    schemaType = AttrRequired("xsi:type", fixed="dcterms:W3CDTF")
