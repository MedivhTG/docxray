from typing import TYPE_CHECKING

# docxray stuff
from docxray2.oxml.shared_cxdp import (
    E_DatastoreItem,
    E_SchemaRef,
    E_SchemaRefs,
)

if TYPE_CHECKING:

    from docxray2.parts.custom_xml_data_properties import (  # noqa: F401
        CustomXmlDataStoragePropertiesPart,
    )

from .base import DocxElementProxy


class CustomXmlProps(
    DocxElementProxy[E_DatastoreItem, "CustomXmlDataStoragePropertiesPart"]
):
    @property
    def item_id(self) -> str:
        return self.element.itemID

    @property
    def namespaces(self) -> list[str]:
        schema_refs_elm = self.element.schema_refs
        if schema_refs_elm is None:
            return []
        return [sr.uri for sr in schema_refs_elm.schema_refs]

    def _add_schema_ref(self, uri: str) -> None:
        schema_refs_elm = self.element.schema_refs
        if schema_refs_elm is None:
            schema_refs_elm = E_SchemaRefs.new()
        schema_ref_elm = E_SchemaRef.new()
        schema_ref_elm.uri = uri
        schema_refs_elm.append_child(schema_ref_elm)
        self.element.append_child(schema_refs_elm)
