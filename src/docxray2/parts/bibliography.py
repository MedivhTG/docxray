from functools import cached_property

# docxray stuff
from docxray2.oxml.shared_bibliography import E_Sources
from docxray2.proxy.bibliography.bibliography import Bibliography

from .custom_xml_data import CustomXmlDataStoragePart


class BibliographyPart(CustomXmlDataStoragePart[E_Sources]):
    ELEMENT = E_Sources

    @cached_property
    def bibliography(self) -> Bibliography:
        return Bibliography(self.element, self)
