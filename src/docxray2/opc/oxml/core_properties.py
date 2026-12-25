# mypy: disable-error-code="assignment"
from __future__ import annotations

from datetime import datetime

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import CORE_PROPERTIES_SCHEMAS
from docxray2.serializers import xs_datetime
from docxray2.xmlchemy import AttrOpt, Content, Nsmap

from .dublin_core import (
    E_Created,
    E_Creator,
    E_Description,
    E_Identifier,
    E_Language,
    E_Modified,
    E_Subject,
    E_Title,
)
from .parser import OpcOxml

NSMAP: Nsmap = {
    "cp": NAMESPACE.CORE_PROPERTIES,
    "dc": NAMESPACE.DUBLIN_CORE,
    "dcterms": NAMESPACE.DUBLIN_CORE_TERMS,
    "xml": NAMESPACE.XML,
}


class OpcOxmlNSCoreProperties(
    OpcOxml,
    ns="cp",
    nsmap=NSMAP,
    schemas=CORE_PROPERTIES_SCHEMAS,
):
    pass


# -------------------- COMPLEX TYPES --------------------


class CT_CoreProperties(OpcOxmlNSCoreProperties):
    @property
    def category(self) -> E_Category | None:
        return self.one_or_none(E_Category)

    @property
    def contentStatus(self) -> E_ContentStatus | None:
        return self.one_or_none(E_ContentStatus)

    @property
    def created(self) -> E_Created | None:
        return self.one_or_none(E_Created)

    @property
    def creator(self) -> E_Creator | None:
        return self.one_or_none(E_Creator)

    @property
    def description(self) -> E_Description | None:
        return self.one_or_none(E_Description)

    @property
    def identifier(self) -> E_Identifier | None:
        return self.one_or_none(E_Identifier)

    @property
    def keywords(self) -> E_Keywords | None:
        return self.one_or_none(E_Keywords)

    @property
    def language(self) -> E_Language | None:
        return self.one_or_none(E_Language)

    @property
    def lastModifiedBy(self) -> E_LastModifiedBy | None:
        return self.one_or_none(E_LastModifiedBy)

    @property
    def lastPrinted(self) -> E_LastPrinted | None:
        return self.one_or_none(E_LastPrinted)

    @property
    def modified(self) -> E_Modified | None:
        return self.one_or_none(E_Modified)

    @property
    def revision(self) -> E_Revision | None:
        return self.one_or_none(E_Revision)

    @property
    def subject(self) -> E_Subject | None:
        return self.one_or_none(E_Subject)

    @property
    def title(self) -> E_Title | None:
        return self.one_or_none(E_Title)

    @property
    def version(self) -> E_Version | None:
        return self.one_or_none(E_Version)


# MIXED
class CT_Keywords(OpcOxmlNSCoreProperties):
    @property
    def keywords(self) -> list[E_Value]:
        return self.many(E_Value)


class CT_Keyword(OpcOxmlNSCoreProperties):
    lang = AttrOpt("xml:lang")


# -------------------- ELEMENTS --------------------


class E_CoreProperties(CT_CoreProperties, tag="coreProperties"):
    pass


class E_Category(
    OpcOxmlNSCoreProperties,
    tag="category",
    schema_type=(NAMESPACE.XML_SCHEMA, "string"),
):
    pass


class E_ContentStatus(
    OpcOxmlNSCoreProperties,
    tag="contentStatus",
    schema_type=(NAMESPACE.XML_SCHEMA, "string"),
):
    pass


class E_Keywords(CT_Keywords, tag="keywords"):
    pass


class E_Value(CT_Keyword, tag="value"):
    pass


class E_LastModifiedBy(
    OpcOxmlNSCoreProperties,
    tag="lastModifiedBy",
    schema_type=(NAMESPACE.XML_SCHEMA, "string"),
):
    pass


class E_LastPrinted(
    OpcOxmlNSCoreProperties,
    tag="lastPrinted",
    schema_type=(NAMESPACE.XML_SCHEMA, "dateTime"),
):
    content = Content[datetime](serializer=xs_datetime)


class E_Revision(
    OpcOxmlNSCoreProperties,
    tag="revision",
    schema_type=(NAMESPACE.XML_SCHEMA, "string"),
):
    pass


class E_Version(
    OpcOxmlNSCoreProperties,
    tag="version",
    schema_type=(NAMESPACE.XML_SCHEMA, "string"),
):
    pass
