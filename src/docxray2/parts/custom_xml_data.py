from __future__ import annotations

from typing import TYPE_CHECKING, Self

# docxray stuff
from docxray2.ns import MEDIA_TYPE, RELATIONSHIP_TYPE
from docxray2.opc.part import Part
from docxray2.opc.pkg_uri import PkgURI
from docxray2.xmlchemy import BaseOxmlElement

from .base import DocxXmlPart

if TYPE_CHECKING:

    # docxray stuff
    from docxray2.package import DocxPackage


class CustomXmlDataStoragePart[ELM_T: BaseOxmlElement](DocxXmlPart):
    ELEMENT: type[ELM_T]
    CONTENT_TYPE_DEFAULT = MEDIA_TYPE.XML
    RELATIONSHIP_TYPE_DEFAULT = RELATIONSHIP_TYPE.CUSTOM_XML_DATA_STORAGE
    PART_NAME_DEFAULT = PkgURI("/customXml/item{n}.xml")

    def __init__(
        self,
        part_name: PkgURI,
        content_type: str,
        element: ELM_T,
        blob: bytes | None = None,
        package: DocxPackage | None = None,
    ) -> None:
        super().__init__(part_name, content_type, element, blob, package)

    @classmethod
    def load(
        cls,
        part_name: PkgURI,
        content_type: str,
        blob: bytes,
        package: DocxPackage,
    ) -> Self:
        return cls(
            part_name,
            content_type,
            blob,  # type: ignore[arg-type]
            package=package,
        )

    def setup_part_class(self, part_cls: type[Part]) -> None:
        self.__class__ = part_cls  # type: ignore[assignment]
        if hasattr(part_cls, "ELEMENT"):
            self.ELEMENT = part_cls.ELEMENT  # type: ignore[unused-ignore]
            self._element = self.ELEMENT.from_xml(
                self._element  # pyright: ignore[reportArgumentType]
            )
