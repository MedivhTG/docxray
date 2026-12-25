# mypy: disable-error-code="assignment"


from datetime import datetime

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.serializers import w3cdtf
from docxray2.xmlchemy import AttrReq, Content, Nsmap

from .parser import OpcOxml

NSMAP: Nsmap = {
    "dc": NAMESPACE.DUBLIN_CORE,
    "dcterms": NAMESPACE.DUBLIN_CORE_TERMS,
    "xsi": NAMESPACE.XML_SCHEMA_INSTANCE,
}


class OpcOxmlNSDublinCore(OpcOxml, ns="dc", nsmap=NSMAP):
    pass


class OpcOxmlNSDublinCoreTerms(OpcOxml, ns="dcterms", nsmap=NSMAP):
    pass


# -------------------- COMPLEX TYPES --------------------


class CT_W3CDTF(OpcOxmlNSDublinCoreTerms):
    content = Content[datetime](w3cdtf)


# -------------------- ELEMENTS --------------------


class E_Creator(
    OpcOxmlNSDublinCore,
    tag="creator",
    schema_type=(NAMESPACE.XML_SCHEMA, "anyType"),
):
    pass


class E_Description(
    OpcOxmlNSDublinCore,
    tag="description",
    schema_type=(NAMESPACE.XML_SCHEMA, "anyType"),
):
    pass


class E_Identifier(
    OpcOxmlNSDublinCore,
    tag="identifier",
    schema_type=(NAMESPACE.XML_SCHEMA, "anyType"),
):
    pass


class E_Language(
    OpcOxmlNSDublinCore,
    tag="language",
    schema_type=(NAMESPACE.XML_SCHEMA, "anyType"),
):
    pass


class E_Subject(
    OpcOxmlNSDublinCore,
    tag="subject",
    schema_type=(NAMESPACE.XML_SCHEMA, "anyType"),
):
    pass


class E_Title(
    OpcOxmlNSDublinCore,
    tag="title",
    schema_type=(NAMESPACE.XML_SCHEMA, "anyType"),
):
    pass


class E_Created(
    CT_W3CDTF, tag="created", schema_type=(NAMESPACE.XML_SCHEMA, "anyType")
):
    schemaType = AttrReq("xsi:type", fixed="dcterms:W3CDTF")


class E_Modified(
    CT_W3CDTF, tag="modified", schema_type=(NAMESPACE.XML_SCHEMA, "anyType")
):
    schemaType = AttrReq("xsi:type", fixed="dcterms:W3CDTF")
