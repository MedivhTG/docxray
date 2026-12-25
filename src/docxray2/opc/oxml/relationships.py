# mypy: disable-error-code="var-annotated"
from __future__ import annotations

# docxray stuff
from docxray2.ns import NAMESPACE_URI
from docxray2.opc.enums import SE_TARGET_MODE
from docxray2.resources.schemas.schemas import RELATIONSHIPS_SCHEMAS
from docxray2.xmlchemy import AttrOpt, AttrReq, Nsmap

from .parser import OpcOxml

NSMAP: Nsmap = {None: NAMESPACE_URI.RELATIONSHIPS}


class OpcOxmlNSRelationships(
    OpcOxml, nsmap=NSMAP, schemas=RELATIONSHIPS_SCHEMAS
):
    pass


# -------------------- COMPLEX TYPES --------------------


class CT_Relationships(OpcOxmlNSRelationships):
    @property
    def relationships(self) -> list[E_Relationship]:
        return self.many(E_Relationship)


class CT_Relationship(OpcOxmlNSRelationships):
    TargetMode = AttrOpt[SE_TARGET_MODE]()
    Target = AttrReq()
    Type = AttrReq()
    Id = AttrReq()


# -------------------- ELEMENTS --------------------


class E_Relationships(CT_Relationships, tag="Relationships"):
    pass


class E_Relationship(CT_Relationship, tag="Relationship"):
    pass
