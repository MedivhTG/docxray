# mypy: disable-error-code="arg-type"
from __future__ import annotations

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.parser import Oxml
from docxray2.resources.schemas.schemas import SCHEMA_LIBRARY_SCHEMAS
from docxray2.xmlchemy import AttrOpt

NSMAP = {None: NAMESPACE.SCHEMA_LIBRARY}


class OxmlNSCustomXmlSchemaProperties(
    Oxml, nsmap=NSMAP, schemas=SCHEMA_LIBRARY_SCHEMAS
):
    pass


# -------------------- COMPLEX TYPES --------------------


class CT_Schema(OxmlNSCustomXmlSchemaProperties):
    uri = AttrOpt(default="")
    manifestLocation = AttrOpt()
    schemaLocation = AttrOpt()
    schemaLanguage = AttrOpt()


class CT_SchemaLibrary(OxmlNSCustomXmlSchemaProperties):
    @property
    def schema(self) -> list[E_SchemaLibrary]:
        return self.many(E_SchemaLibrary)


# -------------------- ELEMENTS --------------------


class E_SchemaLibrary(CT_Schema, tag="schemaLibrary"):
    pass
