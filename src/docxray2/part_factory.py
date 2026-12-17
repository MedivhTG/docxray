from __future__ import annotations

from typing import TYPE_CHECKING

from .ns import MEDIA_TYPE, RELATIONSHIP_TYPE
from .opc.part import Part
from .opc.parts.core_properties import CorePropertiesPart
from .opc.pkg_uri import PkgURI
from .parts.custom_file_properties import CustomFilePropertiesPart
from .parts.custom_xml_data import CustomXmlDataStoragePart
from .parts.custom_xml_data_properties import (
    CustomXmlDataStoragePropertiesPart,
)
from .parts.extended_file_properties import ExtendedFilePropertiesPart
from .parts.main_document import MainDocumentPart

if TYPE_CHECKING:
    from .opc.package import Package


class DocxPartFactory:
    DEFAULT_PART_TYPE = Part

    part_type_for: dict[str, type[Part]] = {}

    @classmethod
    def part_selector(cls, rel_type: str) -> type[Part] | None:
        if rel_type == RELATIONSHIP_TYPE.CUSTOM_XML_DATA_STORAGE:
            return CustomXmlDataStoragePart
        return None

    @classmethod
    def create_part(
        cls,
        part_name: PkgURI,
        content_type: str,
        rel_type: str,
        blob: bytes,
        package: Package,
    ) -> Part:
        PartClass: type[Part] | None = cls.part_selector(rel_type)
        if PartClass is None:
            PartClass = cls._part_cls_for(content_type)
        return PartClass.load(part_name, content_type, blob, package)

    @classmethod
    def _part_cls_for(cls, content_type: str) -> type[Part]:
        return cls.part_type_for.get(content_type, cls.DEFAULT_PART_TYPE)


DocxPartFactory.part_type_for[MEDIA_TYPE.CORE_PROPERTIES] = CorePropertiesPart
DocxPartFactory.part_type_for[MEDIA_TYPE.MAIN_DOCUMENT] = MainDocumentPart
DocxPartFactory.part_type_for[MEDIA_TYPE.EXTENDED_PROPERTIES] = (
    ExtendedFilePropertiesPart
)
DocxPartFactory.part_type_for[MEDIA_TYPE.CUSTOM_PROPERTIES] = (
    CustomFilePropertiesPart
)
DocxPartFactory.part_type_for[MEDIA_TYPE.CUSTOM_XML] = (
    CustomXmlDataStoragePropertiesPart
)
