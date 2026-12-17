# mypy: disable-error-code="var-annotated"
from __future__ import annotations

# docxray stuff
from docxray2.ns import NAMESPACE_URI
from docxray2.resources.schemas.schemas import CONTENT_TYPES_SCHEMAS
from docxray2.xmlchemy import AttrRequired, Nsmap

from .parser import OpcOxml

NSMAP: Nsmap = {None: NAMESPACE_URI.MEDIA_TYPES_STREAM}


class OpcOxmlNSMediaTypesStream(
    OpcOxml, nsmap=NSMAP, schemas=CONTENT_TYPES_SCHEMAS
):
    pass


class CT_Types(OpcOxmlNSMediaTypesStream):
    @property
    def defaults(self) -> list[E_Default]:
        return self.many(E_Default)

    @property
    def overrides(self) -> list[E_Override]:
        return self.many(E_Override)


class CT_Default(OpcOxmlNSMediaTypesStream):
    Extension = AttrRequired("Extension")
    ContentType = AttrRequired("ContentType")


class CT_Override(OpcOxmlNSMediaTypesStream):
    ContentType = AttrRequired("ContentType")
    PartName = AttrRequired("PartName")


# -------------------- ELEMENTS --------------------


class E_Types(CT_Types, tag="Types"):
    pass


class E_Default(CT_Default, tag="Default"):
    pass


class E_Override(CT_Override, tag="Override"):
    pass
