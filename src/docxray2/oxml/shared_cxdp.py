# mypy: disable-error-code="var-annotated"
from __future__ import annotations

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.parser import Oxml
from docxray2.resources.schemas.schemas import SHARED_CXDP_SCHEMAS
from docxray2.xmlchemy import AttrReq, Nsmap

NSMAP: Nsmap = {"ds": NAMESPACE.CUSTOM_XML}


class OxmlNSCustomXmlDataProperties(
    Oxml, ns="ds", nsmap=NSMAP, schemas=SHARED_CXDP_SCHEMAS
):
    pass


# -------------------- COMPLEX TYPES --------------------


class CT_DatastoreSchemaRef(OxmlNSCustomXmlDataProperties):
    uri = AttrReq("ds:uri")


class CT_DatastoreSchemaRefs(OxmlNSCustomXmlDataProperties):
    @property
    def schema_refs(self) -> list[E_SchemaRef]:
        return self.many(E_SchemaRef)


class CT_DatastoreItem(OxmlNSCustomXmlDataProperties):
    itemID = AttrReq("ds:itemID")

    @property
    def schema_refs(self) -> E_SchemaRefs | None:
        return self.one_or_none(E_SchemaRefs)


# -------------------- ELEMENTS --------------------


class E_DatastoreItem(CT_DatastoreItem, tag="datastoreItem"):
    pass


class E_SchemaRef(CT_DatastoreSchemaRef, tag="schemaRef"):
    pass


class E_SchemaRefs(CT_DatastoreSchemaRefs, tag="schemaRefs"):
    pass
