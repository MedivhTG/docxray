# docxray stuff
from docxray2.oxml.shared_bibliography import E_Sources

from .custom_xml_data import CustomXmlDataStoragePart


class BibliographyPart(CustomXmlDataStoragePart[E_Sources]):
    ELEMENT = E_Sources
