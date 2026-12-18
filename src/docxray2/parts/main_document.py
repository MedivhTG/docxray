from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

# docxray stuff
from docxray2.opc.parts.core_properties import CorePropertiesPart
from docxray2.opc.proxy.core_props import CoreProperties
from docxray2.oxml.wml import E_Document
from docxray2.parts.bibliography import BibliographyPart
from docxray2.parts.custom_file_properties import CustomFilePropertiesPart
from docxray2.parts.extended_file_properties import ExtendedFilePropertiesPart
from docxray2.proxy.bibliography.bibliography import Bibliography
from docxray2.proxy.custom_props import CustomProperties
from docxray2.proxy.document import Document
from docxray2.proxy.extf_props import ExtentedProperties
from docxray2.types import PkgFile

from .base import DocxXmlPart

if TYPE_CHECKING:

    # docxray stuff
    from docxray2.package import DocxPackage


class MainDocumentPart(DocxXmlPart[E_Document]):
    ELEMENT = E_Document

    @cached_property
    def document(self) -> Document:
        return Document(self.element, self)

    @property
    def core_props_part(self) -> CorePropertiesPart | None:
        return self._docx_package.core_properties_part

    @property
    def extf_props_part(self) -> ExtendedFilePropertiesPart | None:
        return self._docx_package.extended_file_properties_part

    @property
    def custom_props_part(self) -> CustomFilePropertiesPart | None:
        return self._docx_package.custom_file_properties_part

    @property
    def bibiliography_part(self) -> BibliographyPart | None:
        return self._docx_package.bibliography_part

    @property
    def core_props(self) -> CoreProperties | None:
        part = self.core_props_part
        if part is None:
            return None
        return part.core_props

    @property
    def extf_props(self) -> ExtentedProperties | None:
        part = self.extf_props_part
        if part is None:
            return None
        return part.extf_props

    @property
    def custom_props(self) -> CustomProperties | None:
        part = self.custom_props_part
        if part is None:
            return None
        return part.custom_props

    @property
    def bibliography(self) -> Bibliography | None:
        part = self.bibiliography_part
        if part is None:
            return None
        return part.bibliography

    def save(self, file: PkgFile) -> None:
        self._docx_package.save(file)

    @property
    def _docx_package(self) -> DocxPackage:

        # docxray stuff
        from docxray2.package import DocxPackage

        assert isinstance(self.package, DocxPackage)
        return self.package
