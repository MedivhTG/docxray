from functools import cached_property

# docxray stuff
from docxray2.ns import MEDIA_TYPE, RELATIONSHIP_TYPE
from docxray2.opc.pkg_uri import PkgURI
from docxray2.oxml.shared_cxdp import E_DatastoreItem
from docxray2.proxy.custom_xml import CustomXmlProps

from .base import DocxXmlPart


# TODO: it's itemProps{n}.xml part, next we should interpret schemas such as item{n}.xml
class CustomXmlDataStoragePropertiesPart(DocxXmlPart[E_DatastoreItem]):
    ELEMENT = E_DatastoreItem
    PART_NAME_DEFAULT = PkgURI("/customXml/itemProps{n}.xml")
    CONTENT_TYPE_DEFAULT = MEDIA_TYPE.CUSTOM_XML
    RELATIONSHIP_TYPE_DEFAULT = RELATIONSHIP_TYPE.CUSTOM_XML_DATA_STORAGE

    @cached_property
    def custom_xml_props(self) -> CustomXmlProps:
        return CustomXmlProps(self.element, self)
